# Báo cáo cá nhân · Cao Quang Linh · P1

- Nhóm: `42` (`Nhom42`); lớp: **L2A ca sáng**.
- MSSV chính thức: **2A202603050**; mã số trong [TEAM](../../TEAM.md) và tên tệp cho công cụ kiểm: **2202603050**.
- Vai trò theo TEAM: phụ trách hướng dẫn — kế hoạch, mã lỗi, luật quyết định và nguyên nhân gốc.
- Phân công T4 (bảng 5 người): vòng 1 `lo1, lo2`; vòng 2 `lo6`; vòng 3 `lo5`.

## Phạm vi báo cáo và cơ sở xác nhận

Báo cáo trình bày phần việc theo phân công P1, số đo trước/sau sửa và nhận định từ hồ sơ đối chiếu trên gói chính thức `data/lo1…lo6`. Kết quả đối chiếu trên máy cá nhân được lưu tại `local/backup_2301/`; ảnh, LiDAR và calibration giữ cục bộ theo quy định nộp bài.

**Trạng thái xác nhận:** Tôi chưa trực tiếp xem và xác nhận các lượt kiểm hình ảnh nêu trong hồ sơ này. Vì vậy, các kết quả đó không được tính là lượt tôi tự thao tác CVAT hoặc xác minh độc lập. Tôi không xác nhận thông tin “P1 đã kiểm 60/60 mẫu đều OK trên máy P3” đang có trong hồ sơ nhóm. Các nhận định dưới đây là đề xuất cần đối chiếu và thống nhất với nhóm, chưa thay thế quyết định trong `diagnosis.json`.

Báo cáo đã có phần T1, ba vòng T4, cảnh báo nhầm, trường hợp cần sửa và ba câu exit ticket. Chưa có đáp án T7 hoặc biên bản phản biện T8 để ghi kết luận sau công bố.

## 1. Rà kế hoạch, ngân sách và nguồn dữ liệu

- Đối chiếu [kế hoạch kiểm định](../../ket-qua/audit_plan.md) với `src/batch_checks.py`:
  - **H1 (`L-Z`):** đáy box lệch chuẩn lớp ít nhất `0,30 m` và ít nhất `60%` box cùng chiều.
  - **H2 (`L-SIZE`):** ít nhất `30%` box vượt cùng một cận của Bảng 4.3.
  - **H3 (`L-YAW`):** ít nhất `5` cặp `Cyclist–Car`, tỷ lệ lệch yaw `> 150°` trong bán kính `10 m` đạt ít nhất `50%` (script đo thêm ngưỡng `8 m / 135°` theo đề và báo riêng hai phép đo).
- **Ngân sách 40 lượt (`7, 8, 6, 6, 6, 7`):** gồm `24` lượt vòng 2, `12` lượt xác minh vòng 3 và `4` lượt dự phòng. Trong hồ sơ đối chiếu trực quan phục vụ báo cáo P1 trên gói chính thức `data/lo1…lo6`, ghi nhận **`38/40` lượt T4** (`lo1: 7/7`, `lo2: 6/8`, `lo3: 6/6`, `lo4: 6/6`, `lo5: 6/6`, `lo6: 7/7`), còn **`2` lượt dự phòng ở `lo2`**, có một box trùng định danh với mẫu QC là `lo6/s01f43/p2`. T6 được ghi thành lượt riêng; 60 mẫu QC không trùng nhau trong tập QC. Chưa có xác minh độc lập cho box trùng T4–T6. Hiện trên nhánh `main` (`6e345eb`), [audit_log.csv](../../ket-qua/audit_log.csv) đang chỉ ghi `12` dòng `OK` tổng hợp (`V01–V12`, `2` mục/lô) chưa khớp các ảnh lỗi thực tế.
- **Xác minh nguồn chính thức:** Đã dựng 4 task CVAT cục bộ trên Docker (`http://localhost:8080`, tiền tố `D25-NHOM42-P1-LAPTOP-`: task `62/63` cho `lo5` gốc/cuối `182/172` box; task `64/65` cho `lo6` gốc/cuối `192/180` box), đọc ngược khớp 100% với `data/lo5..lo6/prelabel.json` và `ket-qua/lo5..lo6_fixed.json`; loại bỏ hoàn toàn nguồn `Data-VF` cũ từ Day 14 do không khớp hệ quy chiếu/calibration Day 25.

