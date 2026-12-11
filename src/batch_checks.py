"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = SIZES[box["label"]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def groups(lot):
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if boxes:
            yield cls, boxes


def median(values):
    return round(float(statistics.median(values)), 3) if values else None


def result(kind, flagged, evidence):
    return {"flag": bool(flagged), "type": kind if flagged else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    evidence, flagged = {}, False
    for cls, boxes in groups(lot):
        bases = [base(b) for b in boxes]
        ref = REF_BASE[cls]
        above = sum(z - ref >= 0.3 for z in bases)
        below = sum(ref - z >= 0.3 for z in bases)
        gaps = [base(b) - g for b in boxes if (g := ctx.ground_z(b)) is not None]
        evidence[f"median_base_{cls.lower()}"] = median(bases)
        evidence[cls] = dict(n=len(boxes), ref=ref, above=above, below=below,
                             ground_n=len(gaps), median_ground_gap=median(gaps))
        flagged |= abs(statistics.median(bases) - ref) >= 0.3 and max(above, below) >= 0.6 * len(boxes)
    return result("L-Z", flagged, evidence)


def batch_rule_size(lot, ctx):
    evidence, flagged = {}, False
    for cls, boxes in groups(lot):
        row = {"n": len(boxes)}
        for key, (lo, hi) in zip("lwh", SIZES[cls]):
            values = [b[key] for b in boxes]
            below, above = sum(v < lo for v in values), sum(v > hi for v in values)
            row[key] = dict(median=median(values), below=below, above=above)
            flagged |= max(below, above) >= 0.3 * len(boxes)
        inside = sum(not rule_size(b, ctx) for b in boxes)
        row["inside_rate"] = round(inside / len(boxes), 4)
        evidence[cls] = row
    return result("L-SIZE", flagged, evidence)


def center_offset(box, ctx):
    points = ctx.points_in(box)
    if len(points) >= 10:
        x, y = np.median(points[:, :2], axis=0)
        return math.hypot(float(x) - box["x"], float(y) - box["y"])


def rule_center(box, ctx):
    offset = center_offset(box, ctx)
    return ["E7"] if offset is not None and offset > 0.5 else []


def batch_rule_center(lot, ctx):
    evidence, flagged = {}, False
    for cls, boxes in groups(lot):
        offsets = [d for b in boxes if (d := center_offset(b, ctx)) is not None]
        high = [b for b in boxes if rule_center(b, ctx)]
        evidence[cls] = dict(n=len(boxes), eligible=len(offsets), median_offset=median(offsets),
                             above=len(high))
        flagged |= len(high) >= 0.3 * len(boxes) and len({b["frame"] for b in high}) >= 2
    return result("L-XY", flagged, evidence)


def nearest_car_angle(box, ctx, radius):
    cars = [b for b in ctx.neighbors(box, radius) if b["label"] == "Car"]
    if cars:
        car = min(cars, key=lambda b: math.hypot(b["x"] - box["x"], b["y"] - box["y"]))
        return abs(math.degrees(math.remainder(box["yaw"] - car["yaw"], math.tau)))


def rule_yaw(box, ctx):
    angle = nearest_car_angle(box, ctx, 8) if box["label"] == "Cyclist" else None
    return ["E1"] if angle is not None and angle > 135 else []


def batch_rule_yaw(lot, ctx):
    evidence, flagged = {}, False
    for radius, threshold in ((8, 135), (10, 150)):
        angles = [a for b in lot if b["label"] == "Cyclist"
                  if (a := nearest_car_angle(b, ctx, radius)) is not None]
        opposite = sum(a > threshold for a in angles)
        evidence[f"{radius}m_{threshold}deg"] = dict(eligible=len(angles), opposite=opposite,
            rate=round(opposite / len(angles), 4) if angles else None)
        flagged |= len(angles) >= 5 and opposite >= 0.5 * len(angles)
    return result("L-YAW", flagged, evidence)


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        start = len(flags)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        metrics = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            metrics[rule_name] = result["evidence"]
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        rates = {}
        for cls, group in groups(boxes):
            rates[cls] = {}
            for code in ("E1", "E2", "E3", "E6", "E7"):
                hits = {(f, i) for _, f, i, label, c, _ in flags[start:] if label == cls and c == code}
                rates[cls][code] = dict(count=len(hits), n=len(group), frames=len({f for f, _ in hits}),
                                        rate=round(len(hits) / len(group), 4))
        if not entries:
            entries.append({"lot": name, "flag": False, "type": "L-NONE", "evidence": {}})
        entries[0]["metrics"] = dict(metrics, code_rates=rates)
        report.extend(entries)
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
