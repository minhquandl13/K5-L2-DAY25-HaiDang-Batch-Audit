# Checklist lab Day 25 — Kiểm định 6 lô pre-label 3D

**Mục tiêu:** Với mỗi lô từ `lo1` đến `lo6`, xác định lỗi nào lặp trên nhiều box của cùng một class, sửa nếu có đủ bằng chứng và quyết định **Release / Hold / Rework** cho phiên bản cuối. Mỗi kết luận cần số đo và ví dụ để người khác kiểm lại.

**Ba mốc Git:** push kế hoạch **trước 15:00**, push tag `lock-d25` **lúc 17:25**, push tag `submit-d25` **sau phản biện**. Các giờ dưới đây theo ca 14:00–18:00 của đề.

## Chuẩn bị · đến 14:10

- [x] Cả nhóm dùng một fork public. [TEAM.md](TEAM.md) đã ghi `Nhom42`, 5 thành viên với MSSV và mã vai. Máy này giữ đủ 6 lô và 6 task CVAT gốc `D25-NHOM42-lo1` đến `lo6` (ID 63–68).
- [x] Đã tạo `.venv`, cài `requirements.txt`, chạy `python check_setup.py`, bật CVAT tại `http://localhost:8080` và tải `d25-lots.enc` đúng dung lượng 163.952.712 byte.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
```

- [x] `data/lo1` đến `data/lo6` đã có và vượt qua kiểm tra dữ liệu. Đã tạo 6 task, nạp và đọc lại đủ 1.092 cuboid. Kiểm tra `--cvat-url` còn báo lỗi phiên bản vì CVAT hiện là 2.74.1, thấp hơn mức 2.83.x mà bài lab yêu cầu.

```powershell
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --cvat-url http://localhost:8080
python scripts/prelabel.py create --group MA_NHOM --lot 1 --lot 2 --host http://localhost:8080 --user TAI_KHOAN
```

- [x] Đã tạo thư mục `local/` cho bản nháp và `ket-qua/tickets/` cho phiếu lỗi. Dùng mẫu trong [templates/](templates/) khi đến từng chặng. Các tên tệp đầu ra dưới đây mặc định nằm trong `ket-qua/`, trừ khi ghi rõ đường dẫn khác.

## T1 · 14:10–14:40 · Đo công sửa trên một frame Day 24

- [x] Đã đối chiếu SHA-256 của cả 5 CSV `r2_L1_K2.csv` đến `r2_L5_K2.csv` với `v1_freeze_manifest.json` của Day 24. Đã dùng L1, frame s03f33.

- [x] Đã chọn s03f33 từ bản v1 L1 của nhóm. Tạo pre-label bằng môi trường Day 14, đưa vào một task 3D riêng. Thiếu dữ liệu hoặc model thì xin frame có sẵn từ Coach.
- [x] Trong CVAT, xử lý 10 box đầu theo `pp_id` (giữ, sửa, xóa), ghi vật bị bỏ sót rồi lưu và xuất job. Chạy `prelabel.py cost` cho ba cặp: gốc với bản vừa sửa, gốc với v1, bản vừa sửa với v1. Chạy thêm `checks.py` của Day 24 trên CSV pre-label.
- [x] Điền **`prelabel_report.md`** với số giữ/sửa/xóa/thêm, công sửa và ví dụ frame/box. Công sửa = 0,3 × số xóa + số thêm + 0,5 × số sửa. [Lệnh tạo, xuất và so sánh từng bản](ngay-25/lab-25.md#t1--đo-mốc-đối-chiếu-14101440)

Kết quả tại [báo cáo T1](ket-qua/prelabel_report.md) và [job 74](http://localhost:8080/tasks/69/jobs/74). Công sửa 3,6 đơn vị, tiết kiệm 28% trên frame đã đo.

## T2 · 14:40–15:00 · Chốt cách dùng 40 lượt soi

- [x] Trên máy chung chạy `python check_setup.py --data data --counts`. Ở bước lập kế hoạch chỉ xem số box theo class và danh sách frame.
- [x] Điền **`audit_plan.md`** với giả thuyết có thể bác bỏ, chỉ số, cách chọn box, điều kiện dừng và bảng chia tổng cộng 40 lượt cho 6 lô. Tính cả box thuộc 6 lô đã mở ở T1 và dành lượt xác minh sau sửa. Chạy script và QC riêng ở T6 không tốn lượt.
- [x] Chạy từng lệnh dưới đây và kiểm tra kế hoạch đã xuất hiện trên GitHub trước 15:00. Nếu đổi kế hoạch sau mốc này, thêm giờ, nội dung và lý do vào cuối bản gốc.

```powershell
python -m labkit --checkpoint plan
git add ket-qua/audit_plan.md
git commit -m "Lock Day 25 audit plan"
git push
```

Đã kiểm tra mốc plan và xác nhận commit [c2d1ec5](https://github.com/minhquandl13/K5-L2-DAY25-HaiDang-Batch-Audit/commit/c2d1ec59077424033e159aa37f9bf722684a72cc) trên nhánh main trước 15:00 ngày 11/12/2026 (giờ Việt Nam).

## T3 · 15:00–15:50 · Tìm lô đáng nghi bằng số liệu

- [x] Bổ sung hàm `batch_rule_*` trong [src/batch_checks.py](src/batch_checks.py). Theo từng class và lô, đo kích thước so với Bảng 4.3, độ cao đáy so với mặt đất, độ lệch tâm so với điểm LiDAR, hướng Cyclist so với Car gần nhất, và tỉ lệ cảnh báo theo mã E. Đối chiếu cùng class giữa các lô.
- [x] Chạy lệnh dưới và kiểm tra báo cáo có đủ 6 lô. Điền **`script_note.md`** với quy tắc, chỗ có thể bỏ sót và cảnh báo nhầm. Nếu nghi ngược hướng Cyclist, xác nhận trên camera ít nhất 2 lần ở T4.

```powershell
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python -m labkit --checkpoint script
```

Đã đạt checkpoint script. Báo cáo đủ 6 lô, 1.060 box trong 50 m và 1.535 cờ. Ưu tiên kiểm tra Car của lo4 về kích thước và lo6 về độ cao ở T4. [Ghi chú T3](ket-qua/script_note.md).

## T4 · 15:50–16:45 · Soi, sửa và kiểm lại

- [x] Đã tạo [job lo4 sau sửa](http://localhost:8080/tasks/70/jobs/75) và [job lo6 sau sửa](http://localhost:8080/tasks/71/jobs/76). Đọc lại từ CVAT, frame, lớp và hình học khớp tệp JSON ở cả 170 và 192 cuboid. [Danh sách soi trực tiếp](local/t4_cvat.md) có 24 liên kết vòng 2 và 12 liên kết vòng 3 kèm mã vai. Đây là danh sách phân công; số lượt đã soi lấy từ nhật ký thực tế.

**Cập nhật sau khi thử sửa.** Đã đối chiếu 24 shape qua API CVAT, lưu hai bản JSON đã sửa và kiểm tra số đo thêm 4 box khác. Lo4 chỉnh kích thước 135 Car. Lo6 chỉ hạ 90 Car có đáy cao hơn nền trên 0,30 m. Tệp `fix_log.csv` ghi phép sửa và các box kiểm lại. Báo cáo sau sửa đủ sáu lô; checkpoint `audit` đạt kiểm tra cấu trúc. Nhật ký có 28 dòng kiểm bằng số, 0 lượt xem trực quan và còn 40 lượt. Chưa ghi nhận đổi người hay xác minh độc lập.

Đã đo 24 box trong danh sách vòng 2, thử hai phép sửa Car ở lo4 và lo6, rồi đo thêm hai box ở hai frame khác nhau cho mỗi bản thử. Bảng `local/t4_trial/so_do.csv` lưu số đo tự động. Ở lo6, hạ 0,45 m đưa khoảng cách đáy–đất của `s01f56:p3` từ +0,454 xuống +0,004 m nhưng làm `s01f43:p2` từ +0,159 xuống −0,291 m. Hai bản thử và báo cáo sáu lô nằm trong `local/t4_trial/` để nhóm kiểm tra trước khi áp dụng. Nhật ký thực tế hiện có 0 lượt mở. Chưa xác nhận bàn giao hoặc nghiệm thu sửa lô.

- [x] Đã rút 24 box vòng 2 (4 mỗi lô), ghi frame, box và phân công vòng 2–3 trong `local/t4_queue.csv`. Đã tạo hai nhật ký từ mẫu. Đang chờ kết quả soi thực tế của người giữ từng lô. Còn 12 lượt xác minh và 4 lượt dự phòng theo kế hoạch.

- [ ] Đổi người giữ lô qua ba vòng: đọc báo cáo → mở box và sửa → xác minh. Mỗi lần mở, kể cả mở lại, ghi một dòng **`audit_log.csv`** với `opened=Y`, mã vai, lô, frame, box và kết quả. Tổng cả nhóm tối đa 40 lượt.
- [ ] Người giữ lô xác nhận lỗi nghi lặp trên CVAT, mở thêm tối đa 3 box khi cần và ghi từng lượt vào nhật ký.
- [x] Đã chọn phép sửa theo số đo, thu hẹp phạm vi lo6 sau thử nghiệm, lưu `lo4_fixed.json`, `lo6_fixed.json` và ghi tham số, số box, số đo trước/sau cùng bốn box kiểm lại vào `ket-qua/fix_log.csv`.
- [ ] Người nhận vòng 3 xem trực tiếp ít nhất 2 box khác trên mỗi lô đã sửa, ghi kết quả, hoàn tác nếu xác minh cho thấy phép sửa làm xấu đi.
- [x] Đã chạy đủ ba lệnh dưới trên bản cuối. Báo cáo đủ 6 lô, 1.405 cờ; nhật ký có 0 lượt mở trực quan, còn 40 lượt; checkpoint đạt kiểm tra cấu trúc.

```powershell
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
python scripts/audit_report.py ket-qua/audit_log.csv
python -m labkit --checkpoint audit
```

## T5 · 16:45–17:10 · Viết phiếu cho đội model

- [x] Điền **`model_defect_report.md`** với bảng số liệu theo class × khoảng cách × lô, nguyên nhân gốc và đối chiếu ít nhất 2 điểm yếu của nhóm ở Day 24.
- [x] Viết ít nhất **3 phiếu** theo [mẫu ticket](templates/ticket.md), lưu thành `tickets/TK-1.md`, `TK-2.md`, … Mỗi phiếu mô tả một vấn đề, có số liệu và frame/box để mở lại.

[Báo cáo T5](ket-qua/model_defect_report.md) và ba phiếu TK-1, TK-2, TK-3 đã hoàn thành. Bảng phân tầng bao phủ 1.060 box, trong đó 918 box có cờ trước sửa.

## T6 · 17:10–17:25 · QC bản cuối và khóa bài

- [x] Hồ sơ T1–T6 hiện tại gồm `TEAM.md`, `src/batch_checks.py`, thư mục `ket-qua/` và checklist này được tập hợp trên nhánh `qc-handoff-42` để nhóm tiếp tục chấm. Quyết định sáu lô đang ở trạng thái tạm.

- [x] Đã bàn giao phiếu 60 box, sáu JSON cuối và liên kết CVAT trên [nhánh qc-handoff-42](https://github.com/minhquandl13/K5-L2-DAY25-HaiDang-Batch-Audit/blob/qc-handoff-42/QC.md), commit `3272671`. Chờ phiếu đã chấm để cập nhật quyết định và khóa.

- [x] Rút mẫu trên máy chung bằng seed `42`. Đã tái tạo đúng 60 box khác nhau trong 50 m và đối chiếu hash của sáu bản cuối. Số mẫu lo1–lo6 lần lượt là 10, 9, 12, 9, 10, 10. [Liên kết từng box trên CVAT](local/t6_cvat.md).
- [x] Kiểm tra điều kiện thiếu mẫu. Cả sáu lô đều đủ ít nhất 8 box, không cần bù mẫu hay ghi `qc_shortfall`.
- [ ] Xem 60 box trên CVAT và ghi người xem, kết luận, mức lỗi nếu có vào [qc.csv](ket-qua/qc.csv). Hiện đã có số đo cho 60 dòng; summary ghi nhận 0 lượt chấm.
- [x] Ghi seed, số mẫu, lý do tạm Hold và tên bản cuối của sáu lô vào [decision.md](ket-qua/decision.md) và [diagnosis.json](ket-qua/diagnosis.json).
- [ ] Chốt quyết định từng lô sau khi có kết quả QC.
- [x] Đã stage hồ sơ, kiểm danh sách tệp và chạy checkpoint lock. Checkpoint còn thiếu kết quả chấm trực quan.
- [ ] Lúc 17:25, stage lại các tệp đã cập nhật, chạy checkpoint lock. Khi đạt, commit, tạo tag `lock-d25` và push.

## T7–T8 · 17:25–18:00 · Phản biện và nộp

- [ ] Làm **`present.pdf`** đúng 5 slide: (1) lô hỏng và số liệu, (2) ngân sách đã dùng, (3) cảnh báo đúng/nhầm, (4) quyết định, nguyên nhân, “điều tôi bỏ sót” sau công bố và số liệu để giữ/đổi quyết định, (5) bài học về việc tin model. Slide dùng bảng, biểu đồ hoặc sơ đồ.
- [ ] Trình bày 3 phút, chất vấn 4 phút. Chuẩn bị tối đa 4 câu hỏi, ít nhất 2 câu dẫn số từ nhật ký, báo cáo script hoặc QC. Nếu đổi quyết định, tạo `verdict_revised.json` kèm bằng chứng và `root_cause` cho Hold/Rework. Giữ nguyên các tệp tại mốc khóa.
- [ ] Hoàn thành [báo cáo nhóm](report/team/group_report.md). Mỗi người viết `report/team/<MSSV>_<HoTen>.md`, ghi phần việc và trả lời đủ [3 câu exit ticket](ngay-25/phieu-ca-nhan.md).
- [ ] Kiểm tra nội dung stage trước khi push lên fork public. Dữ liệu VF, pre-label gốc, nhãn chuẩn, ảnh chụp CVAT và mật khẩu chỉ lưu ở máy. Mỗi tag đặt đúng một lần.

```powershell
git add ket-qua report/team
git diff --cached --name-only
python -m labkit --checkpoint submit
git commit -m "Submit Day 25"
git tag submit-d25
git push --atomic origin HEAD refs/tags/submit-d25
```

- [ ] **Từng thành viên** tự nộp URL fork public trên LMS. Với ca chiều, hạn mặc định **11:59 GMT+7 ngày hôm sau**, trừ khi Coach thông báo khác. [Quy định nộp bài](SUBMISSION.md)


## Cập nhật sau xác nhận OK của đồng đội

Các mục phía trên là checklist/lịch sử bàn giao. Trạng thái hiện tại và phần còn thiếu lấy tại [completion_status.md](ket-qua/completion_status.md).

- [x] Tái tạo sáu task/job local 47–52, 936 box, 36 frame, bảy camera/frame; đọc lại khớp nhãn nguồn.
- [x] Tính lại số bản cuối: 904 box trong 50 m, 1.168 cờ trên 775 box, khớp báo cáo sau sửa.
- [x] Bổ sung 12 lượt T4 theo xác nhận của đồng đội do user cung cấp và các số lượng xóa, giữ rõ phần thiếu truy vết/đổi người.
- [x] Điền 60 QC OK **theo xác nhận của đồng đội do user cung cấp**, level trống, seed và hash không đổi.
- [x] Cập nhật decision/diagnosis: lo1 Hold, lo2–lo6 Release có điều kiện theo xác nhận của đồng đội.
- [x] Chuẩn bị present.pdf đúng năm slide và bốn câu phản biện dẫn số.
- [x] Soạn báo cáo nhóm và năm bản cá nhân có ba câu exit ticket, ghi rõ chủ báo cáo chưa xác nhận đóng góp riêng.
- [ ] Nhận pre-label gốc, truy vết xóa và chạy gate lock với nguồn thật.
- [ ] Nhận đáp án T7, thực hiện phản biện T8 và cập nhật phần sau công bố.
- [ ] Xác nhận báo cáo cá nhân; tạo/push hai tag theo đúng thứ tự khi đủ điều kiện.
- [ ] Từng người tự nộp LMS.

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.

## Mốc hoàn thiện với nguồn RAR từ user

Đã có CSV/frame list task nguồn để đối chiếu gate qua --data local/cvat_source_reference; metadata ghi rõ snapshot sau chỉnh sửa, không phải detector nguyên gốc. QC P1 giữ 60/60 OK; đối soát 936 box cuối khớp bản xuất và 48/60 mẫu có cờ script. T8 dùng tự phản biện nội bộ theo yêu cầu user, T7 chưa có đáp án Coach. Trạng thái chính xác và lệnh gate ở ket-qua/completion_status.md; mốc Git lấy từ hai tag được tạo theo thời gian thật.
