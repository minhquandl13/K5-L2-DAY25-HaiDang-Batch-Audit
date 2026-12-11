# Báo cáo nhóm · Day 25 · Kết luận cuối

Nhóm Nhom42, L2A ca sáng. Danh sách và phân công tại [TEAM.md](../../TEAM.md). Hồ sơ T1–T6 giữ nguyên ở `lock-d25` (`a64e3e6`). Phần sau khóa áp dụng kết luận teammate theo chỉ dẫn cuối của user: **lo1–lo5 Release, lo6 Rework**.

## Căn cứ và phạm vi xác nhận

Nguồn kết luận là [báo cáo P1](2202603050_CaoQuangLinh.md), remote commit `a70e13f`, tích hợp tại `73c809d`. User yêu cầu coi verdict teammate là cuối cùng. Đây là căn cứ chốt phán quyết, không phải xác nhận mới rằng agent đã trực tiếp xem ảnh hoặc P1 đã chấm 60/60 OK trên máy P3.

P1 không xác nhận thông tin 60/60 OK gán cho P1 trong hồ sơ cũ. Vì vậy `qc.csv`, `decision.md`, `diagnosis.json`, `audit_log.csv` và các mô tả tương ứng ở `lock-d25` được giữ làm lịch sử, không dùng tuyên bố 60/60 OK làm kết quả QC cuối. Báo cáo P1 nêu 24/60 mẫu E6 (lo1–lo6: 2/0/5/4/6/7); đây là số liệu tiếp nhận, chưa có phiếu từng mẫu đủ reviewer/code/level để tái dựng một bảng QC mới. Không tự gán mức lỗi hoặc người trực tiếp xem.

Chưa có đáp án Coach T7 hoặc biên bản phản biện lớp. T8 thực hiện theo phạm vi tự phản biện nội bộ bằng số liệu mà user chọn. Chưa kiểm chứng độc lập bộ ảnh/LiDAR/calib Day25 gốc hoặc thư mục `local/backup_2301` của teammate trên máy hiện tại. Nguồn Data-VF cũ dùng khi phục hồi CVAT không được coi là bằng chứng trực quan chính thức cho quyết định cuối.

## Quyết định cuối sau khóa

| Lô | Box cuối / trong 50 m | Quyết định khóa | Quyết định cuối | Căn cứ tiếp nhận từ teammate |
|---|---:|---|---|---|
| lo1 | 112 / 111 | Hold | **Release** | Ba box xóa được đối chiếu là E6; Car hẹp 32/98 thuộc sai lệch model chung; chấp nhận verdict theo user, chưa chứng minh toàn bộ 108 box xóa |
| lo2 | 136 / 105 | Release | **Release** | L-OTHER thiếu pp_id/score thuộc quy trình; có E4/E1 đơn lẻ, chưa ủng hộ L-XY |
| lo3 | 174 / 174 | Release | **Release** | H3 8/21 ở 10 m/150° và 7/17 ở 8 m/135°, đều dưới 50%; lỗi E6 chung |
| lo4 | 162 / 162 | Release | **Release** | L-SIZE Car đã sửa; 70/127 (55,12%) đạt cả ba khoảng |
| lo5 | 172 / 172 | Release | **Release** | Car/Cyclist đồng nhất với nền model; không co giãn hàng loạt Pedestrian khi mẫu E6 chi phối |
| lo6 | 180 / 180 | Release | **Rework** | Còn L-Z Cyclist/Pedestrian sau khi chỉ hạ Car; root_cause **quy trình** |

Hai thay đổi lo1 và lo6 được ghi trong [verdict_revised.json](../../ket-qua/verdict_revised.json). Bốn lô còn lại giữ quyết định ở `diagnosis.json`; nguyên nhân trong hồ sơ vẫn là nhận định nhóm, chưa phải đáp án Coach. Rework là kết quả đánh giá lô, không đòi hỏi sửa nhãn sau khóa để được nộp hồ sơ.

## Số liệu và đối soát nguồn

- Tổng 936 box cuối, 904 trong 50 m; 60 khóa mẫu seed chuỗi `42`, phân bổ 10/9/12/9/10/10. Danh tính mẫu và hash giữ nguyên.
- Lo4 Car rộng trung vị 1,486 m (135 Car) → 1,728 m (127 Car); đạt ba khoảng 0/135 trước sửa, 72/135 ngay sau scale trước xóa, 70/127 ở bản cuối. Phép scale l/w/h = 1,15/1,16/1,18 và giữ đáy.
- Lo6 Car median gap +0,518 m (117 mẫu nền) → +0,138 m (110 mẫu); đây là hai quần thể khác nhau, chưa đo tác động theo từng cặp. Theo báo cáo teammate, Cyclist còn +0,546 m (51 mẫu nền), Pedestrian +0,873 m; không suy từ Car đạt sang mọi lớp đạt.
- Cờ script 1.535 trên 1.060 box gốc → 1.168 trên 904 box cuối; 48/60 khóa QC có ít nhất một cờ, 77 lượt mã (E7=41, E3=20, E2=14, E6=1, E1=1). Đây là chỉ số sàng lọc; 48/60 không phải tỷ lệ lỗi thật hoặc đối chiếu Gold.
- `cuboid_export_jobs68-76.rar`: đối chiếu đủ 936 box cuối khớp class/hình học/occluded. Sáu task nguồn đã qua chỉnh sửa có 941 box; gói không chứa đủ 1.092 dự đoán detector ban đầu, ảnh, LiDAR, calib hoặc phiếu xác nhận reviewer. Tham chiếu frame ở `local/cvat_source_reference` chỉ phục vụ gate frame membership.
- Nguồn lo4/job71 → job75 có 162 → 162 box, công biến đổi matcher 66,1; lo6/job73 → job76 có 185 → 180, công 45,3. Đây là giữa hai snapshot, không phải công so Gold. Không ghép chưa chứng minh vật bị xóa/thêm thực tế.
- T1 lịch sử: công 3,6, tiết kiệm 28% so vẽ mới 5 box. Job74 mới chỉ có 4 box; thiếu snapshot detector/v1 để tái tính, nên không áp dụng 28% cho bản mới.

