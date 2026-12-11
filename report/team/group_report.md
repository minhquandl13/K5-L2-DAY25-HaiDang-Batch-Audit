# Báo cáo nhóm · Day 25

Nhóm Nhom42, L2A ca sáng. Danh sách và phân công tại [TEAM.md](../../TEAM.md). Hồ sơ tổng hợp từ nhánh qc-handoff-42, nguồn bàn giao 8a66580.

## Phạm vi và cơ sở xác minh

P1 đã xác nhận ảnh T4 và cả 60 mẫu QC T6 đều OK, sử dụng máy của P3 do sự cố kỹ thuật, theo thông tin user cung cấp. Hồ sơ ghi P1 là reviewer và máy P3 trong note. Xác nhận QC này không thay cho biên bản đổi người hoặc xác nhận đóng góp cá nhân của từng thành viên.

## Kết quả sáu lô

| Lô | Chẩn đoán ban đầu trong bàn giao | Phép sửa giữ lại | Box cuối / trong 50 m | QC đã xác nhận | Quyết định |
|---|---|---|---:|---:|---|
| lo1 | L-NONE | Xóa 108, thiếu truy vết từng box | 112 / 111 | 10/10 OK | Hold |
| lo2 | L-OTHER | Xóa 9, thiếu truy vết từng box | 136 / 105 | 9/9 OK | Release |
| lo3 | L-NONE | Xóa 9, thiếu truy vết từng box | 174 / 174 | 12/12 OK | Release |
| lo4 | L-SIZE | Car scale 1,15/1,16/1,18, giữ đáy; xóa 8 | 162 / 162 | 9/9 OK | Release |
| lo5 | L-NONE | Xóa 10, thiếu truy vết từng box | 172 / 172 | 10/10 OK | Release |
| lo6 | L-Z | Hạ 0,45 m cho 90 Car có gap >0,30 m; xóa 12 | 180 / 180 | 10/10 OK | Release |

Tổng 936 box cuối, 904 trong 50 m. Lo1 giữ Hold do thiếu nguồn của 108 box xóa, kể cả 63/69 Cyclist trong 50 m. Năm lô còn lại Release dựa trên QC đã được đồng đội xác nhận OK và các số đo đã có. Nguyên nhân gốc được xem là giả thuyết, chưa là kết luận của Coach.

## Số đo trước và sau

- Lo4: rộng Car trung vị 1,486 m trước sửa và 1,728 m cuối. Tỷ lệ đạt cả ba khoảng: 0/135 trước sửa, 72/135 sau scale trước xóa, 70/127 ở bản cuối.
- Lo6: median gap Car +0,518 m với 117 mẫu nền trước sửa, +0,138 m với 110 mẫu nền cuối. Chưa đối chiếu từng cặp nên không quy toàn bộ chênh lệch cho riêng phép dz.
- Cờ script: 1.535 trên 1.060 box gốc và 1.168 trên 904 box cuối. Box có ít nhất một cờ: 918/1.060 và 775/904. Chưa có Gold để đo precision/recall của cờ hoặc nhãn.
- T1 riêng frame Day24 s03f33: công sửa 3,6 đơn vị, tiết kiệm 28% so với vẽ mới năm box cuối của lượt đo. Không suy rộng sang toàn bộ sáu lô.

## Ngân sách và xác minh

Kế hoạch 40 lượt: lo1–lo6 lần lượt 7, 8, 6, 6, 6, 7. Nhật ký giữ 28 dòng kiểm số opened=N và có 12 mục xác minh tổng hợp sau khi đồng đội xác nhận OK, hai mục/lô. Công cụ đếm 12/40, còn 28 theo nhật ký. Chưa đối chiếu các lượt mở lại và ba vòng đổi người trên máy nguồn. T6 riêng 60 box không tính vào 40, mẫu 10/9/12/9/10/10, seed chuỗi 42 và hash không đổi.

## Đối chiếu Day24 và giới hạn

Theo báo cáo lỗi model, Day24 luật E3 khớp 8/95 trường hợp trong nhật ký vòng 1; E7 có 920 cờ và 67 khớp nhật ký. Đây là so với nhật ký nhóm, chưa phải Gold độc lập. Day25 tiếp tục gặp nguy cơ cờ tâm sai khi LiDAR chỉ thu một mặt xe. Mẫu QC chỉ chứa box còn lại nên không đo số vật bị bỏ sót sau xóa.

## T8 · Tự phản biện nội bộ bằng số liệu

User chọn tự phản biện nội bộ và ghi rõ chưa có đáp án Coach. Phần này thực hiện sau mốc lock-d25, dựa trên QC P1, báo cáo script, bản xuất CSV được cung cấp và số liệu đã khóa. Đây là lượt tự kiểm hồ sơ, không ghi nhận đã chất vấn với nhóm khác hoặc được Coach chấp nhận.

### Câu 1. Vì sao tin QC khi script còn nhiều cờ?

