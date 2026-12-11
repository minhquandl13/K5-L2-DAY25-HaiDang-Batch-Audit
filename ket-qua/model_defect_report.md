# Báo cáo lỗi model · Nhóm 42

## 1. Tóm tắt

Trong 1.060 box có tâm cách cảm biến tối đa 50 m, 918 box có ít nhất một cảnh báo trước sửa. Lo4 có 135/135 Car hẹp hơn chuẩn; sau khi tăng kích thước, 72/135 Car nằm trong cả ba khoảng của Bảng 4.3. Ở lo6, nhóm hạ 90 Car có đáy cao hơn nền địa phương trên 0,30 m; trung vị khoảng cách đáy–đất của 117 Car đo được giảm từ +0,518 xuống +0,138 m. Riêng lo2 thiếu cả mã dự đoán và điểm tin cậy trên 145/145 box của gói gốc.

## 2. Cảnh báo theo lớp, khoảng cách và lô

Mỗi ô ghi số box có ít nhất một cờ / số box gốc trong dải. Khoảng cách tính từ tọa độ tâm trên mặt phẳng XY. Dấu “—” chỉ ô không có mẫu. Bảng ghép `flags.csv` với `data/lo*/prelabel.json` theo lô, frame và thứ tự box trong frame; mỗi box chỉ tính một lần. Số liệu phản ánh cảnh báo sàng lọc trước sửa, chưa đo tỷ lệ lỗi thực tế.

| Lô | Lớp | Dưới 15 m | Từ 15 đến dưới 30 m | Từ 30 đến 50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 27/29 | 51/55 | 54/57 |
| lo1 | Cyclist | 8/9 | 30/35 | 13/25 |
| lo1 | Pedestrian | 0/1 | 3/3 | 4/5 |
| lo2 | Bus | — | — | 2/2 |
| lo2 | Car | 17/17 | 17/17 | 24/27 |
| lo2 | Cyclist | 1/3 | 9/16 | 6/11 |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 |
| lo2 | Truck | 3/3 | 3/3 | 2/2 |
| lo3 | Car | 29/31 | 43/43 | 62/64 |
| lo3 | Cyclist | 4/9 | 9/15 | 9/14 |
| lo3 | Pedestrian | — | 1/3 | 2/4 |
| lo4 | Car | 28/28 | 51/51 | 56/56 |
| lo4 | Cyclist | 3/4 | 12/16 | 2/10 |
| lo4 | Pedestrian | — | 1/2 | 2/3 |
| lo5 | Car | 28/29 | 36/36 | 56/58 |
| lo5 | Cyclist | 4/4 | 11/24 | 7/21 |
| lo5 | Pedestrian | 2/2 | 5/6 | 2/2 |
| lo6 | Car | 32/32 | 51/51 | 45/45 |
| lo6 | Cyclist | 9/9 | 29/31 | 6/19 |
| lo6 | Pedestrian | — | 3/3 | 2/2 |

## 3. Nguyên nhân gốc cần xác minh

| Lô | Giả thuyết | Bằng chứng và cách phân biệt |
|---|---|---|
| lo4 | Quy trình xuất nhãn hoặc model dự đoán thiếu kích thước Car | Cả 135 Car hẹp hơn 1,70 m; 29/30 Cyclist cùng lô đạt cả ba khoảng. Đối chiếu kích thước Car trước và sau bước xuất nhãn trên cùng frame. |
| lo6 | Quy trình chuyển đổi tọa độ z | Trung vị đáy Car cao hơn mặt đất +0,518 m, trong khi năm lô khác từ +0,049 đến +0,143 m. So quy ước tâm/đáy và hệ tọa độ với đầu ra trước chuyển đổi; độ dốc cũng có thể ảnh hưởng ước lượng nền. |
| lo2 | Quy trình xuất thuộc tính | Cả 145 box gốc thiếu đồng thời hai trường; năm lô kia không có box nào thiếu đồng thời cả hai. Kiểm tra đầu ra gốc và bước nối thuộc tính. |
| lo1, lo3, lo5 | Chưa đủ bằng chứng quy nguyên nhân | Riêng Car có 52/141, 45/138 và 33/123 box dưới cận chiều rộng. Cần đối chiếu vật thể ở nhiều frame trước khi quy lỗi cho một công đoạn. |

