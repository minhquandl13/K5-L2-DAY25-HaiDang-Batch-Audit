# TK-3 · Thiếu mã dự đoán và điểm tin cậy

- **Mã** — TK-3
- **Batch** — lo2
- **Mức** — chinh
- **Trạng thái** — mở
- **Kiểu** — L-OTHER
- **Hiện tượng** — 145/145 box gốc thiếu đồng thời pp_id và score.
- **Bằng chứng** — data/lo2/prelabel.json, toàn bộ sáu frame; local/t4_queue.csv có các ví dụ với pp_id trống.
- **Ví dụ** — s03f33:p3 (Truck) và s04f12:p4 (Car).
- **Tác động** — Không thể truy ngược dự đoán bằng pp_id hoặc xếp hạng theo độ tin cậy. Khi rà mẫu phải dùng frame và vị trí box.
- **Đề nghị** — Đối chiếu đầu ra suy luận với gói xuất và kiểm tra tính đầy đủ của hai trường trước khi giao lô.
- **Đã làm** — Đã đối chiếu số lượng với năm lô khác. Chờ đối soát từ đầu ra gốc để khôi phục đúng mã và điểm.


## Cập nhật bản cuối

Đã kiểm trực tiếp JSON cuối: 136/136 box lo2 vẫn thiếu pp_id và score. Số 145/145 thuộc báo cáo gói gốc trong bàn giao, chưa kiểm lại được tại checkout này. Thiếu score có thể là tình trạng dự kiến theo README; chưa dùng metadata thiếu để kết luận lô còn lỗi hình học. Lo2 Release với QC 9/9 OK do P1 xác nhận trên máy P3; ticket truy vết giữ mở.
