# Kế hoạch kiểm định · Nhóm 42

Mỗi lô có 6 frame. Theo thứ tự lo1–lo6, số Car là 142, 82, 138, 135, 123, 128 và số Cyclist là 69, 34, 38, 30, 49, 59. Chỉ lo2 có Truck (11) và Bus (4). Các giả thuyết dưới đây được chọn để kiểm tra, trước khi xem tọa độ hay mở box.

## 1. Giả thuyết và điều kiện bác bỏ

- **H1.** Ít nhất một lô có Car lệch đáy theo cùng một chiều. Bác bỏ nếu không lô nào có trung vị đáy Car lệch ít nhất 0,30 m so với −1,74 m và ít nhất 60% Car lệch cùng chiều từ 0,30 m trở lên.
- **H2.** Ít nhất một lô có kích thước Car sai lặp lại. Bác bỏ nếu mọi lô đều có dưới 30% Car vượt cùng một cận của cùng một chiều trong Bảng 4.3. Đánh giá Truck và Bus riêng ở lo2 để tránh trộn kích thước giữa các lớp.
- **H3.** Ít nhất một lô có cụm Cyclist quay ngược hướng dòng xe. Sàng lọc các Cyclist có Car trong 10 m, dùng Car gần nhất. Bác bỏ ở lô có ít nhất 5 cặp nếu dưới 50% cặp lệch yaw trên 150°. Lô có ít cặp hơn ghi thiếu bằng chứng. Dùng camera phân biệt sai yaw với phương tiện thực sự đi ngược chiều.

## 2. Thống kê cho từng cặp lô và lớp

| Chỉ số | Tham chiếu | Ngưỡng chọn để mở box |
|---|---|---|
| Trung vị đáy và tỷ lệ lệch cùng chiều | Đáy tham chiếu theo lớp trong README và trung vị cùng lớp ở lô khác | Áp dụng hai ngưỡng H1. Đối chiếu mặt đường LiDAR tại box trước khi kết luận. |
| Tỷ lệ vượt cận dài, rộng, cao | Từng cận của Bảng 4.3 | ≥30% vượt cùng một cận, ghi cả tử số và mẫu số |
| Góc giữa Cyclist và Car gần nhất | Góc tuyệt đối quy về 0–180° | Theo H3, xác minh hướng trên camera ít nhất 2 frame |
| Độ lệch tâm ngang | Khoảng cách từ tâm box đến trung vị XY của điểm trong box | Trên 0,5 m với ít nhất 10 điểm. Ghi riêng box ít điểm và kiểm tra che khuất. |
| Tỷ lệ box có cờ theo mã E | Số box khác nhau mang mã chia cho tổng box cùng lớp trong lô | Ưu tiên mã xuất hiện ở ≥30% và ≥2 frame. Khi chỉ một lô có lớp này, dùng chuẩn hình học và ảnh. |

## 3. Ngân sách mở box

| Lô | T1 đã mở | Vòng 2 | Vòng 3 xác minh | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 2 | 8 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

T1 dùng riêng frame Day 24. Vòng 2 chọn tối đa hai box lệch ngưỡng nhiều nhất của giả thuyết nổi bật, ở hai frame khác nhau. Rút hai box đối chứng từ phần còn lại, ưu tiên box không cờ. Sắp theo frame và thứ tự box trong JSON, dùng bộ sinh số ngẫu nhiên với seed 42 theo thứ tự lo1–lo6. Nếu thiếu box có cờ, bù bằng mẫu ngẫu nhiên. Ở lo2 dành một lượt trong bốn lượt cho Truck hoặc Bus. Dùng dự phòng khi hai frame cho kết quả trái nhau hoặc cần thêm góc nhìn ở frame khác.

## 4. Điều kiện dừng và quyết định

Chỉ đề xuất sửa hàng loạt khi thống kê vượt ngưỡng và ít nhất hai box cùng lớp ở hai frame cho thấy cùng lỗi, cùng chiều trên LiDAR hoặc camera. Nếu mẫu phản bác hoặc số liệu chưa đủ, ghi phạm vi chưa rõ và dừng khi hết lượt của lô. Khi thống kê dưới ngưỡng và đối chứng không cho thấy lỗi lặp, ghi “chưa thấy lỗi hàng loạt trong mẫu”. Sau sửa, dành hai lượt vòng 3 cho hai frame để kiểm tra lỗi ban đầu và tác động của phép sửa. Mỗi lần mở hoặc mở lại ghi một dòng vào nhật ký. Chạy script và QC độc lập ở T6 không tính vào 40 lượt.

## 5. Thay đổi sau khóa

Ghi bổ sung giờ, nội dung và lý do nếu điều chỉnh phân bổ hoặc tiêu chí sau khi đẩy kế hoạch.
