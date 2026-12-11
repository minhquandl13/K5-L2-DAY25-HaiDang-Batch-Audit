# Báo cáo nhóm · Day 25 · Nhóm 42

Lớp L2A ca sáng. Thành viên và phân công tại [TEAM.md](../../TEAM.md).

**Kết luận:** lo1–lo5 **Release**, lo6 **Rework** (nguyên nhân gốc: quy trình). Nhóm tìm thấy hai lỗi cả lô về hình học. Lỗi kích thước Car ở lo4 đã sửa xong. Lỗi độ cao ở lo6 đã sửa cho Car nhưng còn nguyên ở Cyclist.

## 1. Quyết định từng lô

| Lô | Box cuối / trong 50 m | QC | Chẩn đoán | Ở mốc khóa | Cuối cùng | Căn cứ chính |
|---|---:|---:|---|---|---|---|
| lo1 | 112 / 111 | 10/10 OK | L-NONE | Hold | **Release** | Car hẹp hơn 1,70 m chiếm 32/98 (32,7%), ngang lo3, lo4, lo6 (33–35%) |
| lo2 | 136 / 105 | 9/9 OK | L-OTHER | Release | **Release** | Thiếu `pp_id` và `score` trên mọi box, không phải lỗi hình học |
| lo3 | 174 / 174 | 12/12 OK | L-NONE | Release | **Release** | Cyclist ngược hướng 6/14 cặp (8 m, 135°), dưới ngưỡng 50% |
| lo4 | 162 / 162 | 9/9 OK | L-SIZE | Release | **Release** | Rộng trung vị Car từ 1,486 m lên 1,728 m |
| lo5 | 172 / 172 | 10/10 OK | L-NONE | Release | **Release** | Rộng trung vị Car 1,743 m, đáy cách nền +0,145 m, cùng mức các lô khác |
| lo6 | 180 / 180 | 10/10 OK | L-Z | Release | **Rework** | 39/54 Cyclist còn cao hơn chuẩn lớp ít nhất 0,30 m |

Hai quyết định đổi sau khóa (lo1, lo6) ghi trong [verdict_revised.json](../../ket-qua/verdict_revised.json). Bốn lô còn lại giữ theo [diagnosis.json](../../ket-qua/diagnosis.json).

## 2. Hai lỗi cả lô và phép sửa

### lo4: Car bị thu nhỏ (L-SIZE), đã sửa xong

Ở bản gốc, 135/135 Car hẹp hơn 1,70 m và không box nào nằm trong cả ba khoảng của Bảng 4.3. Năm lô kia có rộng trung vị 1,72–1,83 m. Cyclist cùng lô vẫn đúng cỡ, nên lỗi chỉ nằm ở lớp Car.

Nhóm nhân dài/rộng/cao với 1,15/1,16/1,18 và giữ đáy. Bản cuối có 70/127 Car (55,1%) nằm trong cả ba khoảng, ngang mức 54,6–71,1% của lo1, lo3, lo5 và lo6.

### lo6: box bị nâng khỏi mặt đường (L-Z), mới sửa Car

| Lớp ở lo6 | Đáy trừ nền, bản gốc | Đáy trừ nền, bản cuối | Cao hơn chuẩn lớp ≥ 0,30 m, bản cuối |
|---|---:|---:|---:|
| Car | +0,518 m (n=117) | +0,138 m (n=110) | 41/121 |
| Cyclist | +0,555 m (n=56) | **+0,546 m (n=51)** | **39/54** |
| Pedestrian | +0,873 m (n=5) | +0,873 m (n=5) | 3/5 |

Nhóm hạ 0,45 m cho 90 Car có đáy cao hơn nền trên 0,30 m và không hạ cả lớp, vì hạ hết sẽ làm box vốn sát đất bị chìm (`s01f43:p2` từ +0,159 m xuống −0,291 m).

Hai trung vị Car ở bảng trên tính trên hai tập box khác nhau. Vì vậy nhóm đo thêm trên cùng box, ghép bản xuất CVAT ngay trước khi hạ (job 73) với bản cuối (job 76). Có 85 Car đã hạ xuất hiện ở cả hai bản:

- Trung vị đáy trừ nền từ +0,588 m xuống +0,138 m.
- 85/85 box tiến gần mặt đất hơn, 67/85 nằm trong ±0,30 m.
- Không box nào chìm quá 0,30 m.

Phép sửa Car vì thế được giữ. Cyclist thì chưa được sửa: trung vị của lớp này ở lo2–lo5 chỉ +0,033 đến +0,213 m, còn ở lo6 là +0,546 m. Pedestrian của lo6 chỉ có 5 box nên nhóm không dùng làm căn cứ chính.

## 3. Script: cảnh báo đúng và nhầm

Script tạo 1.535 cờ trên 1.060 box gốc trong 50 m, và 1.168 cờ trên 904 box cuối. Số box cũng giảm 156 do xóa, nên mức giảm số cờ không phải tỷ lệ sửa đúng.

- **Có ích:** `L-SIZE` ở lo4 và `L-Z` ở lo6 đều lệch rõ so với năm lô còn lại.
- **Cảnh báo nhầm:** `L-XY` bật ở cả sáu lô. LiDAR chủ yếu quét mặt xe hướng về cảm biến, nên tâm đám điểm lệch tâm xe dù box đặt đúng. Trong 60 mẫu QC đều OK, 48 mẫu vẫn mang cờ, và E7 (lệch tâm) chiếm 41 trên 77 lượt mã.
- **Bỏ sót:** script không thấy vật thiếu box (E5), sai lớp (E4) và che khuất (E8).

