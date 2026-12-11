# TEAM · Day 25

- **Mã nhóm:** Nhom42
- **Lớp:** L2A ca sáng

Mỗi thành viên có một mã vai `P1` … `P5`; sử dụng đúng mã này trong tất cả nhật ký.

T4 có 3 vòng. Sau mỗi vòng, các lô được chuyển sang người tiếp theo, vì vậy mỗi lô sẽ được xử lý qua 3 người.

`lo1` … `lo6` là 6 lô dữ liệu.

## Thành viên

Cột MSSV dùng mã số tạm cho công cụ kiểm tra, bằng cách bỏ chữ A. MSSV chính thức theo thứ tự P1 đến P5 là 2A202603050, 2A202603166, 2A202603171, 2A202603190, 2A202603199.

| MSSV | Họ và tên | Mã vai | Phần việc |
|---|---|---|---|
| 2202603050 | Cao Quang Linh | P1 | Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc |
| 2202603166 | Đặng Quốc Thái | P2 | Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi |
| 2202603171 | Đặng Minh Quân | P3 | Phụ trách script: `batch_checks.py`, `fix_lot.py` |
| 2202603190 | Nguyễn Hải Đăng | P4 | Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` |
| 2202603199 | Nguyễn Tuấn Hưng | P5 | Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide |

## Chia vòng

### Nhóm 3 người

| Vòng | P1 | P2 | P3 |
|---|---|---|---|
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

### Nhóm 4 người

| Vòng | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

### Nhóm 5 người

| Vòng | P1 | P2 | P3 | P4 | P5 |
|---|---|---|---|---|---|
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 | |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

## Phân công vai trò

| Vai trò | Thành viên |
|---|---|
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 - 2A202603050 - Cao Quang Linh |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P3 - 2A202603171 - Đặng Minh Quân |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P2 - 2A202603166 - Đặng Quốc Thái |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 - 2A202603190 - Nguyễn Hải Đăng |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 - 2A202603199 - Nguyễn Tuấn Hưng |

## Quy định thực hiện

- Làm lô nào thì ngồi máy và giữ task của lô đó.
- Máy chung phải giữ đủ 6 lô (xem `RULES.md`).
- Mỗi người ghi lại một quyết định đã thay đổi sau khi mở box.
- Các quyết định này được đưa vào slide 4.