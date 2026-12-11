# Trạng thái hoàn thiện · Day 25

## Cơ sở xác nhận

User xác nhận P1 đã kiểm ảnh T4 và cả 60 mẫu QC T6 đều OK, sử dụng máy của P3 do sự cố kỹ thuật. Hồ sơ ghi reviewer P1 và giữ nguyên số đo, seed, hash. Việc đổi người ở từng vòng hoặc đóng góp cá nhân khác không được suy ra thêm từ xác nhận này.

## Đã chuẩn bị

- T4: giữ 28 dòng kiểm số, tổng hợp 12 mục xác minh hai frame/lô sau xác nhận OK. Bổ sung fix log số lượng xóa sáu lô, ghi rõ thiếu ID/lý do gốc.
- T5: giữ nguyên nội dung đồng đội, thêm số bản cuối vào báo cáo và ba ticket. Đo lại báo cáo sau sửa khớp hoàn toàn bàn giao: 904 box trong 50 m, 1.168 cờ trên 775 box.
- T6: 60/60 mẫu QC OK do đồng đội xác nhận, level trống, seed 42 và hash giữ nguyên. Quyết định Hold lo1 vì thiếu truy vết 108 box xóa; Release lo2–lo6 theo QC và số đo hiện có.
- T7–T8: có bộ trình bày đúng năm slide và bốn câu hỏi/đáp chuẩn bị phản biện. Chưa có đáp án Coach hoặc biên bản phản biện thực tế.
- Báo cáo nhóm có bảng sáu lô, số đo, giới hạn và căn cứ quyết định. Năm bản cá nhân có phân công và ba câu exit ticket, chờ từng chủ báo cáo xác nhận đóng góp/trải nghiệm riêng.
- QC.md trỏ sang task/job local 47–52, giữ nguyên 60 danh tính mẫu.

## Còn thiếu đầu vào / thao tác nộp

1. Sáu data/loN/prelabel.json gốc, danh sách/hình học 156 box đã xóa và lý do xóa. Không dùng bản cuối thay bản gốc để chạy gate. Lo1 tiếp tục Hold.
2. Nhật ký đầy đủ trên máy nguồn, việc đổi người qua ba vòng và xác nhận các báo cáo cá nhân.
3. Đáp án Coach T7 và phản hồi T8. Slide 4 ghi rõ điều thiếu trong hồ sơ đã phát hiện, chưa gọi là kết quả sau công bố đáp án. Chưa tạo verdict_revised.json.
4. Mốc Git lock-d25 và submit-d25. Tạo tag theo đúng thứ tự khi đủ nguồn và qua gate.
5. Từng thành viên tự nộp URL LMS theo hạn của ca học.

## Ngân sách và phạm vi QC

Nhật ký tổng hợp có 28 dòng opened=N và 12 mục xác minh opened=Y từ xác nhận của đồng đội. Công cụ đếm 12/40, còn 28 theo nhật ký hiện có. Chưa đối chiếu toàn bộ các lần mở lại ở máy nguồn. T6 có 10/9/12/9/10/10 mẫu, tổng 60, không tính vào 40. Tổng box cuối 936, trong 50 m là 904. Mẫu QC trên box còn lại không đo recall của các vật bị mất sau xóa.

## Nguồn và hỗ trợ

Nhãn và số lịch sử lấy từ hồ sơ nhóm ở 8a66580. Phép đo lại dùng LiDAR VF local sau chuyển trục x=-raw_y, y=raw_x. Tái tạo CVAT đã kiểm đọc lại 936 box, 36 point cloud và 252 ảnh liên quan bằng số/hash. Công cụ hỗ trợ tổng hợp, tính số và soạn hồ sơ. Kết quả xác minh ảnh/QC lấy từ xác nhận của đồng đội do user cung cấp. Chưa có Gold hoặc đáp án Coach để đo độ chính xác cuối.

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.
