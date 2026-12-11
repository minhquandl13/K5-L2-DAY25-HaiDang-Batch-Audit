# Báo cáo cá nhân · Day 25 · Nguyễn Hải Đăng

> **Kết luận cuối sau khóa:** Theo chỉ dẫn user, áp dụng verdict teammate: **lo1–lo5 Release, lo6 Rework (root_cause: quy trình)**. Xem [revision](../../ket-qua/verdict_revised.json) và [báo cáo nhóm cuối](group_report.md). P1 không xác nhận thông tin 60/60 OK trên máy P3; các đoạn dưới giữ nội dung lịch sử, không dùng làm xác nhận QC cuối. Chưa có đáp án Coach; agent không thực hiện kiểm trực quan độc lập trên gói Day25 chính thức.

- MSSV: 2A202603190.
- Mã vai: P4. Nhóm Nhom42, L2A ca sáng.
- Phần việc theo TEAM: QC 60 box và quyết định.

Báo cáo tập trung vào phần tổng hợp QC và quyết định của vai P4. Người xác minh ảnh và xác nhận 60 mẫu QC là P1, sử dụng máy của P3 do sự cố kỹ thuật. Kết quả xác nhận này là nguồn cho phần QC dưới đây.

## Phần việc P4 và kết quả QC

Phần tổng hợp hồ sơ P4 gồm đối soát danh sách 60 mẫu với sáu JSON cuối, kiểm số mẫu từng lô và hash, tổng hợp kết quả P1 xác nhận vào `qc.csv`, đối chiếu quyết định trong `decision.md` và `diagnosis.json`. Mẫu dùng seed `random.seed("42")`, không trùng, thuộc bản cuối và nằm trong bán kính ngang 50 m.

| Lô | Mẫu QC | OK | Lỗi chinh | Lỗi nang | Quyết định |
|---|---:|---:|---:|---:|---|
| lo1 | 10 | 10 | 0 | 0 | Hold |
| lo2 | 9 | 9 | 0 | 0 | Release |
| lo3 | 12 | 12 | 0 | 0 | Release |
| lo4 | 9 | 9 | 0 | 0 | Release |
| lo5 | 10 | 10 | 0 | 0 | Release |
| lo6 | 10 | 10 | 0 | 0 | Release |
| **Tổng** | **60** | **60** | **0** | **0** | **1 Hold, 5 Release** |

Hồ sơ nhóm có 936 box cuối, 904 trong 50 m. Cả sáu lô đều đủ ít nhất 8 mẫu QC, không cần `qc_shortfall`. Kết quả 60/60 OK lấy từ xác nhận của P1; các cờ script vẫn được lưu làm số liệu sàng lọc.

Giữ Hold lo1 dù mẫu QC đạt: lô này xóa 108/220 box, Cyclist trong 50 m giảm từ 69 xuống 6, nhưng chưa có dữ liệu gốc để truy vết từng box xóa. QC trên các box còn lại chưa đánh giá được vật bị thiếu. Lo2–lo6 Release theo kết quả QC và số đo hiện có.

Nhật ký T4 tổng hợp 12 mục xác minh, công cụ đếm 12/40 và còn 28 theo hồ sơ. Các lượt này ghi reviewer P1; T6 riêng 60 mẫu không tính vào ngân sách T4. Chưa đối chiếu đầy đủ số lần mở lại tại máy nguồn.

## Phiếu cá nhân

Phân công T4 theo TEAM: vòng 1 lo5; vòng 2 lo5; vòng 3 lo3. Bảng dưới tổng hợp bằng chứng liên quan đến phần việc P4; việc đổi người qua đủ ba vòng chưa có biên bản.

| Phần | Kết luận theo hồ sơ | Bằng chứng / phần còn thiếu |
|---|---|---|
| T1 | Frame nhóm s03f33, công sửa 3,6; tiết kiệm 28% | prelabel_report.md; chưa có log riêng của thành viên |
| Vòng 1 · lo5 | Đối chiếu dấu hiệu kích thước Car với các lô khác | Car gốc có 33/123 box hẹp hơn 1,70 m, median rộng 1,741 m; đây là số sàng lọc trong script_note.md |
| Vòng 2 · lo5 | Giữ bản cuối trong hồ sơ QC; chưa có bằng chứng lỗi cả lô còn lại | Bản cuối có 172 box, trong đó 114 Car; fix_log.csv ghi số lượng xóa và phần truy vết còn thiếu |
| Vòng 3 · lo3 | Tổng hợp kết quả 12/12 mẫu QC OK từ P1 | P1 xác nhận trên máy P3; việc đổi người theo phân công còn thiếu biên bản |
| Cảnh báo cần phản biện | L-XY xuất hiện cả sáu lô | Tâm điểm có thể lệch do chỉ thu được mặt gần; chưa có Gold để gọi chắc là cảnh báo nhầm |
| Box định giữ nhưng cần sửa | Chưa có quyết định cá nhân được ghi nhận | Ví dụ nhóm về lo6 có trong TK-2; không gán ví dụ đó thành trải nghiệm của thành viên |