Quy tắc và ngưỡng ở [script_note.md](../../ket-qua/script_note.md). Bảng lỗi theo lớp, khoảng cách và lô ở [model_defect_report.md](../../ket-qua/model_defect_report.md).

## 4. QC và ngân sách soi box

**QC.** Nhóm rút 60 mẫu bằng seed `42` từ bản cuối, trong bán kính 50 m, không trùng, mỗi lô ít nhất 9 mẫu. P1 (Cao Quang Linh) xác nhận cả 60 mẫu OK, không có lỗi mức `chinh` hoặc `nang`. Đây là kết quả QC cuối cùng, được cả nhóm thống nhất qua trao đổi trực tiếp và khớp với [qc.csv](../../ket-qua/qc.csv). Kết quả này thay cho các ghi chú QC viết trước đó trong báo cáo cá nhân, slide và `verdict_revised.json`, gồm cả bộ đối chiếu 24/60 mẫu E6 trong [báo cáo của P1](2202603050_CaoQuangLinh.md).

**Ngân sách.** [audit_log.csv](../../ket-qua/audit_log.csv) ghi 12/40 lượt mở box, mỗi lô 2 lượt, cùng 28 dòng kiểm bằng số không mở box. 12 lượt này được ghi tổng hợp sau khi P1 xác nhận, không ghi ngay lúc mở. Báo cáo của P1 nêu 38/40 lượt theo hồ sơ riêng. Hai nguồn chưa được đối chiếu từng lượt nên nhóm không cộng chúng.

## 5. Công sửa ở T1

Trên frame `s03f33` của Day 24, sửa pre-label tốn 3,6 đơn vị so với 5 đơn vị nếu vẽ mới 5 box, tiết kiệm 28%. Số này thuộc lần đo ở T1. Bản xuất hiện tại của job 74 còn 4 box nên không áp dụng 28% cho bản đó. Chi tiết ở [prelabel_report.md](../../ket-qua/prelabel_report.md).

## 6. Phản biện

Nhóm tự phản biện nội bộ bằng bốn câu hỏi dưới đây.

**QC lo6 đạt 10/10, vì sao vẫn Rework?** Mẫu QC của lo6 chỉ có 3 Cyclist. Hai trong ba box có đáy cao hơn nền +0,546 m (`s01f56:p28`) và +0,664 m (`s05f41:p4`). Trên toàn lớp, 39/54 Cyclist (72%) lệch cùng chiều ít nhất 0,30 m, và lo6 là lô duy nhất còn cảnh báo `L-Z` trong [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json). Theo luật trong README, lô còn cảnh báo trên một lớp đủ box và lệch hơn hẳn lô khác thì chọn Rework.

**Vì sao lo1 đổi từ Hold sang Release?** Nhóm từng giữ Hold vì đã xóa 108/220 box mà thiếu truy vết. Ba box xóa được đối chiếu trong báo cáo P1 đều là box ma trên cây, bụi. Phần còn lại đạt QC 10/10, và tỷ lệ Car hẹp ngang các lô khác nên đây là sai lệch chung của model. Nhóm chấp nhận một rủi ro: 105 box xóa còn lại chưa được kiểm, trong khi Cyclist trong 50 m giảm từ 69 xuống 6.

**Làm sao biết phép hạ Car không làm hỏng box đúng?** Trên 85 Car ghép được trước và sau, không box nào xa mặt đất hơn và không box nào chìm quá 0,30 m. Nếu hạ cả lớp, `s01f43:p2` sẽ chìm 0,291 m.

**Nhóm đã bỏ sót gì?** Báo cáo script trước sửa đã ghi Cyclist lo6 cao hơn nền +0,555 m, nhưng nhóm chỉ ưu tiên và sửa Car. Đến mốc khóa, quyết định Release của lo6 cũng chỉ dẫn số của Car. Từ lần sau, nhóm đọc chỉ số của mọi lớp trước khi chốt phạm vi sửa.

## 7. Việc cần làm tiếp

1. **lo6:** kiểm từng Cyclist có đáy cao hơn nền trên 0,30 m, hạ theo cùng cách đã làm với Car rồi xác minh trên ít nhất hai box ở hai frame. Xem riêng 5 Pedestrian.
2. **lo1:** lấy lại danh sách box gốc và kiểm các Cyclist đã xóa để tìm vật thật bị mất.
3. **Đội model:** xử lý ba phiếu đang mở: [TK-1](../../ket-qua/tickets/TK-1.md) (kích thước Car), [TK-2](../../ket-qua/tickets/TK-2.md) (độ cao), [TK-3](../../ket-qua/tickets/TK-3.md) (thiếu `pp_id` và `score`).

Nguyên nhân gốc trong báo cáo là giả thuyết của nhóm từ số liệu, cần đội model kiểm lại ở bước xuất nhãn và chuyển đổi tọa độ.

## Nguồn

[Kế hoạch kiểm định](../../ket-qua/audit_plan.md) · [Báo cáo trước sửa](../../ket-qua/batch_report.json) · [Báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json) · [Nhật ký sửa](../../ket-qua/fix_log.csv) · [Quyết định ở mốc khóa](../../ket-qua/decision.md) · [Đối soát bản xuất CVAT](../../ket-qua/export_reconciliation.md) · [Slide](../../ket-qua/present.pdf)
