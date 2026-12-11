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
