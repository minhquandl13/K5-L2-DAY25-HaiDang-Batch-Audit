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


## Cập nhật bản cuối

Bản cuối sau xóa còn 127 Car; 70/127 đạt cả ba khoảng, rộng trung vị 1,728 m. Các ID p<n> và số 72/135 ở trên thuộc giai đoạn trước xóa, không tự ghép sang bản cuối. Lo4 Release với QC 9/9 OK do P1 xác nhận trên máy P3, theo thông tin user; ticket vẫn mở vì chưa có xác nhận nguyên nhân từ đội model.