## 2. Nhận định vòng 1: `lo1` và `lo2`

Số liệu đối chiếu trực tiếp giữa `data/lo*/prelabel.json`, [báo cáo trước sửa](../../ket-qua/batch_report.json), `ket-qua/lo*_fixed.json` và [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json) (trong bán kính ngang `50 m`):

| Lô | Số liệu gốc → cuối & Cờ | Phân tích P1 và kết quả kiểm chứng |
|---|---|---|
| `lo1` | `220 → 112` box (xóa `108` box vùng `\|y\| >= 7,5 m` trên 6 frame: `63/69` Cyclist, `43/142` Car, `2/9` Pedestrian). Car hẹp `< 1,70 m` giảm từ `52/141` (`36,9%`) còn `32/98` (`32,7%`). | Kiểm tra trực quan `7/7` lượt T4 gồm cả **3 box đã xóa** (`pp_id=268` mang `score=0,9376` 225 điểm, `s05f39:p1` 535 điểm, `s01f29:p37` 434 điểm) đều là **box ma `E6` trên cây/bụi ven đường**, hỗ trợ việc xóa ở ba trường hợp đã đối chiếu; chưa đủ để loại trừ `E5` trong toàn bộ 108 box đã xóa; Car thật `s01f59:p6` (`OK`) ôm sát thân xe, `s01f59:p15` là `E6` trúng thân xe ego `(0,50, 0,06)`, `s03f21:p5` là `E4`. So với `lo3–lo6`, mức Car hẹp `32,7%` là sai lệch chung của model. |
| `lo2` | `145 → 136` box (xóa `9` Cyclist). **145/145 box gốc và 136/136 box cuối thiếu đồng thời `pp_id` và `score`** (`L-OTHER`, [TK-3](../../ket-qua/tickets/TK-3.md)). `1/2` Bus ngắn hơn `10 m`; `57/57` Car đủ điểm vượt `off > 0,5 m` (`med_off = 1,503 m`). | Kiểm tra trực quan `6/8` lượt T4 **chưa ủng hộ giả thuyết `L-XY`**: xe buýt `12,36 m` `s04f12:p15` (`OK` dù `off=5,23 m`), `s01f44:p17` (`OK`), `s03f33:p4`, `s04f12:p4` và minibus `6,35 m` `s05f28:p8` đều ôm đúng thân xe; lệch tâm chỉ do LiDAR quét một mặt xe. Tuy nhiên ở QC phát hiện `s04f12:p17` (`1.596` điểm) là BMW X1 SUV (`Car`) bị gán nhầm `Truck` (`E4`) và ngược `180°` (`E1`, `yaw=178,1°`), lọt bảng do khoảng `Truck` trùm `Car`. |

## 3. Vòng 2 (`lo6`), vòng 3 (`lo5`) và rà chéo các lô khác

