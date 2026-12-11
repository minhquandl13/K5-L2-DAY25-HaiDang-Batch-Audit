# Bàn giao QC · Nhóm 42

Mở liên kết trên máy chung đang chạy CVAT ở cổng 8080. Trên máy khác, localhost trỏ về chính máy đó. Nếu có quyền truy cập cùng máy chủ CVAT qua mạng, thay localhost:8080 bằng địa chỉ máy chủ nhóm cung cấp. Dữ liệu LiDAR và camera nằm trên máy chung.

Chấm mẫu đã rút bằng seed 42 trong [ket-qua/qc.csv](ket-qua/qc.csv), tổng cộng 60 box. Ghép theo lô, frame, box_id. Ghi mã vai người xem ở reviewer. Box đúng ghi OK và để trống level. Box có lỗi ghi E1–E8 cùng mức nang, chinh hoặc nhe. Ghi bằng chứng quan sát vào note. Giữ nguyên năm cột đầu. Lo2 thiếu pp_id, dùng liên kết shape tương ứng. Sáu tệp loN_fixed.json là phiên bản dùng để rút mẫu.

Lưu và push phiếu đã chấm vào nhánh qc-handoff-42. Trên máy có dữ liệu, kiểm tra bằng lệnh sau.

```powershell
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
```

