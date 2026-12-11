# Đối soát bản xuất và tự kiểm trước khóa · Nhóm 42

## Nguồn thực tế

`cuboid_export_jobs68-76.rar` do user cung cấp. SHA-256: `178a0a9833c6159936174e2c5e8a0f1fb9b76b8e28d14db91997e95238f0ce12`. Các CSV, frame list và manifest giữ local; không đưa RAR hoặc snapshot nguồn lên Git.

Jobs 68–73 là các task nguồn đang có sau chỉnh sửa; jobs 75/76 là task lo4/lo6 sau sửa; job 74 là T1. Sáu task nguồn cộng 941 box, các bản cuối cộng 936. Gói không chứa nguyên vẹn 1.092 dự đoán model ban đầu và không khôi phục được mọi box đã xóa trước khi xuất.

Đã đối chiếu đủ 936 box cuối theo frame, class, hình học và occluded. Thứ tự dòng CSV có khác JSON ở một số frame, nên ghép bằng hình học thay vì thay thứ tự box. Không thay sáu JSON cuối hoặc 60 khóa/hash QC.

## Tham chiếu khung cho gate

Dựng `local/cvat_source_reference/loN/prelabel.json` từ CSV task nguồn thật và frame list đi kèm. Metadata ghi rõ `cvat_source_task_export_after_edits`, ID job/task, hash CSV và hash RAR. Các tệp này dùng để đối chiếu tập frame nguồn với bản cuối trong gate QC; không dùng thay số liệu baseline model lịch sử hoặc tuyên bố đã khôi phục gói detector gốc.

```powershell
python -m labkit --checkpoint lock --data local/cvat_source_reference
```

Bộ kiểm tra không sửa đổi. Khác biệt so với lệnh mặc định là chỉ định đúng thư mục tham chiếu đã phục hồi từ bản xuất CVAT.

## So sánh hai giai đoạn xuất có sẵn

| Lô | Job nguồn / cuối | Box nguồn / cuối | Giữ | Cần sửa theo ngưỡng | Không ghép nguồn / cuối | Công biến đổi |
|---|---|---:|---:|---:|---:|---:|
| lo1 | 68 / 68 | 112 / 112 | 111 | 0 | 0 / 0 | 0.0 |
| lo2 | 69 / 69 | 136 / 136 | 105 | 0 | 0 / 0 | 0.0 |
| lo3 | 70 / 70 | 174 / 174 | 174 | 0 | 0 / 0 | 0.0 |
| lo4 | 71 / 75 | 162 / 162 | 33 | 127 | 2 / 2 | 66.1 |
| lo5 | 72 / 72 | 172 / 172 | 172 | 0 | 0 / 0 | 0.0 |
| lo6 | 73 / 76 | 185 / 180 | 94 | 85 | 6 / 1 | 45.3 |

Công tính trong 50 m bằng matcher của prelabel.py: 0,3 × không ghép nguồn + không ghép cuối + 0,5 × cặp cần sửa. Không ghép ở IoU BEV 0,5 chưa chứng minh vật bị xóa/thêm ngoài thực tế. Các số trên là công giữa hai snapshot người cung cấp, không phải công sửa với Gold hay mức tiết kiệm so với detector nguyên gốc.

Lo4 có class nguồn Car=129, Cyclist=28 và bản cuối Car=127, Cyclist=30. Lo6 nguồn 185 box, cuối 180. Gói giúp truy vết thêm giai đoạn sửa; chưa giải thích riêng từng quyết định hoặc toàn bộ các lần xóa trước giai đoạn xuất.

## Đối soát giảm số lượng theo lớp trong 50 m

| Lô | Class | Số gốc trong báo cáo lịch sử | Số cuối | Chênh lệch giảm |
|---|---|---:|---:|---:|
| lo1 | Car | 141 | 98 | 43 |
| lo1 | Cyclist | 69 | 6 | 63 |
| lo1 | Pedestrian | 9 | 7 | 2 |
| lo2 | Cyclist | 30 | 21 | 9 |
| lo3 | Car | 138 | 133 | 5 |
| lo3 | Cyclist | 38 | 34 | 4 |
| lo4 | Car | 135 | 127 | 8 |
| lo5 | Car | 123 | 114 | 9 |
| lo5 | Cyclist | 49 | 48 | 1 |
| lo6 | Car | 128 | 121 | 7 |
| lo6 | Cyclist | 59 | 54 | 5 |

Tổng chênh lệch 156 box; riêng lo1 giảm 108, trong đó Cyclist giảm 63/69. Đây là đối soát số lượng hai báo cáo, chưa có hình học nguyên gốc của toàn bộ phần giảm. Giữ Hold lo1 và root_cause quy trình.

## Cờ script so với QC được P1 xác nhận

Trong 60 mẫu QC đều được P1 xác nhận OK trên máy P3, 48 mẫu (80%) mang ít nhất một cờ script. Có 77 lượt cờ: E7=41, E3=20, E2=14, E6=1, E1=1. Một box có thể có nhiều mã. Đây là bất đồng giữa sàng lọc tự động và QC của P1 trên mẫu đã chọn, không đo precision/recall với Gold và không suy rộng cho 904 box.

| Lô | Mẫu có cờ / tổng QC | QC P1 |
|---|---:|---|
| lo1 | 7/10 | Tất cả OK |
| lo2 | 6/9 | Tất cả OK |
| lo3 | 11/12 | Tất cả OK |
| lo4 | 8/9 | Tất cả OK |
| lo5 | 7/10 | Tất cả OK |
| lo6 | 9/10 | Tất cả OK |

## T1: phân biệt các lần đo

Job 74 hiện có 4 box trên s03f33 (2 Car, 1 Cyclist, 1 Pedestrian), khác giai đoạn 5 box trong báo cáo T1 trước đó. Các số công 3,6 và tiết kiệm 28% được giữ như kết quả lịch sử của lần đo đã bàn giao. Thiếu snapshot detector T1 và CSV v1 dùng cho lần đo nên chưa tái tính ba phép so sánh cho bản xuất mới; không áp dụng tỷ lệ 28% cho 4 box hiện tại.

## Phạm vi hoàn thiện đã thống nhất

QC: P1 xác nhận OK, dùng máy P3 vì sự cố kỹ thuật. T8: thực hiện tự phản biện nội bộ bằng số liệu theo lựa chọn user. T7: chưa có đáp án Coach. Không tự tạo đáp án, không ghi là đã phản biện với nhóm khác và không đặt thời gian Git lùi về giờ học. Kết quả phản biện nội bộ và lời giải thích giữ quyết định nằm trong báo cáo nhóm ở mốc submit.
