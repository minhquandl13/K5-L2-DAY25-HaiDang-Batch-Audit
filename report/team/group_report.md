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

## Chuẩn bị phản biện T8

Bốn câu dưới đây là nội dung chuẩn bị, chưa phải biên bản đã trao đổi với nhóm khác.

1. Vì sao Release lo4 khi còn 44/127 Car hẹp hơn bảng? Bảng chỉ là sàng lọc; rộng trung vị đã về 1,728 m và QC 9/9 OK theo xác nhận của đồng đội. Cần vật thật/Coach để phân biệt sai số model chung với lỗi cả lô còn lại.
2. Gap lo6 giảm 0,380 m có chứng minh cả 90 box được sửa đúng? Chưa. Hai median dùng mẫu nền 117 và 110; cần cùng tập cặp và xác minh ở hai box khác. Hiện chỉ chấp nhận bản cuối theo xác nhận của đồng đội do user cung cấp.
3. Vì sao lo1 Hold dù 10/10 QC OK? Mẫu lấy từ box còn lại. Xóa 108/220, Cyclist 69 xuống 6 trong 50 m, nhưng chưa có danh sách gốc để loại trừ E5.
4. Nhóm đã dùng bao nhiêu lượt và ai xác nhận? Nhật ký tổng hợp có 12 mục xác minh, hai mục/lô. Đồng đội đã xác nhận OK theo thông tin user; mã vai người xác nhận ghi trong QC/audit. 28 dòng kiểm số không tính lượt soi. Cần đối chiếu thêm số lần mở lại và việc đổi người trên máy nguồn.

## T7, điều bỏ sót và quyết định sau phản biện

Chưa có đáp án Coach hoặc phản hồi phản biện. Điểm thiếu trong hồ sơ đã phát hiện: nhật ký không ghi 156 lần xóa và nhiều mẫu số vẫn ở giai đoạn trước xóa. Giữ các số lịch sử, bổ sung số cuối và giữ Hold lo1. Đây là tự kiểm hồ sơ trước khóa, không phải kết luận sau công bố đáp án. Chưa tạo verdict_revised.json.

## Bằng chứng

- [Quyết định QC](../../ket-qua/decision.md), [chẩn đoán](../../ket-qua/diagnosis.json), [phiếu QC](../../ket-qua/qc.csv).
- [Nhật ký kiểm](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json).
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md), [trình bày 5 slide](../../ket-qua/present.pdf), [trạng thái hoàn thiện](../../ket-qua/completion_status.md).

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.