Đối chiếu 60 khóa QC với cờ trên JSON cuối: 48/60 box có ít nhất một cờ (80%) trong khi P1 xác nhận cả 60 OK. Có 77 lượt mã: E7=41, E3=20, E2=14, E6=1, E1=1. Một box có thể có nhiều mã. Kết luận là script và QC P1 chưa đồng thuận trên 48 mẫu, không phải kết luận 80% toàn bộ dữ liệu sai. QC P1 chưa phải Gold để tính precision/recall cho 904 box. Giữ cờ làm sàng lọc và không chuyển thẳng cờ thành Rework.

Nguồn: qc.csv, batch_report_sau_sua.json, script_note.md và export_reconciliation.md.

### Câu 2. Hai phép sửa đã được xác minh đến mức nào?

Bản xuất task nguồn lo4/job71 hiện có 162 box, bản sau sửa/job75 có 162; class nguồn Car=129, Cyclist=28, cuối Car=127, Cyclist=30. Bộ ghép IoU BEV ≥0,5 trong 50 m trả 33 giữ, 127 sửa, 2 không ghép phía nguồn và 2 phía cuối, công biến đổi 66,1. Lo6/job73 có 185 box, job76 cuối có 180; bộ ghép trả 94 giữ, 85 sửa, 6 không ghép nguồn, 1 không ghép cuối, công 45,3. Không ghép có thể do hình học/lớp đổi, chưa chứng minh vật bị xóa hoặc thêm thật.

Đã đối chiếu 936 box cuối khớp mọi frame, class, hình học và occluded của các CSV cuối. Các source task đã qua chỉnh sửa, nên công trên là giữa hai snapshot xuất, không thay công sửa với Gold hoặc detector nguyên gốc. Các median lo6 +0,518 m (117 mẫu nền) và +0,138 m (110 mẫu) cũng không phải cùng tập cặp. Giữ lo4/lo6 Release theo QC P1 và số đo hiện có, không nhận đã đo mức cải thiện chất lượng so Gold.

Nguồn: fix_log.csv, batch_report.json, batch_report_sau_sua.json, export_reconciliation.md.

### Câu 3. Vì sao lo1 vẫn Hold dù 10/10 QC OK?

QC rút từ box còn lại. So với báo cáo lịch sử, lo1 giảm 108/220 box, trong đó Cyclist trong 50 m giảm 69 xuống 6. Bản xuất job68 đã ở trạng thái 112 box nên không chứa hình học của 108 box giảm trước đó. Không có bằng chứng để loại trừ đủ E5 sau xóa. Giữ Hold và root_cause quy trình. Không đổi diagnosis.json đã khóa, không tạo verdict_revised.json khi chưa có phán quyết mới.

Nguồn: qc.csv, diagnosis.json, batch_report.json và export_reconciliation.md.

### Câu 4. Vì sao báo cáo T1 nói 5 box còn export mới chỉ có 4?

CSV job74 hiện có 4 box tại s03f33: 2 Car, 1 Cyclist, 1 Pedestrian. Báo cáo T1 bàn giao ghi lần đo trước với 5 box, công sửa 3,6 và tiết kiệm 28%. Gói RAR không chứa snapshot detector T1 hoặc CSV v1 cho phép tái tính đủ ba phép so sánh. Vì vậy giữ các số như lịch sử của lần đo trước, ghi riêng bản xuất mới 4 box và không áp dụng 28% cho bản mới. Trả lời hiện tại là chưa kiểm lại được công sửa của giai đoạn mới.

Nguồn: prelabel_report.md và bản xuất job74 được user cung cấp.

### Kết luận lượt tự phản biện

Giữ nguyên sáu phán quyết: Hold lo1, Release lo2–lo6. Không có đổi quyết định sau khóa, nên không tạo verdict_revised.json. Bổ sung phần bỏ sót: cờ script trên 48/60 mẫu không khớp kết luận QC, source CSV đã qua chỉnh sửa và T1 có hai giai đoạn đếm box khác nhau. Chưa có đáp án Coach để xác nhận các mã lỗi thật của từng lô.

## T7, điều bỏ sót và quyết định sau phản biện

Chưa có đáp án Coach T7. Đã thực hiện lượt tự phản biện nội bộ bằng số liệu theo lựa chọn user; chưa có phản biện lớp với nhóm khác. Giữ nguyên diagnosis.json ở lock-d25 và sáu phán quyết. Các phần thiếu nguồn được nêu trong lượt tự kiểm, không ghi là kết quả sau Coach công bố đáp án.

## Bằng chứng

- [Quyết định QC](../../ket-qua/decision.md), [chẩn đoán](../../ket-qua/diagnosis.json), [phiếu QC](../../ket-qua/qc.csv).
- [Nhật ký kiểm](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json).
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md), [trình bày 5 slide](../../ket-qua/present.pdf), [trạng thái hoàn thiện](../../ket-qua/completion_status.md).

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.

## Mốc Git và phạm vi nộp

T1–T6 đã khóa tại lock-d25, gate dùng --data local/cvat_source_reference phục hồi từ frame list/CSV task nguồn thật. Các tệp sau khóa chỉ bổ sung PDF và báo cáo được phép. Mốc submit-d25 phản ánh gói hồ sơ theo phạm vi tự phản biện nội bộ đã thống nhất; không xác nhận đã có đáp án Coach, phản biện lớp hoặc hoàn tất nộp LMS. Các tag dùng thời gian tạo thực tế.
