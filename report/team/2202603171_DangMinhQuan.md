# Báo cáo cá nhân · Day 25 · Đặng Minh Quân

> **Kết luận cuối sau khóa:** Theo chỉ dẫn user, áp dụng verdict teammate: **lo1–lo5 Release, lo6 Rework (root_cause: quy trình)**. Xem [revision](../../ket-qua/verdict_revised.json) và [báo cáo nhóm cuối](group_report.md). P1 không xác nhận thông tin 60/60 OK trên máy P3; các đoạn dưới giữ nội dung lịch sử, không dùng làm xác nhận QC cuối. Chưa có đáp án Coach; agent không thực hiện kiểm trực quan độc lập trên gói Day25 chính thức.

- MSSV chính thức: 2A202603171. Mã số dùng trong tên file để khớp TEAM/checker: 2202603171.
- Mã vai: P3. Nhóm Nhom42, L2A ca sáng.
- Phần việc theo TEAM: viết script đo cả lô `src/batch_checks.py` và công cụ sửa lô `scripts/fix_lot.py`.

Báo cáo tổng hợp từ hồ sơ nhóm. Người xác nhận ảnh T4 và 60 mẫu QC T6 là P1, ngồi dùng máy của P3 do sự cố kỹ thuật; máy dùng không thay đổi mã vai của người xem.

## Phần việc P3

Ở chặng T3, tôi mở rộng `batch_checks.py` để đo theo từng class trong mỗi lô: trung vị dài/rộng/cao và tỷ lệ nằm trong ba khoảng của Bảng 4.3, độ cao đáy so với chuẩn lớp và điểm nền ở vành đai quanh box, lệch tâm XY, tỷ lệ Cyclist ngược hướng với Car gần nhất, và tỷ lệ box theo từng mã E1–E8. Script xuất `batch_report.json` và `flags.csv`; `script_note.md` ghi lại chỗ cờ dễ báo nhầm và giới hạn của phép đo.

Hai phép sửa cả lô trong nhóm được áp bằng `fix_lot.py`:

- **lo4 · L-SIZE (Car).** Toàn bộ 135 Car gốc hẹp hơn cận 1,70 m, trung vị rộng 1,486 m; năm lô còn lại có trung vị rộng Car từ 1,72 đến 1,83 m. Tôi scale dài/rộng/cao lần lượt 1,15/1,16/1,18 và giữ nguyên đáy cho 135 box. Bản cuối có trung vị rộng Car 1,728 m và 70/127 Car đạt cả ba khoảng kích thước (55,12%).
- **lo6 · L-Z (Car).** 99/128 Car có đáy cao hơn chuẩn lớp ít nhất 0,30 m; trên 117 Car ước lượng được nền, trung vị khoảng cách có dấu đáy–đất là +0,518 m. Tôi hạ `dz −0,45 m` chỉ cho 90 Car có gap trên 0,30 m. Bản cuối trên 110 mẫu nền còn lại trung vị gap +0,138 m. Hai số này không trên cùng tập cặp, nên không quy toàn bộ chênh lệch cho riêng phép dịch.

Theo bảng chia vòng 5 người trong TEAM, phần T4 của tôi: vòng 1 đọc báo cáo script ở **lo4**; vòng 2 mở box và sửa **lo3, lo4**; vòng 3 xác minh sau sửa **lo1, lo2**.

Hồ sơ nhóm có 936 box cuối, 904 box trong bán kính 50 m. Tổng cờ script giảm từ 1.535 xuống 1.168, nhưng quần thể cũng giảm từ 1.060 xuống 904 box, nên mức giảm số cờ một mình không chứng minh tỷ lệ sửa đúng. Chưa có nhãn Gold/đáp án Coach để đo precision/recall của cờ.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Bằng chứng / số liệu |
|---|---|---|
| T1 · Frame đo mốc | Frame nhóm `s03f33`, công sửa 3,6 đơn vị, tiết kiệm 28% so với vẽ mới năm box cuối của lượt đo | `prelabel_report.md`; pre-label 11 cuboid, giữ 3, sửa 1, xóa 7, thêm 1 |
| Vòng 1 · lo4 | Đọc dấu hiệu L-SIZE trên Car: cả lô hẹp cùng một cận, trong khi Cyclist cùng lô đạt khoảng kích thước | 135/135 Car dưới 1,70 m, median rộng 1,486 m; 97% Cyclist đạt cả ba khoảng; `script_note.md`, `batch_report.json` |
| Vòng 2 · lo3, lo4 | Ở lo4 áp phép scale Car như trên. Ở lo3 kiểm cặp Cyclist–Car ngược hướng nhưng chưa đạt ngưỡng cả lô | lo3: 7/17 cặp lệch >135° trong 8 m (8/21 ở ngưỡng 10 m/150°), dưới 50% nên không bật L-YAW; `fix_log.csv`, `script_note.md` |
| Vòng 3 · lo1, lo2 | Xác minh bản cuối sau sửa. lo1 giữ Hold; lo2 Release nhưng lỗi thuộc tính được để mở ở phiếu lỗi | lo1 xóa 108/220 box, Cyclist trong 50 m giảm 69 xuống 6 và chưa truy được box gốc; lo2 thiếu cả `pp_id` và `pp_score` trên 145/145 box; `decision.md`, `diagnosis.json` |
| Cảnh báo tôi cho là cần phản biện | L-XY xuất hiện ở cả sáu lô; chưa đủ cơ sở để gọi là báo nhầm chắc chắn | LiDAR thường chỉ thu mặt xe hướng về cảm biến nên tâm điểm lệch khỏi tâm xe dù box đặt đúng; cần Gold hoặc xem view bên để xác nhận |
| Box tôi định giữ nhưng xem kỹ lại phải sửa | Ở T1, Car `pp_id 1` ban đầu hướng sai; đối chiếu cam03 thấy xe đi về phía trước nên phải sửa yaw | Hướng đổi từ 1,538 thành 4,680 rad; `prelabel_report.md` |

