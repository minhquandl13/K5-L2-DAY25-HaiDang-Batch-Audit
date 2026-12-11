# TK-1 · Car bị thu hẹp trên sáu frame

- **Mã** — TK-1
- **Batch** — lo4
- **Mức** — chinh
- **Trạng thái** — mở
- **Kiểu** — L-SIZE
- **Hiện tượng** — 135/135 Car có chiều rộng dưới 1,70 m. Trung vị 1,486 m.
- **Bằng chứng** — batch_report.json, nhóm kích thước Car; audit_log.csv, frame s03f52 box p21.
- **Ví dụ** — s03f52:p21 rộng 1,337 m; s04f27:p9 rộng 1,359 m.
- **Tác động** — Box có thể bỏ phần thân xe ở cả ba dải khoảng cách.
- **Đề nghị** — Đối chiếu ba chiều trước/sau xuất nhãn và kiểm tra hệ số riêng của lớp Car.
- **Đã làm** — Đã nhân dài/rộng/cao với 1,15/1,16/1,18, giữ đáy. 72/135 đạt cả ba khoảng; s02f06:p1 vẫn hẹp.