| Lô | Frame | Box | Lớp | pp_id | Mở trên CVAT |
|---|---|---|---|---|---|
| lo1 | s01f29 | p8 | Car | 501 | [7217](http://localhost:8080/tasks/63/jobs/68?frame=0&type=shape&serverID=7217) |
| lo1 | s01f29 | p13 | Car | 257 | [7225](http://localhost:8080/tasks/63/jobs/68?frame=0&type=shape&serverID=7225) |
| lo1 | s01f29 | p14 | Car | 458 | [7228](http://localhost:8080/tasks/63/jobs/68?frame=0&type=shape&serverID=7228) |
| lo1 | s03f21 | p7 | Car | 91 | [7281](http://localhost:8080/tasks/63/jobs/68?frame=2&type=shape&serverID=7281) |
| lo1 | s03f21 | p22 | Car | 565 | [7297](http://localhost:8080/tasks/63/jobs/68?frame=2&type=shape&serverID=7297) |
| lo1 | s03f49 | p3 | Cyclist | 823 | [7311](http://localhost:8080/tasks/63/jobs/68?frame=3&type=shape&serverID=7311) |
| lo1 | s03f49 | p5 | Car | 291 | [7314](http://localhost:8080/tasks/63/jobs/68?frame=3&type=shape&serverID=7314) |
| lo1 | s03f49 | p22 | Car | 817 | [7348](http://localhost:8080/tasks/63/jobs/68?frame=3&type=shape&serverID=7348) |
| lo1 | s04f15 | p3 | Car | 391 | [7353](http://localhost:8080/tasks/63/jobs/68?frame=4&type=shape&serverID=7353) |
| lo1 | s04f15 | p4 | Car | 679 | [7355](http://localhost:8080/tasks/63/jobs/68?frame=4&type=shape&serverID=7355) |
| lo2 | s01f05 | p22 | Car |  | [7440](http://localhost:8080/tasks/64/jobs/69?frame=0&type=shape&serverID=7440) |
| lo2 | s01f44 | p7 | Car |  | [7449](http://localhost:8080/tasks/64/jobs/69?frame=1&type=shape&serverID=7449) |
| lo2 | s01f44 | p8 | Car |  | [7450](http://localhost:8080/tasks/64/jobs/69?frame=1&type=shape&serverID=7450) |
| lo2 | s01f44 | p16 | Cyclist |  | [7459](http://localhost:8080/tasks/64/jobs/69?frame=1&type=shape&serverID=7459) |
| lo2 | s01f44 | p23 | Cyclist |  | [7466](http://localhost:8080/tasks/64/jobs/69?frame=1&type=shape&serverID=7466) |
| lo2 | s01f44 | p24 | Car |  | [7467](http://localhost:8080/tasks/64/jobs/69?frame=1&type=shape&serverID=7467) |
| lo2 | s02f22 | p17 | Car |  | [7491](http://localhost:8080/tasks/64/jobs/69?frame=2&type=shape&serverID=7491) |
| lo2 | s02f22 | p18 | Pedestrian |  | [7492](http://localhost:8080/tasks/64/jobs/69?frame=2&type=shape&serverID=7492) |
| lo2 | s04f12 | p17 | Truck |  | [7522](http://localhost:8080/tasks/64/jobs/69?frame=4&type=shape&serverID=7522) |
| lo3 | s01f33 | p9 | Cyclist | 809 | [7571](http://localhost:8080/tasks/65/jobs/70?frame=0&type=shape&serverID=7571) |
| lo3 | s01f33 | p11 | Car | 820 | [7573](http://localhost:8080/tasks/65/jobs/70?frame=0&type=shape&serverID=7573) |
| lo3 | s03f14 | p5 | Car | 165 | [7598](http://localhost:8080/tasks/65/jobs/70?frame=1&type=shape&serverID=7598) |
| lo3 | s03f45 | p19 | Car | 203 | [7637](http://localhost:8080/tasks/65/jobs/70?frame=2&type=shape&serverID=7637) |
| lo3 | s03f45 | p35 | Car | 250 | [7653](http://localhost:8080/tasks/65/jobs/70?frame=2&type=shape&serverID=7653) |
| lo3 | s03f45 | p36 | Car | 456 | [7654](http://localhost:8080/tasks/65/jobs/70?frame=2&type=shape&serverID=7654) |
| lo3 | s05f12 | p2 | Pedestrian | 299 | [7679](http://localhost:8080/tasks/65/jobs/70?frame=4&type=shape&serverID=7679) |
| lo3 | s05f24 | p4 | Car | 915 | [7714](http://localhost:8080/tasks/65/jobs/70?frame=5&type=shape&serverID=7714) |
| lo3 | s05f24 | p13 | Pedestrian | 319 | [7723](http://localhost:8080/tasks/65/jobs/70?frame=5&type=shape&serverID=7723) |
| lo3 | s05f24 | p22 | Car | 461 | [7732](http://localhost:8080/tasks/65/jobs/70?frame=5&type=shape&serverID=7732) |
| lo3 | s05f24 | p27 | Car | 434 | [7737](http://localhost:8080/tasks/65/jobs/70?frame=5&type=shape&serverID=7737) |
| lo3 | s05f24 | p32 | Car | 62 | [7742](http://localhost:8080/tasks/65/jobs/70?frame=5&type=shape&serverID=7742) |
| lo4 | s02f06 | p5 | Cyclist | 172 | [8312](http://localhost:8080/tasks/70/jobs/75?frame=0&type=shape&serverID=8312) |
| lo4 | s02f06 | p14 | Car | 185 | [8325](http://localhost:8080/tasks/70/jobs/75?frame=0&type=shape&serverID=8325) |
| lo4 | s02f27 | p11 | Car | 452 | [8348](http://localhost:8080/tasks/70/jobs/75?frame=1&type=shape&serverID=8348) |
| lo4 | s02f27 | p19 | Car | 959 | [8356](http://localhost:8080/tasks/70/jobs/75?frame=1&type=shape&serverID=8356) |
| lo4 | s03f52 | p4 | Car | 702 | [8368](http://localhost:8080/tasks/70/jobs/75?frame=2&type=shape&serverID=8368) |
| lo4 | s03f52 | p31 | Car | 638 | [8395](http://localhost:8080/tasks/70/jobs/75?frame=2&type=shape&serverID=8395) |
| lo4 | s04f27 | p12 | Car | 939 | [8445](http://localhost:8080/tasks/70/jobs/75?frame=4&type=shape&serverID=8445) |
| lo4 | s05f09 | p11 | Car | 377 | [8461](http://localhost:8080/tasks/70/jobs/75?frame=5&type=shape&serverID=8461) |
| lo4 | s05f09 | p23 | Car | 330 | [8473](http://localhost:8080/tasks/70/jobs/75?frame=5&type=shape&serverID=8473) |
| lo5 | s01f18 | p4 | Cyclist | 531 | [7919](http://localhost:8080/tasks/67/jobs/72?frame=0&type=shape&serverID=7919) |
| lo5 | s01f40 | p2 | Car | 486 | [7947](http://localhost:8080/tasks/67/jobs/72?frame=1&type=shape&serverID=7947) |
| lo5 | s01f40 | p17 | Car | 444 | [7962](http://localhost:8080/tasks/67/jobs/72?frame=1&type=shape&serverID=7962) |
| lo5 | s01f40 | p29 | Pedestrian | 634 | [7974](http://localhost:8080/tasks/67/jobs/72?frame=1&type=shape&serverID=7974) |
| lo5 | s02f33 | p20 | Car | 990 | [8003](http://localhost:8080/tasks/67/jobs/72?frame=2&type=shape&serverID=8003) |
| lo5 | s02f33 | p24 | Car | 181 | [8007](http://localhost:8080/tasks/67/jobs/72?frame=2&type=shape&serverID=8007) |
| lo5 | s04f58 | p2 | Cyclist | 294 | [8042](http://localhost:8080/tasks/67/jobs/72?frame=4&type=shape&serverID=8042) |
| lo5 | s04f58 | p6 | Cyclist | 290 | [8046](http://localhost:8080/tasks/67/jobs/72?frame=4&type=shape&serverID=8046) |
| lo5 | s05f19 | p9 | Car | 405 | [8071](http://localhost:8080/tasks/67/jobs/72?frame=5&type=shape&serverID=8071) |
| lo5 | s05f19 | p28 | Car | 58 | [8090](http://localhost:8080/tasks/67/jobs/72?frame=5&type=shape&serverID=8090) |
| lo6 | s01f43 | p2 | Car | 321 | [8476](http://localhost:8080/tasks/71/jobs/76?frame=0&type=shape&serverID=8476) |
| lo6 | s01f56 | p22 | Cyclist | 688 | [8533](http://localhost:8080/tasks/71/jobs/76?frame=1&type=shape&serverID=8533) |
| lo6 | s01f56 | p28 | Cyclist | 465 | [8539](http://localhost:8080/tasks/71/jobs/76?frame=1&type=shape&serverID=8539) |
| lo6 | s01f56 | p30 | Car | 4 | [8541](http://localhost:8080/tasks/71/jobs/76?frame=1&type=shape&serverID=8541) |
| lo6 | s01f56 | p35 | Car | 986 | [8547](http://localhost:8080/tasks/71/jobs/76?frame=1&type=shape&serverID=8547) |
| lo6 | s02f34 | p13 | Car | 941 | [8563](http://localhost:8080/tasks/71/jobs/76?frame=2&type=shape&serverID=8563) |
| lo6 | s03f57 | p7 | Car | 784 | [8587](http://localhost:8080/tasks/71/jobs/76?frame=3&type=shape&serverID=8587) |
| lo6 | s05f41 | p4 | Cyclist | 864 | [8643](http://localhost:8080/tasks/71/jobs/76?frame=5&type=shape&serverID=8643) |
| lo6 | s05f41 | p7 | Car | 500 | [8646](http://localhost:8080/tasks/71/jobs/76?frame=5&type=shape&serverID=8646) |
| lo6 | s05f41 | p24 | Car | 550 | [8663](http://localhost:8080/tasks/71/jobs/76?frame=5&type=shape&serverID=8663) |