Điểm còn để mở: lo1 mất 108 box mà chưa có danh sách ID/hình học gốc, nên không loại trừ được vật bị thiếu (E5). Chưa có đáp án T7 và biên bản phản biện T8, nên chưa viết kết luận cá nhân sau khi Coach công bố.

## Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Lỗi một box rơi vào một trường hợp riêng lẻ; lỗi cả lô lặp có hệ thống trên nhiều box cùng class và phải đối chiếu với các lô khác mới thấy rõ. Ví dụ mã **L-SIZE** ở lo4: 135/135 Car có chiều rộng dưới 1,70 m, median rộng 1,486 m, trong khi năm lô còn lại median rộng Car ở khoảng 1,72–1,83 m. Số này tra được trong `batch_report.json` (mục `evidence.Car.w`) và bảng đầu `script_note.md` để người khác xác minh.

### 2. Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?

Tôi giữ phép sửa khi chỉ số trước/sau cải thiện và ít nhất hai box khác ở hai frame vẫn khớp với vật thật khi đối chiếu cùng box gốc/cuối; hoàn tác nếu box vốn đúng bị chìm hoặc chỉ số trên cùng tập dữ liệu xấu đi. Ở lo6, median gap Car trước sửa +0,518 m trên 117 mẫu nền, sau sửa +0,138 m trên 110 mẫu nền; vì đây là hai quần thể khác nhau, nhóm chỉ hạ 90 Car có gap >0,30 m thay vì hạ toàn bộ — một thử hạ toàn bộ có thể đẩy một box từ +0,159 xuống −0,291 m. Phép giữ lại được xác minh thêm trên `s01f43:p3` và `s01f56:p3` ở `fix_log.csv`.

### 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?

Xem hết cả 7 box, chọn **Hold** và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; ghi số mẫu thực tế và seed trong `decision.md`. Nếu tổng quần thể cho phép, rút bù từ lô khác cho đủ 60 mẫu, nhưng vẫn giữ Hold cho lô thiếu mẫu đến lúc nộp. Hiện cả sáu lô đều trên 8 box đủ điều kiện nên ngoại lệ này chưa được áp dụng.

Nguồn: [quyết định nhóm](../../ket-qua/decision.md), [chẩn đoán sáu lô](../../ket-qua/diagnosis.json), [báo cáo script trước sửa](../../ket-qua/batch_report.json), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json), [nhật ký sửa](../../ket-qua/fix_log.csv), [ghi chú script](../../ket-qua/script_note.md), [báo cáo T1](../../ket-qua/prelabel_report.md), [phiếu cá nhân gốc](../../ngay-25/phieu-ca-nhan.md).

## Bổ sung sau tự phản biện nội bộ

Theo phạm vi user thống nhất, báo cáo nhóm đã bổ sung bốn câu tự phản biện bằng số liệu sau lock-d25. Đối chiếu QC P1: 48/60 mẫu có cờ script, với 77 lượt mã; điều này chưa phải độ đúng/sai so Gold. RAR mới xác nhận đủ 936 box cuối và danh tính frame của sáu task nguồn sau chỉnh sửa, chưa chứa bộ 1.092 dự đoán detector ban đầu. Export T1/job74 hiện có 4 box, khác lần đo lịch sử 5 box và 28% tiết kiệm; chưa tái tính cho bản mới. Giữ Hold lo1, Release lo2–lo6. Chưa có đáp án Coach hoặc phản biện lớp; không thêm trải nghiệm cá nhân hay đổi quyết định sau khóa.

Nguồn bổ sung: [tự phản biện và kết luận nhóm](group_report.md), [đối soát bản xuất](../../ket-qua/export_reconciliation.md).

## Chốt theo verdict teammate sau khóa

User chỉ định lấy kết luận báo cáo P1 làm cuối: lo1–lo5 Release, lo6 Rework; lo1 đổi từ Hold, lo6 đổi từ Release và ghi root_cause quy trình. Bản đổi nằm ở [verdict_revised.json](../../ket-qua/verdict_revised.json). Nguồn teammate nêu 24/60 E6 và chưa xác nhận thông tin P1 chấm 60/60 OK trên máy P3. Không coi số OK trong hồ sơ khóa là kết quả QC cuối. Lo6 còn Cyclist median gap +0,546 m và Pedestrian +0,873 m sau phép hạ Car; lo1 được chốt theo chỉ dẫn user dù chưa truy vết đủ 108 box xóa. Chưa có đáp án Coach hoặc phản biện lớp, không thêm thao tác hay trải nghiệm cá nhân chưa được xác nhận. Chi tiết và giới hạn tại [báo cáo nhóm](group_report.md).
