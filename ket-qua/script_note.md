# Ghi chú script T3 · Nhóm 42

Phép đo dùng box có tâm trong bán kính ngang 50 m. Có 1.060 box thuộc sáu lô trong phạm vi này. Một box có thể mang nhiều cờ. Khi tính tỷ lệ theo mã E, mỗi box chỉ được đếm một lần cho mỗi mã trong cùng lớp và lô.

## Kết quả để chọn mẫu T4

| Lô | Car trong 50 m | Car hẹp hơn 1,70 m | Trung vị đáy Car trừ mặt đất (m) | Trung vị lệch tâm Car (m) | Cyclist ngược hướng Car gần nhất, 8 m / 135° |
|---|---:|---:|---:|---:|---:|
| lo1 | 141 | 52/141 | +0,068 | 1,134 | 9/35 |
| lo2 | 61 | 13/61 | +0,079 | 1,503 | 0/3 |
| lo3 | 138 | 45/138 | +0,049 | 1,208 | 7/17 |
| lo4 | 135 | 135/135 | +0,091 | 1,142 | 3/15 |
| lo5 | 123 | 33/123 | +0,143 | 1,284 | 3/23 |
| lo6 | 128 | 45/128 | +0,518 | 1,275 | 10/27 |

**Ưu tiên lo4 / Car cho L-SIZE.** Toàn bộ 135 Car thấp hơn cận chiều rộng, trung vị dài × rộng × cao là 3,54 × 1,49 × 1,27 m. Trong cùng lô, 97% Cyclist nằm trong cả ba khoảng kích thước. Ở năm lô còn lại, chiều rộng Car trung vị từ 1,72 đến 1,83 m. Chọn Car ở hai frame khác nhau để kiểm tra mép box so với thân xe.

**Ưu tiên lo6 / Car cho L-Z.** Có 99/128 Car có đáy cao hơn chuẩn lớp ít nhất 0,30 m. Trong 117 Car ước lượng được mặt đất, trung vị khoảng cách có dấu từ đáy tới đất là +0,518 m. Cả hai phép đo đều gợi ý box bị nâng. Kiểm tra trên đoạn đường có đủ điểm nền trước khi chọn độ dịch.

## Quy tắc và cách đọc cờ

- **Kích thước.** Đo trung vị dài, rộng, cao và tỷ lệ nằm trong cả ba khoảng Bảng 4.3. Ghi E3 khi một chiều vượt cận. Sàng lọc L-SIZE khi ít nhất 30% cùng lớp vượt cùng một cận. Ví dụ lo2 chỉ có hai Bus trong phạm vi, một box ngoài bảng đã chiếm 50%. Tỷ lệ ở lớp ít mẫu dễ gây cảnh báo nhầm.
- **Độ cao.** So đáy với chuẩn lớp và với phân vị 5 của điểm ở vành đai 4 m quanh box. E2 khi chênh mặt đất trên 0,30 m. L-Z khi trung vị lệch chuẩn ít nhất 0,30 m và ít nhất 60% box lệch cùng chiều ở ngưỡng đó. Dốc, bó vỉa và nền thiếu điểm ảnh hưởng phép đo.
- **Tâm.** Với ít nhất 10 điểm trong box, đo khoảng cách ngang giữa tâm box và trung vị XY của điểm. Ghi E7 khi trên 0,5 m. L-XY cần ít nhất 30% tổng box cùng lớp vượt ngưỡng trên ít nhất hai frame. Cả sáu lô đều có cờ này. LiDAR thường thu chủ yếu mặt xe hướng về cảm biến, nên tâm các điểm có thể cách tâm xe dù box đặt đúng. Riêng lo2 có 57/57 Car đủ điểm vượt ngưỡng; cần đối chiếu hướng lệch ở các góc nhìn trước khi quyết định sửa.
- **Hướng.** Trong từng frame, so Cyclist với Car gần nhất, ghi E1 nếu lệch hơn 135° trong 8 m. Đo thêm ngưỡng đã khóa ở T2 là 150° trong 10 m. Cả hai phép thử đều cần ít nhất 5 cặp và ≥50% ngược hướng để bật L-YAW. Không lô nào đạt. Lo3 có 7/17 và 8/21 theo hai phép đo; nếu theo tiếp giả thuyết này ở T4, kiểm hướng thực trên camera ở ít nhất hai frame. Xe ở làn đối diện có thể làm tăng tỷ lệ, còn Cyclist đứng riêng sẽ bị bỏ qua.
- **Box ít điểm.** Dưới 5 điểm sinh cờ E6. Box xa hoặc bị che cũng có thể ít điểm. Script xuất số box, mẫu số, tỷ lệ và số frame cho từng mã E1, E2, E3, E6, E7. E4 (sai lớp), E5 (vật thiếu box) và E8 (che khuất) cần người kiểm trên ảnh và đám mây điểm.

T3 chỉ chạy script. Các cờ trên là căn cứ rút mẫu; việc xác nhận lỗi và ghi nhật ký mở box thuộc T4.


## Đối soát bản cuối

Đo lại sáu JSON cuối với LiDAR local đã đổi trục x=-raw_y, y=raw_x cho báo cáo sau sửa khớp hoàn toàn tệp bàn giao. Có 904 box trong 50 m, 1.168 cờ trên 775 box khác nhau. Số liệu đầu file mô tả bản gốc 1.060 box và 1.535 cờ. Chưa có Gold/đáp án Coach để đo số cảnh báo đúng hoặc nhầm. QC 60/60 OK là kết quả đồng đội xác nhận theo thông tin user, không dùng làm nhãn chuẩn để chấm script.

## Đối chiếu cờ với QC đã xác nhận

Trên 60 mẫu QC P1 xác nhận OK, 48/60 box mang cờ script (80%), với 77 lượt mã: E7=41, E3=20, E2=14, E6=1, E1=1. Đây là kết quả đối chiếu với QC P1, chưa phải Gold. Cờ tâm điểm E7 cần đặc biệt thận trọng khi LiDAR chỉ thu mặt gần. Chi tiết theo lô và nguồn đối soát trong export_reconciliation.md.