Điểm còn cần đối chiếu là tác động của việc xóa box ở lo1. Tổng cờ script giảm từ 1.535 xuống 1.168 nhưng quần thể cũng giảm từ 1.060 xuống 904 box, nên không dùng mức giảm số cờ để kết luận tỷ lệ sửa đúng. Chưa có đáp án T7 hoặc biên bản phản biện T8 để ghi kết luận sau công bố của Coach.

## Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Lỗi một box chỉ xuất hiện ở trường hợp riêng; lỗi cả lô lặp có hệ thống trên nhiều box cùng class, cần đối chiếu với lô khác. Ví dụ L-SIZE ở lo4: 135/135 Car gốc có rộng dưới 1,70 m, median rộng 1,486 m, trong khi năm lô khác khoảng 1,72–1,83 m. Đây là bằng chứng sàng lọc có số, vẫn cần kiểm vật thật để kết luận nguyên nhân.

### 2. Sau sửa, bằng chứng nào cho giữ hoặc hoàn tác?

Lo6 có median gap Car +0,518 m trước sửa với 117 mẫu nền và +0,138 m ở bản cuối với 110 mẫu. Đây là hai quần thể khác nhau. Để giữ phép sửa cần kiểm ít nhất hai box khác ở hai frame và đối chiếu cùng box trước/sau. Hoàn tác nếu box vốn đúng bị chìm hoặc chỉ số trên cùng tập xấu đi. Checklist bàn giao nêu thử hạ toàn bộ có thể đưa một box từ +0,159 xuống −0,291 m, nên nhóm chỉ hạ 90 Car có gap trên 0,30 m. P1 đã xác nhận ảnh và QC OK trên máy P3. Phần đối chiếu từng cặp box gốc/cuối vẫn cần dữ liệu gốc.

### 3. Nếu chỉ còn 7 box đủ điều kiện QC?

Xem đủ cả 7, chọn Hold và ghi lý do ở qc_shortfall trong diagnosis.json. Ghi số thực tế và seed trong decision.md. Rút bù từ lô khác cho đủ 60 nếu tổng quần thể cho phép, nhưng vẫn giữ Hold cho lô thiếu mẫu đến khi nộp. Hiện sáu lô đều trên 8 box đủ điều kiện nên không áp dụng ngoại lệ này.

Nguồn: [phiếu QC](../../ket-qua/qc.csv), [quyết định nhóm](../../ket-qua/decision.md), [chẩn đoán sáu lô](../../ket-qua/diagnosis.json), [báo cáo lỗi model](../../ket-qua/model_defect_report.md), [phiếu cá nhân gốc](../../ngay-25/phieu-ca-nhan.md).

## Bổ sung sau tự phản biện nội bộ

Theo phạm vi user thống nhất, báo cáo nhóm đã bổ sung bốn câu tự phản biện bằng số liệu sau lock-d25. Đối chiếu QC P1: 48/60 mẫu có cờ script, với 77 lượt mã; điều này chưa phải độ đúng/sai so Gold. RAR mới xác nhận đủ 936 box cuối và danh tính frame của sáu task nguồn sau chỉnh sửa, chưa chứa bộ 1.092 dự đoán detector ban đầu. Export T1/job74 hiện có 4 box, khác lần đo lịch sử 5 box và 28% tiết kiệm; chưa tái tính cho bản mới. Giữ Hold lo1, Release lo2–lo6. Chưa có đáp án Coach hoặc phản biện lớp; không thêm trải nghiệm cá nhân hay đổi quyết định sau khóa.

Nguồn bổ sung: [tự phản biện và kết luận nhóm](group_report.md), [đối soát bản xuất](../../ket-qua/export_reconciliation.md).

## Chốt theo verdict teammate sau khóa

User chỉ định lấy kết luận báo cáo P1 làm cuối: lo1–lo5 Release, lo6 Rework; lo1 đổi từ Hold, lo6 đổi từ Release và ghi root_cause quy trình. Bản đổi nằm ở [verdict_revised.json](../../ket-qua/verdict_revised.json). Nguồn teammate nêu 24/60 E6 và chưa xác nhận thông tin P1 chấm 60/60 OK trên máy P3. Không coi số OK trong hồ sơ khóa là kết quả QC cuối. Lo6 còn Cyclist median gap +0,546 m và Pedestrian +0,873 m sau phép hạ Car; lo1 được chốt theo chỉ dẫn user dù chưa truy vết đủ 108 box xóa. Chưa có đáp án Coach hoặc phản biện lớp, không thêm thao tác hay trải nghiệm cá nhân chưa được xác nhận. Chi tiết và giới hạn tại [báo cáo nhóm](group_report.md).
