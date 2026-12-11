# Trạng thái gói hoàn thiện · Day 25

## Phạm vi đã thống nhất

P1 xác nhận ảnh và 60/60 QC OK, sử dụng máy P3 do sự cố kỹ thuật. User chọn tự phản biện nội bộ bằng số liệu và ghi rõ chưa có đáp án Coach. Không quy phần xác minh này cho cả năm người hoặc nhận là đã phản biện với nhóm khác.

## Nguồn đã bổ sung và kiểm chứng

User cung cấp cuboid_export_jobs68-76.rar. Đối soát đủ 936 box cuối khớp hình học, class, occluded với các CSV; không đổi JSON cuối, seed 42 hoặc hash mẫu QC. Các task nguồn 68–73 hiện có 941 box sau chỉnh sửa, không phải bộ 1.092 dự đoán nguyên gốc. Có frame list thật để kiểm danh tính khung nguồn của cả sáu lô. Tham chiếu local/cvat_source_reference ghi rõ nguồn CSV/job/task/hash và giai đoạn chỉnh sửa, chỉ dùng đối chiếu frame cho gate.

Lệnh gate của gói này:

```powershell
python -m labkit --checkpoint lock --data local/cvat_source_reference
python -m labkit --checkpoint submit --data local/cvat_source_reference
```

Không sửa bộ kiểm tra hoặc dùng bản cuối giả làm detector gốc. CSV nguồn/RAR, point cloud và ảnh chỉ giữ local. Chi tiết tại export_reconciliation.md.

## Hồ sơ hoàn thiện

- T1–T6: đủ các đầu ra, ba ticket, sáu nhãn cuối, 60 mẫu QC hợp lệ. Giữ Hold lo1, Release lo2–lo6.
- Đối chiếu script với QC: 48/60 box có cờ dù P1 xác nhận OK; 77 lượt mã, E7 chiếm 41. Không coi QC P1 là Gold.
- T4: nhật ký tổng hợp 12 mục xác minh, 28 dòng kiểm số; đối soát chênh lệch 156 box theo lớp. Có thêm đối chiếu hai giai đoạn CSV ở lo4 và lo6. Nhật ký chưa đo toàn bộ lần mở lại hoặc chứng minh đổi người qua ba vòng.
- T1: CSV job 74 mới có 4 box. Công 3,6 và tiết kiệm 28% là số của lần đo lịch sử có 5 box, chưa tái tính cho snapshot mới.
- T8: tự phản biện nội bộ theo lựa chọn user. Kết quả và câu trả lời có số nằm trong báo cáo nhóm ở mốc submit; PDF giữ đúng năm slide. Năm bản cá nhân có ba câu exit ticket và ghi đúng phần việc đã biết.

## Các giới hạn giữ lại khi nộp

Chưa có đáp án Coach T7 hoặc phản biện thực tế với nhóm khác. Chưa có detector nguyên gốc và danh sách từng box đã xóa trước khi xuất CSV, vì vậy lo1 tiếp tục Hold. Chưa có Gold để chấm độ đúng chẩn đoán hoặc recall. Các đóng góp cá nhân khác chưa được user xác nhận riêng. Các tag lock-d25 và submit-d25 ghi thời điểm tạo thật; trạng thái công bố lấy từ tag trên GitHub, không suy ra đã khóa trong giờ học. Từng thành viên tự nộp URL LMS theo hạn Coach.