- **`lo6` (Vòng 2, `7/7` lượt T4 + `10` mẫu QC):** Gói gốc `lo6` bị nâng độ cao `z` trên **cả 3 lớp** so với nền địa phương (`Car +0,518 m` trên `117` mẫu; `Cyclist +0,555 m` trên `56` mẫu; `Pedestrian +0,873 m` trên `5` mẫu — trong khi 5 lô kia chỉ `+0,005` đến `+0,213 m`). Nhóm mới hạ `90 Car` (`dz = -0,45 m`), đưa trung vị Car về `+0,138 m` (`n=110`, đã xác nhận đạt `OK` trên xe thật `s04f47:p8` 2.745 điểm, `gap +0,153 m`), nhưng **bỏ sót hoàn toàn `Cyclist` (`+0,546 m` trên 51 box, `39/54` lệch `>= 0,30 m`, `36/54 E2`) và `Pedestrian` (`+0,873 m`)**. Dù 2 mẫu nhiều điểm T4 (`s05f41:p22` xe buýt, `s03f57:p23` bụi cây) là `E6`, lượt QC trên `lo6 s01f56:p28` xác nhận trực tiếp một Cyclist thật trên dải phân cách vẫn bay `+0,5458 m` (cắt hụt bánh xe), cộng `Car s01f56:p35` bay `+0,8360 m` và `7/10 E6`. Từ hồ sơ đối chiếu, đề xuất `lo6` **Rework** do nghi còn lỗi `L-Z` cả lô (`root_cause = quy trình`), trái với nhãn `Release` trên nhánh `main` (`6e345eb`).
- **`lo5` (Vòng 3, `6/6` lượt T4 + `10` mẫu QC):** Sau xóa `10` box ở `s01f18` còn `172` box, `Car` (`4,12×1,74×1,50 m`, `gap +0,145 m`, `24,6%` hẹp) và `Cyclist` (`gap +0,033 m`) đồng nhất với các lô nền. Cờ `8/10` Pedestrian dài `> 0,90 m` rơi vào mẫu nhỏ bị cây/bụi `E6` chi phối (xác nhận ở T4 `s01f18:p14` 122 điểm, `s05f19:p31` 55 điểm và QC `s01f40:p29` cột thân cây `353` điểm), nên bác bỏ việc co giãn hàng loạt Pedestrian.
- **Đối chiếu `lo3` (`6/6` T4 + `12` QC) và `lo4` (`6/6` T4 + `9` QC):**
  - `lo3`: `H3` có `8/21` cặp ở ngưỡng `10 m / 150°`; phép đo bổ sung `8 m / 135°` có `7/17` cặp, đều `< 50%`, gặp `E1` đơn lẻ ở `s03f14` (`p25` ở T4 và `p5` ở QC đều ngược `180°`), không có lỗi lặp toàn lớp ngoài nền `E6` chung.
  - `lo4`: Trước sửa `135/135` Car hẹp (`3,54×1,49×1,27 m`, `0%` đạt Bảng 4.3); sau phép scale `1,15/1,16/1,18` (`--keep-base`) đạt `4,07×1,73×1,50 m` (`70/127 = 55,12%`, khớp `54,6%–71,1%` ở `lo1/lo3/lo5/lo6`) và 3 Car thật ở T4 ôm khít thân xe (`s04f27:p7 OK`), còn 2 Car hẹp kiểm tra đều là `E6` trên thân xe ego (`r < 0,5 m`).

## 4. Căn cứ đề xuất quyết định và những điểm cần thống nhất

Luật `README.md` và `RUBRIC.md` quy định: **chỉ đánh giá trên bản cuối**; hoàn tác nếu sửa làm xấu đi; `Hold` khi thiếu bằng chứng; **nếu các lô khác của cùng model cũng lệch giống hệt thì ghi vào báo cáo lỗi model và lô vẫn `Release`** (*"Lỗi lẻ mà model nào cũng có không làm lô hỏng... Lô đã sửa tốt mà ghi Rework được 0 điểm"*); chỉ `Rework` khi còn mã `L-*` lặp trên cả một class lệch rõ so với các lô kia hoặc công sửa vượt `1,2×` bản gốc.

