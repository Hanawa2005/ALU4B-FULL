# RUN REPORT – RR_T14

- Task ID: T14
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sat Nov 28 23:38:40 +07 2026 – Sat Nov 28 23:42:56 +07 2026
- Commit git: `02aa302ce7559d68e73b46b4806cd5190073b3bc` (`T14: schematic symbol cell_xor2 va mo phong bang chan tri`, 15 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T13 | PASS` + Task Card `T14` vào `INBOX.md`, gắn tag `pass-T13` trên commit `180874509529b50709abea3b26e635d4d36a14b1`.
2. Tạo schematic phân cấp 4-NAND2 `schematic/cell/cell_xor2.sch` ghép 4 instance `cell/cell_nand2.sym` (`X1: n1=NAND(A,B)`, `X2: n2=NAND(A,n1)`, `X3: n3=NAND(B,n1)`, `X4: Y=NAND(n2,n3)`) với 5 chân ngoài `A, B, Y, VDD, GND` và symbol `schematic/cell/cell_xor2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 5 chân `A, B, Y, VDD, GND`).
   - Lượt xuất đầu (`logs/T14_cell_xor2.log` L1–52) phát hiện dây ngắn có nhãn `{ lab=GND}`/`{ lab=VDD}` nhưng không chạm vật lý rail bị Xschem đặt thành `net2`/`net1` trên `X2`/`X3`; đã sửa `cell_xor2.sch` để nối dây vật lý toàn bộ chân `VDD` và `GND` của `X1–X4` vào đúng rail `VDD`/`GND`.
3. Xuất lại 2 netlist chuẩn từ Xschem (`logs/T14_cell_xor2.log` L53–103):
   - Pre-layout: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_xor2.spice schematic/cell/cell_xor2.sch'` → `EXIT_CODE: 0` (`1161` B).
   - LVS: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_xor2_sch.spice schematic/cell/cell_xor2.sch'` → `EXIT_CODE: 0` (`749` B).
4. Tạo testbench `sim/tb/tb_xor2.spice` (`.include "../pre_layout/cell_xor2.spice"`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `X1 A B Y VDD 0 cell_xor2`, `Cload Y 0 10f`, chuỗi `(A,B) = 00 → 01 → 11 → 10 → 00` giữ `20 ns`/vector, `tr=tf=100 ps`, `.tran 10p 100n`, `.meas tran`, `wrdata sim/pre_layout/tb_xor2_wave.dat v(A) v(B) v(Y)`).
5. Chạy mô phỏng Ngspice (`logs/T14_cell_xor2.log` L104–156):
   `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice'` → `EXIT_CODE: 0`.
