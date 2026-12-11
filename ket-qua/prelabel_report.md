# Công sửa pre-label trên frame s03f33 · Nhóm 42

Đo trên lô L1 của Day 24, dùng bản v1 đã chốt trong `r2_L1_K2.csv`. PointPillars với `best_config.json` của Day 14 sinh 11 cuboid. Nhóm đối chiếu hình chiếu lên camera và đám mây điểm, lưu kết quả trên [job 74](http://localhost:8080/tasks/69/jobs/74) rồi xuất `local/t1_final.csv`.

| So sánh | Giữ | Sửa | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| Pre-label → bản vừa sửa | 3 | 1 | 7 | 1 | 3,6 |
| Pre-label → Day 24 v1 | 9 | 2 | 0 | 11 | 12,0 |
| Bản vừa sửa → Day 24 v1 | 3 | 2 | 0 | 17 | 18,0 |

Chạy `python scripts/prelabel.py cost <CSV trước> <CSV sau> --frame s03f33` với ba tệp trong `local/` là `t1_pre.csv`, `t1_final.csv` và `day24_v1.csv`. Vẽ mới 5 box cuối tốn 5 đơn vị. Sửa pre-label tốn 0,3 × 7 + 1 × 1 + 0,5 × 1 = 3,6 đơn vị, tiết kiệm 28% trên frame này. Công để khớp bản v1 tăng từ 12 lên 18 vì v1 giữ cả 7 box bị xóa trong lượt rà và có thêm các nhãn khác.

## Quyết định khi rà 10 box đầu

Giữ `pp_id` 0 và 2. Sửa hướng box 1 từ 1,538 thành 4,680 rad, tương ứng xe đang đi về phía trước trên cam03. Xóa các box 3–9 sau khi đối chiếu camera vì hình chiếu rơi vào hàng cây, bụi cây hoặc vật ven đường. Box 10 nằm ngoài lượt rà, được giữ trong bản xuất và được phép đo tính vào cột “Giữ”. Bổ sung người đi bộ thấy trên cam08, dùng hình học từ box 3960 của v1 sau khi đối chiếu ảnh. Ảnh đối chiếu nằm ở `local/t1_plot/review.jpg`.

| Box tin được | Class | pp_score | Bằng chứng |
|---|---|---:|---|
| p1 (pp_id 0) | Car | 0,9163 | Xe trắng sát bên trên cam07 và cam08, box chứa 3.587 điểm. |
| p2 (pp_id 1) | Car | 0,8988 | Cam03 thấy rõ đuôi xe trước mặt. Vị trí và lớp phù hợp, hướng cần sửa. |
| p3 (pp_id 2) | Cyclist | 0,7433 | Cam03 thấy người lái xe hai bánh phía phải làn đường, có 143 điểm trong box. |

| Box không tin | Class | pp_score | Bằng chứng |
|---|---|---:|---|
| p4 (pp_id 3) | Car | 0,6403 | Cam03 cho thấy hàng cây xanh trong khung xe. |
| p6 (pp_id 5) | Cyclist | 0,5961 | Cam06 cho thấy tán cây đỏ trong khung, chỉ có 30 điểm. |
| p9 (pp_id 8) | Car | 0,5292 | Cam07 thấy bụi cây tròn cạnh người đi bộ. Box chứa tới 589 điểm. |

Script Day 24 trả về 14 cờ cho 11 cuboid, chi tiết trong `local/t1_flags.csv`. Cờ E6 ở p7 giúp tìm ra một box Car sai trên dải cây ở cam06. Script bỏ sót p6, một box Cyclist cũng nằm trên cây. Trên frame này, số điểm lớn hoặc điểm tin cậy cao riêng lẻ chưa đủ để giữ box. Với hàng cây sát đường, cần đối chiếu hình chiếu camera để xác định lớp.


Ghi chú môi trường: job 74 nêu trên thuộc máy làm T1 nguồn. Các task Day25 tái tạo local là 47–52; chưa tái tạo task T1 hoặc CSV nguồn trên checkout này.

## Đối soát với bản xuất job 74 được bổ sung

CSV job 74 trong RAR hiện có 4 box: 2 Car, 1 Cyclist, 1 Pedestrian, frame s03f33. Số 5 box, công 3,6 và tiết kiệm 28% ở trên thuộc lần đo lịch sử trong bàn giao. Chưa có snapshot detector T1 và CSV v1 để tái tính các công trên bản 4 box mới; không dùng 28% cho giai đoạn mới.