- **Kết quả ghi trong hồ sơ đối chiếu 60 mẫu QC (`seed = "42"`, trên `data/lo1…lo6`, đã lưu tại `local/backup_2301/`, chờ P1 xác nhận):** trong 60 mẫu có **`24/60` (`40,0%`) là box ma `E6`** trên bụi cây/cột/lan can (`lo1: 2/10`, `lo2: 0/9`, `lo3: 5/12`, `lo4: 4/9`, `lo5: 6/10`, `lo6: 7/10`) và ở 6 tệp cuối vẫn còn **`31` box trong bán kính xe ego `r < 2,5 m`** (`lo1: 6, lo2: 1, lo3: 7, lo4: 5, lo5: 5, lo6: 7`). Vì `E6` là lỗi chung lặp đều ở cả 5 lô PointPillars (`TK-4` cục bộ) còn `lo4` đã sửa xong `L-SIZE`, đề xuất theo cách áp dụng `README`/`RUBRIC` là **`lo1–lo5: Release`** (`lo2` ghi `quy trình` cho `L-OTHER` [TK-3](../../ket-qua/tickets/TK-3.md)), và **`lo6: Rework` (`root_cause = quy trình`)** do còn `L-Z` trên toàn lớp `Cyclist` & `Pedestrian`.
- **Những điểm chưa thống nhất với bản `main` (`6e345eb`) vừa pull từ nhóm:**
  1. [qc.csv](../../ket-qua/qc.csv) trên `main` ghi toàn bộ `60/60 OK` dưới tên `P1` (trái thực tế ảnh chính thức, kể cả `lo1 s03f49:p5` 1 điểm trên bụi cây hay `lo6 s03f57:p7` `base=+0,5485 m` trên cột đèn).
  2. [audit_log.csv](../../ket-qua/audit_log.csv) trên `main` ghi `12` dòng tổng hợp `OK` (`V01–V12`), trong đó `lo3 s03f14:p25` thực tế ngược `180°` (`E1`) và `lo5 s01f40:p18` (`r=0,49 m`) nằm trên thân xe ego (`E6`).
  3. [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json) và [group_report.md](../../report/team/group_report.md) trên `main` đang kết luận **`lo1: Hold`** (vì máy đồng đội thiếu `data/lo1/prelabel.json`) và **`lo6: Release`** (bỏ sót `L-Z` Cyclist `+0,546 m` / Pedestrian `+0,873 m` trong chính `batch_report_sau_sua.json`).
  4. Chưa có đáp án T7 của Coach và biên bản phản biện T8 (`verdict_revised.json` chưa tạo).

## 5. Phiếu cá nhân tổng hợp

| Phần | Kết luận từ hồ sơ đối chiếu nguồn chính thức, chờ P1 xác nhận | So với bản `main` (`6e345eb`) & việc cần chốt |
|---|---|---|
| T1 | Frame Day 24 `s03f33`: công sửa `3,6` so với vẽ mới `5` (tiết kiệm `28%`), `pre → v1` từ `12` lên `18` (`prelabel_report.md`). | Khớp số liệu trong hồ sơ nhóm (`7/11` box gốc bị xóa cũng là `E6` cây/bụi). |
| Vòng 1 · `lo1, lo2` | Đọc `batch_report*.json`, `data/lo1..lo2`; `7/7` (`lo1`) xác nhận `3` box xóa gồm `pp_id=268 score=0,9376` là `E6` (không `E5`); `6/8` (`lo2`) bác bỏ `L-XY` (Bus `s04f12:p15` `OK` dù `off=5,23 m`). | Trên `main`, `lo1` bị giữ `Hold` do thiếu `data/lo1` và `lo2` lọt `s04f12:p17` (`Car→Truck`, ngược `180°`). Cần đồng bộ lại trước `submit-d25`. |
| Vòng 2 · `lo6` | `7/7` T4 (`s04f47:p8 OK`, 2 Cyc T4 `E6`) + `10/10` QC (`s01f56:p28` Cyclist thật `+0,546 m`, `s01f56:p35` Car `+0,836 m`, `7/10 E6`). `Cyclist` `+0,546 m` & `Ped` `+0,873 m` chưa được hạ. | Trên `main`, `lo6` bị ghi `10/10 OK` và `Release` -> rủi ro mất điểm quyết định theo `RUBRIC.md`. |
| Vòng 3 · `lo5` | `6/6` T4 + `10/10` QC (`s01f18:p14`, `s05f19:p31`, `s01f40:p29` đều là `E6` cây/bụi chi phối `8/10 Ped > 0,90 m`; `Car s02f33:p11` bám xe thật). | Không co giãn/dịch hàng loạt Pedestrian; giữ `Release` và ghi lỗi `E6` chung. |
| Cảnh báo cần phản biện | 1) `L-XY` cả 6 lô (điển hình `lo2` `57/57` Car, Bus `off=5,23 m`) là dương tính giả do LiDAR chỉ quét một mặt xe. 2) `E6` (`24/60` QC, `31` box ego `r<2,5 m`) đẩy cao tỷ lệ lỗi ở `lo3–lo5` dù không lệch riêng so với model nền. | Dẫn số đo T4/QC trực tiếp vào phản biện T8; không để đồng đội quy nhầm `P1` đã chấm `60/60 OK`. |
| Một box ban đầu định giữ nhưng hồ sơ đối chiếu cho thấy cần sửa | `lo6/s01f56:p28`: hồ sơ ban đầu chưa đề xuất sửa Cyclist vì hai mẫu T4 là `E6`. Đối chiếu bổ sung ghi nhận Cyclist thật có đáy cao `+0,546 m`, cắt hụt bánh xe; do đó cần kiểm trực tiếp và sửa độ cao của box này. Không tự áp dụng cùng mức dịch cho cả lớp khi chưa xác minh nền từng trường hợp. | Đã lưu toàn bộ bộ chứng cứ cục bộ tại `local/backup_2301/` chờ thống nhất nhóm để cập nhật `ket-qua/*`. |
| Sau T7–T8 | Chưa có đáp án Coach T7 và biên bản phản biện T8. | Bổ sung mục "điều tôi bỏ sót" sau công bố T7 và ghi `verdict_revised.json` nếu đổi quyết định. |

