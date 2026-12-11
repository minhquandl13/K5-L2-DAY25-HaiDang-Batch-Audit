# TK-2 · Đáy Car cao hơn mặt đất

- **Mã** — TK-2
- **Batch** — lo6
- **Mức** — chinh
- **Trạng thái** — mở
- **Kiểu** — L-Z
- **Hiện tượng** — Trung vị đáy trừ nền +0,518 m trên 117 Car đủ điểm nền.
- **Bằng chứng** — batch_report.json và batch_report_sau_sua.json, chỉ số median_ground_gap của Car; fix_log.csv.
- **Ví dụ** — s01f56:p5 có đáy cao +0,408 m trước sửa; sau hạ còn −0,042 m.
- **Tác động** — 90 Car có đáy cao hơn nền trên 0,30 m. Dịch đồng loạt cả lớp có thể làm box vốn sát đất bị chìm.
- **Đề nghị** — Kiểm tra quy ước tâm z và độ cao cảm biến khi chuyển tọa độ; so trên đoạn đường bằng ở hai frame.
- **Đã làm** — Hạ 0,45 m cho 90 Car đủ điều kiện. Trung vị còn +0,138 m; bản sửa lưu ở lo6_fixed.json.


## Cập nhật bản cuối

Bản cuối sau xóa có 110 Car đủ nền, median gap +0,138 m. Số 117 ở trên là trước sửa/xóa. Lo6 Release với QC 10/10 OK do P1 xác nhận trên máy P3; chưa có danh sách gốc để đối chiếu từng box hoặc đáp án Coach. Ticket giữ mở.