## 4. Đối chiếu Day 24

- **Kích thước (E3).** Luật Day 24 chỉ khớp 8/95 trường hợp E3 trong nhật ký vòng 1. Sai kích thước tương đối với vật vẫn có thể nằm trong khoảng cho phép. Ở lo4 ngày này, toàn bộ Car vượt cùng cận chiều rộng nên có thể nhận diện bằng thống kê; 72 box đạt bảng sau sửa vẫn cần đối chiếu với vật thật.
- **Tâm ngang (E7).** Day 24 có 920 cờ E7, chỉ 67 cờ khớp nhật ký. Ở Day 25 cả sáu lô đều có cờ L-XY; riêng lo2, 57/57 Car đủ điểm vượt 0,5 m. LiDAR có thể chỉ thu mặt xe gần cảm biến. Nhóm giữ nguyên tâm XY và dành bước xác nhận cho người xem.
- Nguồn đối chiếu là `ket-qua/script_report.md` của nhóm Day 24, mục “Kết quả vòng 1”. Các tỷ lệ trên đo mức khớp với nhật ký của nhóm. Chưa có nhãn độc lập để quy từng sai lệch cho người gán hoặc model.

## 5. Phạm vi chưa kiểm

Nhật ký T4 có 28 dòng kiểm bằng số, chưa có lượt soi trực quan được ghi nhận. Bảng không bao phủ box ngoài 50 m hay vật bị bỏ sót hoàn toàn; sai lớp, che khuất và hướng chuyển động thực còn cần ảnh đối chiếu. Hai Bus của lo2 trong phạm vi đều ở dải 30–50 m nên chưa thể suy rộng theo khoảng cách.

## Cập nhật theo bản cuối 936 box và xác nhận QC của đồng đội

Các phần trên giữ số liệu lịch sử của bước sửa hình học. Bản cuối sau xóa có 936 box, 904 box trong 50 m. Đo lại từ LiDAR local sau đổi trục cho báo cáo sau sửa khớp hoàn toàn tệp đã bàn giao: 1.168 cờ trên 775/904 box. Độ giảm số cờ còn chịu ảnh hưởng của 156 box đã xóa, chưa phải tỷ lệ sửa đúng so với nhãn chuẩn.

| Lô | Box cuối trong 50 m | Box có cờ | Số cờ | QC OK theo xác nhận của đồng đội | Quyết định |
|---|---:|---:|---:|---:|---|
| lo1 | 111 | 99 | 153 | 10/10 | Hold |
| lo2 | 105 | 79 | 120 | 9/9 | Release |
| lo3 | 174 | 150 | 222 | 12/12 | Release |
| lo4 | 162 | 144 | 230 | 9/9 | Release |
| lo5 | 172 | 142 | 206 | 10/10 | Release |
| lo6 | 180 | 161 | 237 | 10/10 | Release |

Lo4: 72/135 là số giai đoạn ngay sau scale trước xóa; bản cuối có 70/127 Car đạt cả ba khoảng (55,12%). Lo6: 117 là số Car đo được nền trước sửa/xóa; bản cuối có 110, median gap +0,138 m. Không gọi đây là so sánh trên cùng tập cặp.

Đồng đội đã xác nhận ảnh và cả 60 mẫu QC đều OK, theo thông tin user cung cấp. Lịch sử 156 box xóa và đáp án Coach vẫn cần nguồn riêng. Giữ Hold lo1 và giữ các ticket mở. Theo dõi E5 trên toàn cảnh vì mẫu box còn lại không đo recall.

## Bổ sung từ RAR và QC P1

Đã đối soát 936 box cuối khớp bản xuất CVAT của user. Jobs nguồn 68–73 hiện có 941 box, đã qua chỉnh sửa; không phải 1.092 dự đoán ban đầu. Giai đoạn lo4 nguồn/cuối có Car 129/127 và Cyclist 28/30; lo6 có 185/180 box. Trong mẫu QC có 48/60 box mang cờ dù P1 xác nhận OK. Xem export_reconciliation.md để phân biệt số lịch sử, số ở snapshot xuất và giới hạn đối chiếu.