## 6. Exit ticket

### Câu 1. Lỗi cả lô khác lỗi một box thế nào?

Lỗi một box là sai lệch cục bộ ở từng trường hợp riêng (ví dụ `E2`: đáy một box lệch mặt đất hơn `0,30 m` như `lo3 s05f24:p13` chìm `-0,717 m`). Lỗi cả lô (`L-*`) là cùng một kiểu sai lặp lại có hệ thống trên cả một class trong lô và **lệch rõ so với các lô khác của cùng model**, cần thống kê toàn lô kết hợp xác minh trực quan. Ví dụ **L-SIZE ở `lo4` trước sửa**: `135/135` Car rộng dưới `1,70 m`, trung vị `3,54 × 1,49 × 1,27 m` (`0%` đạt Bảng 4.3), trong khi 4 lô PointPillars còn lại có trung vị rộng Car `1,72–1,74 m`. Số liệu kiểm chứng nằm trong [batch_report.json](../../ket-qua/batch_report.json) (`evidence.Car`), sau đó kiểm trên ảnh thật để tách xe thật (`s04f27:p7`) với box ma xe ego (`s04f27:p9`).

### Câu 2. Sau sửa, bằng chứng nào khiến giữ hoặc hoàn tác phép sửa?

Phải so chỉ số trước/sau trên cùng các box khi có thể, kiểm tác dụng phụ trên các lớp/box vốn đúng, và soi trực quan ít nhất hai box ở hai frame khác nhau. Ví dụ tại **`lo6`**: phép hạ `dz = -0,45 m` trên `90 Car` (`gap > 0,30 m`) đưa trung vị đáy–nền Car từ `+0,518 m` (`n=117`) xuống `+0,138 m` (`n=110`), và kiểm tra trực quan trên SUV trắng `s04f47:p8` (`2.745` điểm, `gap +0,153 m`) xác nhận xe thật ôm sát đất không bị lún -> **giữ phép hạ Car** (nếu hạ mù toàn bộ box từ `+0,159 m` sẽ tụt lún xuống `-0,291 m` thì phải hoàn tác). Tuy nhiên, `Cyclist` của `lo6` vẫn còn trung vị đáy–nền **`+0,546 m`** (`39/54` lệch `>= 0,30 m`): lúc T4 hai mẫu nhiều điểm `s05f41:p22` và `s03f57:p23` là `E6` nên chưa hạ vội, nhưng đến QC T6 phát hiện Cyclist thật `s01f56:p28` vẫn bay `+0,546 m` (kèm `Pedestrian +0,873 m`) -> giữ bản cuối nguyên hash để chốt **`lo6 = Rework` (`quy trình`)**.

### Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?

