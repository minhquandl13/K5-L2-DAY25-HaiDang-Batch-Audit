# Quyết định cho sáu lô · Nhóm 42

**Cơ sở QC:** P1 đã xác nhận cả 60 mẫu đều OK, sử dụng máy của P3 do sự cố kỹ thuật, theo thông tin user cung cấp. Quyết định kết hợp kết quả QC với số đo đã có. Không suy ra cả nhóm cùng xem từng box.

Seed QC: `random.seed("42")`. Giữ nguyên 60 khóa và lot_sha256 của sáu tệp cuối. Mẫu trong bán kính ngang 50 m.

| Lô | Box cuối / trong 50 m | Mẫu QC OK | chinh / nang | Chẩn đoán bàn giao | Quyết định | Nguyên nhân đề xuất |
|---|---:|---:|---:|---|---|---|
| lo1 | 112 / 111 | 10/10 | 0 / 0 | L-NONE | Hold | quy trình |
| lo2 | 136 / 105 | 9/9 | 0 / 0 | L-OTHER | Release | quy trình |
| lo3 | 174 / 174 | 12/12 | 0 / 0 | L-NONE | Release | model |
| lo4 | 162 / 162 | 9/9 | 0 / 0 | L-SIZE | Release | quy trình |
| lo5 | 172 / 172 | 10/10 | 0 / 0 | L-NONE | Release | model |
| lo6 | 180 / 180 | 10/10 | 0 / 0 | L-Z | Release | quy trình |

## Căn cứ quyết định

- **lo1:** Hold vì xóa 108/220 box và thiếu truy vết gốc; trong 50 m Cyclist giảm 69 xuống 6. Mẫu chỉ gồm box còn lại, không đo vật bị thiếu.
- **lo2:** Release dựa trên QC đã được đồng đội xác nhận OK. Thiếu thuộc tính được giữ ở TK-3 để xử lý truy vết, chưa có bằng chứng lỗi hình học cả lô còn lại.
- **lo3:** Release dựa trên QC đã được đồng đội xác nhận OK. Cặp Cyclist–Car cuối có 6/14 vượt 135 độ trong 8 m, dưới ngưỡng 50%; chưa có đáp án Coach.
- **lo4:** Release dựa trên QC đã được đồng đội xác nhận OK. Bản cuối còn 127 Car, 70/127 đạt cả ba khoảng; rộng trung vị 1,728 m so với 1,486 m trước sửa.
- **lo5:** Release dựa trên QC đã được đồng đội xác nhận OK. Bản cuối còn 114 Car, rộng trung vị 1,743 m; cờ kích thước/tâm vẫn cần đọc trong bối cảnh sai số model.
- **lo6:** Release dựa trên QC đã được đồng đội xác nhận OK. Gap Car trung vị từ +0,518 m trên 117 mẫu nền gốc xuống +0,138 m trên 110 mẫu nền cuối; không phải so cùng tập cặp.

Áp dụng luật README cho phiên bản cuối. Gợi ý summary là Release cả sáu lô với kết quả 60 mẫu OK đã được đồng đội xác nhận. Nhóm giữ Hold lo1 vì bằng chứng thiếu vật sau xóa chưa đủ, dù đủ 10 mẫu trên các box còn lại. Không có qc_shortfall: số box đủ điều kiện mỗi lô đều trên 8.

L-OTHER của lo2 mô tả thuộc tính thiếu trong bàn giao, chưa khẳng định Coach cài lỗi hình học. Root cause là giả thuyết cần Coach/đội model xác nhận. Các cảnh báo L-XY xuất hiện ở cả sáu lô nên không tự chứng minh cả sáu lô còn hỏng.

## Ngân sách và phần chưa có nguồn

Nhật ký giữ 28 dòng kiểm bằng số (opened=N) và 12 mục xác minh T4 tổng hợp sau xác nhận OK của đồng đội (opened=Y), hai mục/lô. Công cụ đếm 12/40, còn 28 theo nhật ký hiện có. Đây là phiếu tổng hợp sau xác nhận; cần đối chiếu các lượt mở lại và ba vòng đổi người tại máy nguồn để chốt toàn bộ ngân sách thực tế.

Thiếu sáu pre-label gốc, danh sách từng box xóa, đáp án T7 và biên bản phản biện T8. Chưa có tag lock-d25. Không tạo verdict_revised.json vì đây là cập nhật trước khóa, chưa có đổi quyết định sau phản biện.

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.

## Nguồn frame đã đối soát trước khóa

Đã nhận RAR CSV nguồn từ user, đối soát 936 box cuối và tập frame của sáu task nguồn. Gate chạy với --data local/cvat_source_reference, dựng từ CSV/frame list có hash, metadata ghi đúng giai đoạn sau chỉnh sửa. Đoạn thiếu nguồn ở trên nói đến bộ detector nguyên gốc 1.092 box, vẫn chưa phục hồi. Giữ toàn bộ verdict và hash QC. T8 chuyển sang tự phản biện nội bộ theo lựa chọn user, T7 chưa có đáp án Coach. Mốc khóa/nộp thực tế lấy từ tag Git, không nhận là tag đã được tạo trong giờ học.