## T4 và nguồn QC không đồng nhất

Nhật ký khóa có 28 dòng kiểm số opened=N và 12 mục xác minh tổng hợp, công cụ đếm 12/40. Báo cáo P1 mới nêu 38/40 lượt từ hồ sơ nguồn khác, còn hai lượt lo2, và một khóa T4–T6 trùng `lo6/s01f43/p2`. Chưa có log từng lượt hoặc nguồn trực quan chính thức trên máy này để hợp nhất; không cộng 12 với 38 hoặc ghi thành số lượt đã được agent kiểm. T6 60 mẫu tách khỏi ngân sách 40.

## T8 · Bốn câu tự phản biện nội bộ

### 1. Vì sao không giữ kết luận 60/60 OK?

Báo cáo P1 mới trực tiếp không xác nhận thông tin đó và nêu 24/60 E6. User đã chọn verdict teammate làm cuối. Giữ QC khóa để bảo toàn lịch sử; báo cáo và PDF cuối ghi rõ nguồn bị thay thế, không biến cờ script thành nhãn QC thật. Chưa có đủ dữ liệu từng mẫu để suy ra số lỗi nặng/chính/nhẹ hoặc gọi 36 mẫu còn lại đều OK.

### 2. Vì sao lo6 Rework dù Car cải thiện?

Phép hạ 90 Car không xử lý Cyclist/Pedestrian. Theo teammate, Cyclist còn median +0,546 m, 39/54 vượt 0,30 m; ví dụ `s01f56:p28` +0,5458 m, và Car `s01f56:p35` còn +0,8360 m. Nhóm giữ phép sửa Car nhưng đổi Release → Rework, root_cause quy trình. Đây là chốt theo báo cáo được user chấp nhận, không phải agent vừa xem ảnh chính thức hoặc được Coach xác nhận.

### 3. Vì sao lo1 chuyển Release khi còn thiếu truy vết 108 box?

Teammate đề xuất Release sau khi đối chiếu ba box xóa là E6 và phân biệt lỗi model chung với lỗi riêng cả lô. User chỉ định dùng verdict này làm cuối. Tuy nhiên ba trường hợp không đại diện đủ 108 lần xóa; RAR lo1 đã chỉ còn 112 box. Vì vậy ghi rõ rủi ro E5/recall chưa kiểm hết trong bằng chứng revision, không tuyên bố đã phục hồi toàn bộ dữ liệu hoặc mọi lần xóa đúng.

### 4. Điều gì đã bị bỏ sót và chưa thể kết luận?

Hồ sơ cũ dựa vào xác nhận 60/60 OK thiếu phiếu trực quan độc lập; chỉ nhìn Car có thể bỏ sót lớp Cyclist/Pedestrian. Hai trung vị trên tập khác nhau không đo được tác động theo cặp; cờ script và box ít điểm chưa tự chứng minh lỗi. T1 có hai giai đoạn 5 và 4 box; 12/40 và 38/40 thuộc hai hồ sơ chưa đồng nhất. Chưa có Coach T7, Gold hoặc phản biện lớp để viết kết luận sau công bố.

## Hồ sơ cuối và mốc Git

Sau `lock-d25` chỉ đổi `present.pdf`, `verdict_revised.json` và báo cáo cá nhân/nhóm được phép. Không sửa JSON nhãn, QC khóa hoặc script kiểm; không tạo ảnh/phiếu reviewer giả. `submit-d25` ghi nhận gói nộp theo verdict teammate và phạm vi tự phản biện nội bộ được user chấp nhận. Tag dùng thời gian thực tế; không xác nhận đã hoàn thành LMS.

Nguồn: [báo cáo P1](2202603050_CaoQuangLinh.md), [revision cuối](../../ket-qua/verdict_revised.json), [PDF 5 slide](../../ket-qua/present.pdf), [batch trước](../../ket-qua/batch_report.json), [batch sau](../../ket-qua/batch_report_sau_sua.json), [đối soát RAR ở mốc khóa](../../ket-qua/export_reconciliation.md). Các tuyên bố xác nhận P1 trong tài liệu khóa là lịch sử đã được đính chính tại báo cáo này.