Xem đầy đủ cả **7** box trong bán kính `50 m`, bắt buộc chọn **Hold**, ghi trường `"qc_shortfall"` vào mục lô tương ứng trong `diagnosis.json` (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`), đồng thời ghi rõ số box thực tế và `seed` trong `decision.md`. Nếu tổng quần thể các lô khác cho phép thì rút bù cho đủ tổng `60` mẫu QC toàn nhóm, nhưng vẫn giữ **Hold** cho lô thiếu mẫu đến lúc nộp bài (lưu ý thiếu người chấm không phải thiếu số box đủ điều kiện). Hiện cả 6 lô đều có trên 8 box đủ điều kiện (`lo1..lo6`: `111, 105, 174, 162, 172, 180` trong `50 m`) nên chưa kích hoạt ngoại lệ này.

## 7. Điều còn phân vân và phần sau T7–T8

Từ việc đối chiếu hồ sơ, tôi còn phân vân về phạm vi lỗi độ cao ở `lo6` và tính hợp lệ của các box đã xóa ở `lo1`. Trung vị và tỷ lệ cảnh báo giúp chọn trường hợp cần xem, nhưng không đủ để kết luận mọi box sai hoặc mọi lần xóa đều đúng. Ba box đã xóa được đối chiếu không đại diện cho toàn bộ 108 box của `lo1`; mẫu QC chỉ lấy từ box còn lại nên không đo được số vật bị bỏ sót.

Điều rút ra trước khi có đáp án: cần phân biệt lỗi riêng cả lô với lỗi model chung; giữ riêng số đo, nhận định trực quan và xác nhận của người xem. Chênh lệch giữa hai trung vị dùng tập mẫu khác nhau không chứng minh tác dụng sửa trên từng box.

**Sau T7–T8:** Chưa có đáp án Coach và chưa diễn ra phản biện theo thông tin hiện có. Vì vậy chưa thể ghi “điều tôi bỏ sót sau công bố” hoặc kết luận đã đổi quyết định sau phản biện. Khi có kết quả, bổ sung mã lỗi được xác nhận/bác bỏ, frame/box dẫn chứng và lý do giữ hoặc đổi quyết định. Chỉ tạo `verdict_revised.json` khi có quyết định thay đổi theo quy định.

**Các điều kiện còn lại để chốt nộp:** P1 xác nhận các lượt trực tiếp thực hiện; nhóm giải quyết chênh lệch giữa hồ sơ đối chiếu và `audit_log.csv`, `qc.csv`, `diagnosis.json`, `decision.md`, báo cáo nhóm; bổ sung kết quả T7–T8. Không dùng báo cáo này để xác nhận thay cho người xem hoặc ghi nhận một hoạt động chưa diễn ra.

Nguồn chính thức trên nhánh hiện tại: [TEAM](../../TEAM.md), [kế hoạch kiểm định](../../ket-qua/audit_plan.md), [báo cáo trước sửa](../../ket-qua/batch_report.json), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json), [báo cáo lỗi model](../../ket-qua/model_defect_report.md), [nhật ký sửa](../../ket-qua/fix_log.csv), [quyết định nhóm](../../ket-qua/decision.md), [chẩn đoán](../../ket-qua/diagnosis.json), [phiếu QC](../../ket-qua/qc.csv), [báo cáo nhóm](../../report/team/group_report.md), [phiếu cá nhân gốc](../../ngay-25/phieu-ca-nhan.md).

## Chốt theo verdict teammate sau khóa

User chỉ định lấy kết luận báo cáo P1 làm cuối: lo1–lo5 Release, lo6 Rework; lo1 đổi từ Hold, lo6 đổi từ Release và ghi root_cause quy trình. Bản đổi nằm ở [verdict_revised.json](../../ket-qua/verdict_revised.json). Nguồn teammate nêu 24/60 E6 và chưa xác nhận thông tin P1 chấm 60/60 OK trên máy P3. Không coi số OK trong hồ sơ khóa là kết quả QC cuối. Lo6 còn Cyclist median gap +0,546 m và Pedestrian +0,873 m sau phép hạ Car; lo1 được chốt theo chỉ dẫn user dù chưa truy vết đủ 108 box xóa. Chưa có đáp án Coach hoặc phản biện lớp, không thêm thao tác hay trải nghiệm cá nhân chưa được xác nhận. Chi tiết và giới hạn tại [báo cáo nhóm](group_report.md).