6. Viết `reports/RR_T14.md`, cập nhật `TASKS.md` (`T13 → [x]`, `T14 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/cell/cell_xor2.sch` |
| Tạo | `schematic/cell/cell_xor2.sym` |
| Tạo | `sim/pre_layout/cell_xor2.spice` (`1161` B) |
| Tạo | `verification/lvs/cell_xor2_sch.spice` (`749` B) |
| Tạo | `sim/tb/tb_xor2.spice` |
| Tạo | `sim/pre_layout/tb_xor2_wave.dat` (`652145` B, `10033` dòng) |
| Tạo | `logs/T14_cell_xor2.log` (`156`+ dòng) |
| Tạo | `logs/T14_ngspice.log` (`26` dòng) |
| Tạo | `reports/RR_T14.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_xor2.spice` (`logs/T14_cell_xor2.log` L57–80):
```spice
** sch_path: /foss/designs/schematic/cell/cell_xor2.sch
.subckt cell_xor2 A B Y VDD GND
*.PININFO VDD:B A:I B:I Y:O GND:B
X1 A B net1 VDD GND cell_nand2
X2 A net1 net2 VDD GND cell_nand2
X3 net1 B net3 VDD GND cell_nand2
X4 net2 net3 Y VDD GND cell_nand2
.ends

* expanding   symbol:  cell/cell_nand2.sym # of pins=5
** sym_path: /foss/designs/schematic/cell/cell_nand2.sym
** sch_path: /foss/designs/schematic/cell/cell_nand2.sch
.subckt cell_nand2 A B Y VDD GND
*.PININFO VDD:B A:I B:I Y:O GND:B
XMp1 Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMp2 Y B VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn1 Y A net1 GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XMn2 net1 B GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends
```

Nội dung nguyên văn `verification/lvs/cell_xor2_sch.spice` (`logs/T14_cell_xor2.log` L84–103):
```spice
** sch_path: /foss/designs/schematic/cell/cell_xor2.sch
.subckt cell_xor2 A B Y VDD GND
*.PININFO VDD:B A:I B:I Y:O GND:B
X1 A B net1 VDD GND cell_nand2
X2 A net1 net2 VDD GND cell_nand2
X3 net1 B net3 VDD GND cell_nand2
X4 net2 net3 Y VDD GND cell_nand2
.ends

* expanding   symbol:  cell/cell_nand2.sym # of pins=5
** sym_path: /foss/designs/schematic/cell/cell_nand2.sym
** sch_path: /foss/designs/schematic/cell/cell_nand2.sch
.subckt cell_nand2 A B Y VDD GND
*.PININFO VDD:B A:I B:I Y:O GND:B
XMp1 Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMp2 Y B VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn1 Y A net1 GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
XMn2 net1 B GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
.ends
```

Nội dung nguyên văn `logs/T14_ngspice.log` (L1–26):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t14 testbench: cell_xor2 truth table & propagation delay (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 10032

  Measurements for Transient Analysis

y_00                =  4.86521e-06
y_01                =  1.80000e+00
y_11                =  5.14466e-06
y_10                =  1.80000e+00
y_00_back           =  4.86533e-06
tplh                =  1.46243e-10 targ=  2.01962e-08 trig=  2.00500e-08
tphl                =  2.18083e-10 targ=  4.02681e-08 trig=  4.00500e-08

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_xor2_wave.dat` (`logs/T14_cell_xor2.log` L150–156):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 652145 Nov 28 23:41 sim/pre_layout/tb_xor2_wave.dat
 time            v(A)            v(B)            v(Y)           
 0.00000000e+00  0.00000000e+00  0.00000000e+00  4.86520647e-06 
 1.00000000e-13  0.00000000e+00  0.00000000e+00  4.86520647e-06 
 2.00000000e-13  0.00000000e+00  0.00000000e+00  4.86520647e-06 
 4.00000000e-13  0.00000000e+00  0.00000000e+00  4.86520648e-06 
10033 sim/pre_layout/tb_xor2_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
### Đếm thiết bị từ netlist
- `.subckt cell_xor2`: 4 instance (`X1, X2, X3, X4`) của `cell_nand2` (`sim/pre_layout/cell_xor2.spice` L4–7).
- `.subckt cell_nand2`: 4 MOSFET (`XMp1, XMp2` `pfet_01v8` + `XMn1, XMn2` `nfet_01v8`) (`sim/pre_layout/cell_xor2.spice` L14–21).
- Tổng số MOSFET mức transistor trong `cell_xor2`: `4 × 4 = 16` MOSFET (`8` PMOS + `8` NMOS).

### Bảng chân trị kiểm chứng (expected vs actual)
| Vector `(A, B)` | Thời điểm đo | Kỳ vọng `Y = A ⊕ B` | Thực đo `v(Y)` | File nguồn | Lệnh |
|---|---|---|---|---|---|
| `(0, 0)` | `AT=19n` | `0` (`< 0.1 V`) | `4.86521e-06` V | `logs/T14_ngspice.log` (L18) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |
| `(0, 1)` | `AT=39n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T14_ngspice.log` (L19) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |
| `(1, 1)` | `AT=59n` | `0` (`< 0.1 V`) | `5.14466e-06` V | `logs/T14_ngspice.log` (L20) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |
| `(1, 0)` | `AT=79n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T14_ngspice.log` (L21) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |
| `(0, 0)` (quay lại) | `AT=99n` | `0` (`< 0.1 V`) | `4.86533e-06` V | `logs/T14_ngspice.log` (L22) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |

### Tham số delay tại `50% VDD (0.9 V)` (`CL = 10 fF`, `tt`)
| Đại lượng | Giá trị | Cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `tplh` (chuyển `00→01`) | `1.46243e-10` s (`146.243 ps`) | `TRIG v(B) VAL=0.9 RISE=1` (`2.00500e-08` s) → `TARG v(Y) VAL=0.9 RISE=1` (`2.01962e-08` s) | `logs/T14_ngspice.log` (L23) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |
| `tphl` (chuyển `01→11`) | `2.18083e-10` s (`218.083 ps`) | `TRIG v(A) VAL=0.9 RISE=1` (`4.00500e-08` s) → `TARG v(Y) VAL=0.9 FALL=1` (`4.02681e-08` s) | `logs/T14_ngspice.log` (L24) | `ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/cell/cell_xor2.sch` ghép đúng 4 instance `cell/cell_nand2.sym` (tổng 16 MOSFET mức transistor); `cell_xor2.sym` đủ 5 chân (`A, B, Y, VDD, GND`) | Có (`schematic/cell/cell_xor2.sch`, `schematic/cell/cell_xor2.sym`, `sim/pre_layout/cell_xor2.spice`) | `X1–X4` nối đủ `VDD`/`GND`, `4 × 4 = 16` MOSFET |
| `sim/pre_layout/cell_xor2.spice` (mở rộng `cell_nand2` kèm `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_xor2_sch.spice` (`lvs_netlist=1`) đều xuất tự động `EXIT_CODE: 0`, không `IS MISSING` | Có (`sim/pre_layout/cell_xor2.spice`, `verification/lvs/cell_xor2_sch.spice`, `logs/T14_cell_xor2.log` L53–103) | `1161` B & `749` B |
| Ngspice chạy `sim/tb/tb_xor2.spice` `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T14_cell_xor2.log` L104–156, `logs/T14_ngspice.log` L1–26) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 10032` |
| Bảng chân trị khớp 100% (`y_00, y_11, y_00_back < 0.1 V`; `y_01, y_10 > 1.7 V`) và có đủ `tplh`, `tphl` dương tại `0.9 V` kèm `trig`/`targ` | Có (`logs/T14_ngspice.log` L18–24) | `y_00=4.86521e-06 V`, `y_11=5.14466e-06 V`, `y_00_back=4.86533e-06 V`; `tplh=146.243 ps`, `tphl=218.083 ps` |
| `sim/pre_layout/tb_xor2_wave.dat > 0` B; đã gắn `pass-T13`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T14.md` và commit sạch | Có (`sim/pre_layout/tb_xor2_wave.dat`, `reports/RR_T14.md`) | `652145` B, `10033` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Lượt xuất netlist đầu (`logs/T14_cell_xor2.log` L1–52) làm xuất hiện nút nổi `net2` (ở `X2.GND`) và `net1` (ở `X3.VDD`) do hai đoạn dây ngắn `{ lab=GND}`/`{ lab=VDD}` không nối dây vật lý vào rail chung (`GND`/`VDD`). Đã sửa ngay bằng đường dây vật lý nối thẳng vào rail `VDD` (`y=-200`) và `GND` (`y=200`) trong `schematic/cell/cell_xor2.sch`, và xác nhận cả `X1–X4` đều mang đúng `VDD GND cell_nand2` ở lượt xuất thứ hai (`logs/T14_cell_xor2.log` L53–103). (Bài học cho `T16–T18`: mọi nối rail nguồn hoặc dùng dây vật lý nối thẳng rail hoặc đặt `devices/lab_pin.sym`.)
- Cảnh báo chuẩn SKY130 trong `logs/T14_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Đồng thời đã kiểm chứng chéo thành công `cell/cell_nand2.sym` ở chế độ phân cấp trong `cell_xor2.sch` với `EXIT_CODE: 0`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit 02aa302ce7559d68e73b46b4806cd5190073b3bc
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 23:42:56 2026 +0700

    T14: schematic symbol cell_xor2 va mo phong bang chan tri

 CHANGELOG.md                         |     3 +
 INBOX.md                             |    60 +
 STATE.md                             |    22 +-
 TASKS.md                             |    12 +-
 logs/T13_cell_nor2.log               |    33 +
 logs/T14_cell_xor2.log               |   157 +
 logs/T14_ngspice.log                 |    26 +
 reports/RR_T13.md                    |    30 +-
 reports/RR_T14.md                    |   164 +
 schematic/cell/cell_xor2.sch         |    44 +
 schematic/cell/cell_xor2.sym         |    32 +
 sim/pre_layout/cell_xor2.spice       |    24 +
 sim/pre_layout/tb_xor2_wave.dat      | 10033 +++++++++++++++++++++++++++++++++
 sim/tb/tb_xor2.spice                 |    42 +
 verification/lvs/cell_xor2_sch.spice |    20 +
 15 files changed, 10687 insertions(+), 15 deletions(-)
```
