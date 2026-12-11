# Báo cáo cá nhân · Day 25 · Nguyễn Hải Đăng

- MSSV: 2A202603190
- Nhóm 42, lớp L2A ca sáng. Mã vai: P4
- Phần việc: phụ trách QC, `qc.csv` và `decision.md`

## Phần việc QC và quyết định

Mẫu QC gồm 60 box rút bằng seed `42` từ sáu tệp cuối, trong bán kính 50 m, không trùng. P1 (Cao Quang Linh) là người xem và xác nhận 60/60 mẫu OK; cả nhóm đã thống nhất đây là kết quả QC cuối cùng. Phần của tôi là đối chiếu danh sách mẫu với bản cuối, tổng hợp kết quả vào [qc.csv](../../ket-qua/qc.csv) và ghép với số đo của script để ra quyết định.

| Lô | Mẫu | OK | Quyết định ở mốc khóa | Quyết định cuối |
|---|---:|---:|---|---|
| lo1 | 10 | 10 | Hold | **Release** |
| lo2 | 9 | 9 | Release | **Release** |
| lo3 | 12 | 12 | Release | **Release** |
| lo4 | 9 | 9 | Release | **Release** |
| lo5 | 10 | 10 | Release | **Release** |
| lo6 | 10 | 10 | Release | **Rework** |
| **Tổng** | **60** | **60** | | |

Hai quyết định đổi sau mốc khóa, ghi trong [verdict_revised.json](../../ket-qua/verdict_revised.json):

- **lo6, Release sang Rework.** Nhóm đã hạ Car, nhưng 39/54 Cyclist ở bản cuối vẫn cao hơn chuẩn lớp ít nhất 0,30 m. Mẫu QC của lo6 chỉ có 3 Cyclist, quá ít để bác bỏ số đo trên cả lớp.
- **lo1, Hold sang Release.** Phần box còn lại đạt QC 10/10. Car hẹp hơn 1,70 m chiếm 32/98, ngang các lô khác, nên đây là sai lệch chung của model. Điểm chưa chắc là 108 box đã xóa: mới đối chiếu được 3 box, đều là box ma.

## Phiếu cá nhân

Các dấu hiệu dưới đây lấy từ số đo của script và nhật ký nhóm.

| Phần | Kết luận của tôi | Dấu hiệu | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame `s03f33` | Sửa pre-label rẻ hơn vẽ mới | Công sửa 3,6 so với 5 đơn vị, tiết kiệm 28%. 7/11 box bị xóa vì nằm trên cây, bụi hoặc vật ven đường | Đo thêm frame khác vì một frame chưa đại diện |
| Vòng 1 · lo5 | Chưa thấy lỗi cả lô | 33/123 Car (27%) hẹp hơn 1,70 m, trong khi lo4 là 135/135. Rộng trung vị 1,741 m, ngang các lô khác | Kiểm nhóm Pedestrian vì chỉ có 10 box |
| Vòng 2 · lo5 | Không sửa hình học cả lô | Đáy Car cách nền +0,145 m, Cyclist +0,033 m. Nhóm chỉ xóa 10 box, còn 172 | Pedestrian có trung vị +0,494 m nhưng chỉ 10 box, cần xem từng box |
| Vòng 3 · lo3 | Giữ Release | Cyclist ngược hướng Car gần nhất 6/14 cặp (8 m, 135°), dưới ngưỡng 50%. QC 12/12 OK | Xem camera các cặp ngược hướng để tách box sai khỏi xe thật sự đi ngược chiều |
| Một cảnh báo tôi cho là nhầm | `L-XY` trên Car của lo2 | 57/57 Car đủ điểm đều lệch tâm trên 0,5 m. Cả sáu lô cùng bật cờ này, và 41/60 mẫu QC mang E7 dù đều OK. LiDAR chỉ quét mặt xe gần cảm biến nên tâm điểm bị kéo lệch | So tâm box với thân xe trên camera trước khi dịch ngang |
| Một box định giữ nhưng xem lại phải sửa | `lo6/s01f56:p28`, Cyclist | Ở mốc khóa box này được giữ cùng lô Release. Đo lại thì đáy cao hơn nền +0,546 m, ngang trung vị của Cyclist cả lô | Hạ box xuống nền địa phương rồi kiểm lại trên camera |

**Một điều tôi đổi sau khi tự đối chiếu:** kết quả QC đạt không đủ để Release một lô. Lo6 đạt 10/10 nhưng lỗi nằm ở Cyclist, lớp chỉ có 3 box trong mẫu. Lần sau tôi sẽ xem số mẫu theo từng lớp, rồi đọc lại cảnh báo của script ở lớp có ít mẫu trước khi chốt.

**Điều tôi còn phân vân:** Cyclist trong 50 m của lo1 giảm từ 69 xuống 6 sau khi xóa. QC chỉ lấy mẫu từ box còn lại nên không cho biết có xe thật nào bị xóa nhầm.

## Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Lỗi một box chỉ xảy ra ở từng trường hợp riêng. Lỗi cả lô là cùng một kiểu sai lặp trên phần lớn box của một lớp và lệch rõ so với các lô khác của cùng model.

Ví dụ `L-SIZE` ở lo4: 135/135 Car gốc hẹp hơn 1,70 m, rộng trung vị 1,486 m, trong khi năm lô kia là 1,72–1,83 m. Cyclist cùng lô vẫn đúng cỡ. Người khác có thể kiểm lại bằng mục `evidence.Car.w` của lo4 trong [batch_report.json](../../ket-qua/batch_report.json).

### 2. Sau một phép sửa, bằng chứng nào để giữ hay hoàn tác?

Tôi so chỉ số trước và sau trên cùng những box đó, rồi kiểm xem có box đúng nào bị làm hỏng không.

Ví dụ ở lo6, nhóm hạ 0,45 m cho các Car có đáy cao hơn nền trên 0,30 m. Trên 85 Car có ở cả bản trước và sau sửa, trung vị đáy trừ nền giảm từ +0,588 m xuống +0,138 m. Cả 85 box đều gần mặt đất hơn và không box nào chìm quá 0,30 m, nên giữ phép sửa. Kiểm riêng trên hai frame khác nhau: `s01f43:p3` từ +0,390 m còn −0,060 m, `s01f56:p3` từ +0,454 m còn +0,004 m.

Tôi sẽ hoàn tác nếu box vốn đúng bị làm sai. Nếu hạ cả lớp Car, `s01f43:p2` sẽ từ +0,159 m xuống −0,291 m, vì vậy nhóm chỉ hạ các box vượt ngưỡng.

### 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?

Xem hết cả 7 box và chọn **Hold**. Ghi lý do ở `qc_shortfall` của lô đó trong `diagnosis.json`, kèm `root_cause`, ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`. Ghi số box thực tế và seed trong `decision.md`. Mẫu thiếu được bù từ lô khác cho đủ 60, nhưng lô này vẫn giữ Hold đến lúc nộp. Nhóm 42 không gặp trường hợp này vì lô ít nhất cũng có 105 box đủ điều kiện.

## Nguồn

[Phiếu QC](../../ket-qua/qc.csv) · [Quyết định ở mốc khóa](../../ket-qua/decision.md) · [Quyết định đổi sau khóa](../../ket-qua/verdict_revised.json) · [Báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json) · [Ghi chú script](../../ket-qua/script_note.md) · [Báo cáo nhóm](group_report.md)
