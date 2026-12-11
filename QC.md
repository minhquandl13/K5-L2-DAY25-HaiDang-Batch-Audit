# Bàn giao QC · Nhóm 42 · task local đã tái tạo

Nguồn nhãn: sáu JSON cuối tại commit 8a66580. Mẫu seed chuỗi 42 không đổi. CVAT local 2.84.0 có task/job 47–52; các link cũ 63–71 thuộc máy bàn giao khác.

**Trạng thái:** P1 đã xác nhận cả 60 mẫu QC đều OK, sử dụng máy của P3 do sự cố kỹ thuật, theo thông tin user cung cấp. Reviewer ghi P1; thông tin máy P3 nằm trong note. Giữ nguyên năm cột đầu và lot_sha256.

```powershell
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
```

Lệnh summary kiểm mẫu trên sáu JSON cuối. Gate lock còn cần prelabel.json gốc để đối chiếu frame, hiện chưa có. Ảnh/LiDAR/ZIP giữ local.

| Lô | Frame | Box nguồn | Lớp | pp_id | Mở trên CVAT local |
|---|---|---|---|---|---|
| lo1 | s01f29 | p8 | Car | 501 | [shape 5350](http://localhost:8080/tasks/47/jobs/47?frame=0&type=shape&serverID=5350) |
| lo1 | s01f29 | p13 | Car | 257 | [shape 5355](http://localhost:8080/tasks/47/jobs/47?frame=0&type=shape&serverID=5355) |
| lo1 | s01f29 | p14 | Car | 458 | [shape 5356](http://localhost:8080/tasks/47/jobs/47?frame=0&type=shape&serverID=5356) |
| lo1 | s03f21 | p7 | Car | 91 | [shape 5379](http://localhost:8080/tasks/47/jobs/47?frame=2&type=shape&serverID=5379) |
| lo1 | s03f21 | p22 | Car | 565 | [shape 5394](http://localhost:8080/tasks/47/jobs/47?frame=2&type=shape&serverID=5394) |
| lo1 | s03f49 | p3 | Cyclist | 823 | [shape 5402](http://localhost:8080/tasks/47/jobs/47?frame=3&type=shape&serverID=5402) |
| lo1 | s03f49 | p5 | Car | 291 | [shape 5404](http://localhost:8080/tasks/47/jobs/47?frame=3&type=shape&serverID=5404) |
| lo1 | s03f49 | p22 | Car | 817 | [shape 5421](http://localhost:8080/tasks/47/jobs/47?frame=3&type=shape&serverID=5421) |
| lo1 | s04f15 | p3 | Car | 391 | [shape 5424](http://localhost:8080/tasks/47/jobs/47?frame=4&type=shape&serverID=5424) |
| lo1 | s04f15 | p4 | Car | 679 | [shape 5425](http://localhost:8080/tasks/47/jobs/47?frame=4&type=shape&serverID=5425) |
| lo2 | s01f05 | p22 | Car |  | [shape 5476](http://localhost:8080/tasks/48/jobs/48?frame=0&type=shape&serverID=5476) |
| lo2 | s01f44 | p7 | Car |  | [shape 5483](http://localhost:8080/tasks/48/jobs/48?frame=1&type=shape&serverID=5483) |
| lo2 | s01f44 | p8 | Car |  | [shape 5484](http://localhost:8080/tasks/48/jobs/48?frame=1&type=shape&serverID=5484) |
| lo2 | s01f44 | p16 | Cyclist |  | [shape 5492](http://localhost:8080/tasks/48/jobs/48?frame=1&type=shape&serverID=5492) |
| lo2 | s01f44 | p23 | Cyclist |  | [shape 5499](http://localhost:8080/tasks/48/jobs/48?frame=1&type=shape&serverID=5499) |
| lo2 | s01f44 | p24 | Car |  | [shape 5500](http://localhost:8080/tasks/48/jobs/48?frame=1&type=shape&serverID=5500) |
| lo2 | s02f22 | p17 | Car |  | [shape 5524](http://localhost:8080/tasks/48/jobs/48?frame=2&type=shape&serverID=5524) |
| lo2 | s02f22 | p18 | Pedestrian |  | [shape 5525](http://localhost:8080/tasks/48/jobs/48?frame=2&type=shape&serverID=5525) |
| lo2 | s04f12 | p17 | Truck |  | [shape 5553](http://localhost:8080/tasks/48/jobs/48?frame=4&type=shape&serverID=5553) |
| lo3 | s01f33 | p9 | Cyclist | 809 | [shape 5599](http://localhost:8080/tasks/49/jobs/49?frame=0&type=shape&serverID=5599) |
| lo3 | s01f33 | p11 | Car | 820 | [shape 5601](http://localhost:8080/tasks/49/jobs/49?frame=0&type=shape&serverID=5601) |
| lo3 | s03f14 | p5 | Car | 165 | [shape 5618](http://localhost:8080/tasks/49/jobs/49?frame=1&type=shape&serverID=5618) |
| lo3 | s03f45 | p19 | Car | 203 | [shape 5657](http://localhost:8080/tasks/49/jobs/49?frame=2&type=shape&serverID=5657) |
| lo3 | s03f45 | p35 | Car | 250 | [shape 5673](http://localhost:8080/tasks/49/jobs/49?frame=2&type=shape&serverID=5673) |
| lo3 | s03f45 | p36 | Car | 456 | [shape 5674](http://localhost:8080/tasks/49/jobs/49?frame=2&type=shape&serverID=5674) |
| lo3 | s05f12 | p2 | Pedestrian | 299 | [shape 5699](http://localhost:8080/tasks/49/jobs/49?frame=4&type=shape&serverID=5699) |
| lo3 | s05f24 | p4 | Car | 915 | [shape 5734](http://localhost:8080/tasks/49/jobs/49?frame=5&type=shape&serverID=5734) |
| lo3 | s05f24 | p13 | Pedestrian | 319 | [shape 5743](http://localhost:8080/tasks/49/jobs/49?frame=5&type=shape&serverID=5743) |
| lo3 | s05f24 | p22 | Car | 461 | [shape 5752](http://localhost:8080/tasks/49/jobs/49?frame=5&type=shape&serverID=5752) |
| lo3 | s05f24 | p27 | Car | 434 | [shape 5757](http://localhost:8080/tasks/49/jobs/49?frame=5&type=shape&serverID=5757) |
| lo3 | s05f24 | p32 | Car | 62 | [shape 5762](http://localhost:8080/tasks/49/jobs/49?frame=5&type=shape&serverID=5762) |
| lo4 | s02f06 | p5 | Cyclist | 172 | [shape 5769](http://localhost:8080/tasks/50/jobs/50?frame=0&type=shape&serverID=5769) |
| lo4 | s02f06 | p14 | Car | 185 | [shape 5778](http://localhost:8080/tasks/50/jobs/50?frame=0&type=shape&serverID=5778) |
| lo4 | s02f27 | p11 | Car | 452 | [shape 5800](http://localhost:8080/tasks/50/jobs/50?frame=1&type=shape&serverID=5800) |
| lo4 | s02f27 | p19 | Car | 959 | [shape 5808](http://localhost:8080/tasks/50/jobs/50?frame=1&type=shape&serverID=5808) |
| lo4 | s03f52 | p4 | Car | 702 | [shape 5820](http://localhost:8080/tasks/50/jobs/50?frame=2&type=shape&serverID=5820) |
| lo4 | s03f52 | p31 | Car | 638 | [shape 5847](http://localhost:8080/tasks/50/jobs/50?frame=2&type=shape&serverID=5847) |
| lo4 | s04f27 | p12 | Car | 939 | [shape 5897](http://localhost:8080/tasks/50/jobs/50?frame=4&type=shape&serverID=5897) |
| lo4 | s05f09 | p11 | Car | 377 | [shape 5913](http://localhost:8080/tasks/50/jobs/50?frame=5&type=shape&serverID=5913) |
| lo4 | s05f09 | p23 | Car | 330 | [shape 5925](http://localhost:8080/tasks/50/jobs/50?frame=5&type=shape&serverID=5925) |
| lo5 | s01f18 | p4 | Cyclist | 531 | [shape 5930](http://localhost:8080/tasks/51/jobs/51?frame=0&type=shape&serverID=5930) |
| lo5 | s01f40 | p2 | Car | 486 | [shape 5949](http://localhost:8080/tasks/51/jobs/51?frame=1&type=shape&serverID=5949) |
| lo5 | s01f40 | p17 | Car | 444 | [shape 5964](http://localhost:8080/tasks/51/jobs/51?frame=1&type=shape&serverID=5964) |
| lo5 | s01f40 | p29 | Pedestrian | 634 | [shape 5976](http://localhost:8080/tasks/51/jobs/51?frame=1&type=shape&serverID=5976) |
| lo5 | s02f33 | p20 | Car | 990 | [shape 6005](http://localhost:8080/tasks/51/jobs/51?frame=2&type=shape&serverID=6005) |
| lo5 | s02f33 | p24 | Car | 181 | [shape 6009](http://localhost:8080/tasks/51/jobs/51?frame=2&type=shape&serverID=6009) |
| lo5 | s04f58 | p2 | Cyclist | 294 | [shape 6044](http://localhost:8080/tasks/51/jobs/51?frame=4&type=shape&serverID=6044) |
| lo5 | s04f58 | p6 | Cyclist | 290 | [shape 6048](http://localhost:8080/tasks/51/jobs/51?frame=4&type=shape&serverID=6048) |
| lo5 | s05f19 | p9 | Car | 405 | [shape 6073](http://localhost:8080/tasks/51/jobs/51?frame=5&type=shape&serverID=6073) |
| lo5 | s05f19 | p28 | Car | 58 | [shape 6092](http://localhost:8080/tasks/51/jobs/51?frame=5&type=shape&serverID=6092) |
| lo6 | s01f43 | p2 | Car | 321 | [shape 6100](http://localhost:8080/tasks/52/jobs/52?frame=0&type=shape&serverID=6100) |
| lo6 | s01f56 | p22 | Cyclist | 688 | [shape 6146](http://localhost:8080/tasks/52/jobs/52?frame=1&type=shape&serverID=6146) |
| lo6 | s01f56 | p28 | Cyclist | 465 | [shape 6152](http://localhost:8080/tasks/52/jobs/52?frame=1&type=shape&serverID=6152) |
| lo6 | s01f56 | p30 | Car | 4 | [shape 6154](http://localhost:8080/tasks/52/jobs/52?frame=1&type=shape&serverID=6154) |
| lo6 | s01f56 | p35 | Car | 986 | [shape 6159](http://localhost:8080/tasks/52/jobs/52?frame=1&type=shape&serverID=6159) |
| lo6 | s02f34 | p13 | Car | 941 | [shape 6175](http://localhost:8080/tasks/52/jobs/52?frame=2&type=shape&serverID=6175) |
| lo6 | s03f57 | p7 | Car | 784 | [shape 6199](http://localhost:8080/tasks/52/jobs/52?frame=3&type=shape&serverID=6199) |
| lo6 | s05f41 | p4 | Cyclist | 864 | [shape 6255](http://localhost:8080/tasks/52/jobs/52?frame=5&type=shape&serverID=6255) |
| lo6 | s05f41 | p7 | Car | 500 | [shape 6258](http://localhost:8080/tasks/52/jobs/52?frame=5&type=shape&serverID=6258) |
| lo6 | s05f41 | p24 | Car | 550 | [shape 6275](http://localhost:8080/tasks/52/jobs/52?frame=5&type=shape&serverID=6275) |

Xác nhận người xem: Reviewer P1; sử dụng máy của P3 do sự cố kỹ thuật. Nguồn: user cung cấp. Thông tin máy không thay đổi mã vai của người xem.
