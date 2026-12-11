# Báo cáo cá nhân · Day 25 · Nguyễn Tuấn Hưng

> **Kết luận cuối sau khóa:** Theo chỉ dẫn user, áp dụng verdict teammate: **lo1–lo5 Release, lo6 Rework (root_cause: quy trình)**. Xem [revision](../../ket-qua/verdict_revised.json) và [báo cáo nhóm cuối](group_report.md). P1 không xác nhận thông tin 60/60 OK trên máy P3; các đoạn dưới giữ nội dung lịch sử, không dùng làm xác nhận QC cuối. Chưa có đáp án Coach; agent không thực hiện kiểm trực quan độc lập trên gói Day25 chính thức.

- MSSV chính thức: 2A202603199. Mã số dùng trong tên file để khớp TEAM/checker: 2202603199.
- Mã vai: P5. Nhóm Nhom42, L2A ca sáng.
- Phần việc theo TEAM: Nhắc giờ, đổi vòng, tên tệp và slide.

Báo cáo tổng hợp từ hồ sơ chung và phân công. Đồng đội đã xác nhận ảnh T4 và 60 mẫu QC T6 đều OK theo thông tin user cung cấp. Phần đóng góp, trải nghiệm riêng và câu trả lời phản biện của từng thành viên vẫn cần chủ báo cáo xác nhận.

## Phần việc và số liệu liên quan

Phân công T4: vòng 1 lo6; vòng 2 Không giao lô ở vòng 2 theo TEAM; vòng 3 lo4. Đây là phân công dự kiến, chưa có biên bản đổi người độc lập.

Hồ sơ nhóm có 936 box cuối, 904 trong 50 m, 60 mẫu QC với seed chuỗi 42. Quyết định hiện tại: Hold lo1, Release lo2–lo6 dựa trên QC đã được đồng đội xác nhận OK. Tổng cờ từ 1.535 xuống 1.168 nhưng quần thể giảm 1.060 xuống 904, nên chưa suy ra tỷ lệ sửa đúng.

## Phiếu cá nhân từ dữ liệu có sẵn

| Phần | Kết luận theo hồ sơ | Bằng chứng / phần còn thiếu |
|---|---|---|
| T1 | Frame nhóm s03f33, công sửa 3,6; tiết kiệm 28% | prelabel_report.md; chưa có log riêng của thành viên |
| Vòng 1 | Đọc báo cáo các lô lo6 theo phân công | batch_report.json; chưa chứng minh thao tác cá nhân |
| Vòng 2 | Phần lô Không giao lô ở vòng 2 theo TEAM theo phân công | fix_log.csv và audit_log.csv; ảnh đã được đồng đội xác nhận OK |
| Vòng 3 | Phần lô lo4 theo phân công | P1 xác nhận bản cuối trên máy P3; việc đổi người theo phân công còn thiếu biên bản |
| Cảnh báo cần phản biện | L-XY xuất hiện cả sáu lô | Tâm điểm có thể lệch do chỉ thu được mặt gần; chưa có Gold để gọi chắc là cảnh báo nhầm |
| Box định giữ nhưng cần sửa | Chưa có quyết định cá nhân được ghi nhận | Ví dụ nhóm về lo6 có trong TK-2; không gán ví dụ đó thành trải nghiệm của thành viên |

Điểm cần tự đối chiếu: lo1 mất 108 box và thiếu truy vết gốc. Chưa có đáp án T7, nên chưa có kết luận “sau Coach công bố” của cá nhân.

## Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Lỗi một box chỉ xuất hiện ở trường hợp riêng; lỗi cả lô lặp có hệ thống trên nhiều box cùng class, cần đối chiếu với lô khác. Ví dụ L-SIZE ở lo4: 135/135 Car gốc có rộng dưới 1,70 m, median rộng 1,486 m, trong khi năm lô khác khoảng 1,72–1,83 m. Đây là bằng chứng sàng lọc có số, vẫn cần kiểm vật thật để kết luận nguyên nhân.

### 2. Sau sửa, bằng chứng nào cho giữ hoặc hoàn tác?

Lo6 có median gap Car +0,518 m trước sửa với 117 mẫu nền và +0,138 m ở bản cuối với 110 mẫu. Đây là hai quần thể khác nhau. Để giữ phép sửa cần kiểm ít nhất hai box khác ở hai frame và đối chiếu cùng box trước/sau. Hoàn tác nếu box vốn đúng bị chìm hoặc chỉ số trên cùng tập xấu đi. Checklist bàn giao nêu thử hạ toàn bộ có thể đưa một box từ +0,159 xuống −0,291 m, nên nhóm chỉ hạ 90 Car có gap trên 0,30 m. Ở hồ sơ này phần ảnh được chấp nhận theo xác nhận của đồng đội do user cung cấp, chưa có biên bản cá nhân.

### 3. Nếu chỉ còn 7 box đủ điều kiện QC?

Xem đủ cả 7, chọn Hold và ghi lý do ở qc_shortfall trong diagnosis.json. Ghi số thực tế và seed trong decision.md. Rút bù từ lô khác cho đủ 60 nếu tổng quần thể cho phép, nhưng vẫn giữ Hold cho lô thiếu mẫu đến khi nộp. Hiện sáu lô đều trên 8 box đủ điều kiện nên không áp dụng ngoại lệ này.

Nguồn: [quyết định nhóm](../../ket-qua/decision.md), [báo cáo lỗi model](../../ket-qua/model_defect_report.md), [phiếu cá nhân gốc](../../ngay-25/phieu-ca-nhan.md). Chủ báo cáo cần rà lại và xác nhận trước khi dùng như báo cáo trải nghiệm cá nhân.

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.

## Bổ sung sau tự phản biện nội bộ

Theo phạm vi user thống nhất, báo cáo nhóm đã bổ sung bốn câu tự phản biện bằng số liệu sau lock-d25. Đối chiếu QC P1: 48/60 mẫu có cờ script, với 77 lượt mã; điều này chưa phải độ đúng/sai so Gold. RAR mới xác nhận đủ 936 box cuối và danh tính frame của sáu task nguồn sau chỉnh sửa, chưa chứa bộ 1.092 dự đoán detector ban đầu. Export T1/job74 hiện có 4 box, khác lần đo lịch sử 5 box và 28% tiết kiệm; chưa tái tính cho bản mới. Giữ Hold lo1, Release lo2–lo6. Chưa có đáp án Coach hoặc phản biện lớp; không thêm trải nghiệm cá nhân hay đổi quyết định sau khóa.

Nguồn bổ sung: [tự phản biện và kết luận nhóm](group_report.md), [đối soát bản xuất](../../ket-qua/export_reconciliation.md).

## Chốt theo verdict teammate sau khóa

User chỉ định lấy kết luận báo cáo P1 làm cuối: lo1–lo5 Release, lo6 Rework; lo1 đổi từ Hold, lo6 đổi từ Release và ghi root_cause quy trình. Bản đổi nằm ở [verdict_revised.json](../../ket-qua/verdict_revised.json). Nguồn teammate nêu 24/60 E6 và chưa xác nhận thông tin P1 chấm 60/60 OK trên máy P3. Không coi số OK trong hồ sơ khóa là kết quả QC cuối. Lo6 còn Cyclist median gap +0,546 m và Pedestrian +0,873 m sau phép hạ Car; lo1 được chốt theo chỉ dẫn user dù chưa truy vết đủ 108 box xóa. Chưa có đáp án Coach hoặc phản biện lớp, không thêm thao tác hay trải nghiệm cá nhân chưa được xác nhận. Chi tiết và giới hạn tại [báo cáo nhóm](group_report.md).
