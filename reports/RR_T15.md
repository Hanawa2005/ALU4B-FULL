# RUN REPORT – RR_T15

- Task ID: T15
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 12:26:36 +07 2026 – Sun Nov 29 12:32:46 +07 2026
- Commit git: `c55b9997cb7719fc2caaa64948d727e82200801a` (`T15: schematic symbol cell_mux2 TG va mo phong 8 to hop`, 15 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T14 | PASS` + Task Card `T15` vào `INBOX.md`, gắn tag `pass-T14` trên commit `02aa302ce7559d68e73b46b4806cd5190073b3bc`.
2. Tạo schematic mức transistor `schematic/cell/cell_mux2.sch` (4 MOSFET Transmission Gate: `TG0` gồm `XMp0` `pfet_01v8` `W=0.84, L=0.15` gate=`S` body=`VDD` và `XMn0` `nfet_01v8` `W=0.42, L=0.15` gate=`SB` body=`GND` nối `D0–Y`; `TG1` gồm `XMp1` gate=`SB` body=`VDD` và `XMn1` gate=`S` body=`GND` nối `D1–Y`; đủ 7 chân `D0, D1, S, SB, Y, VDD, GND`) và symbol `schematic/cell/cell_mux2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 7 chân `D0, D1, S, SB, Y, VDD, GND`).
3. Xuất 2 netlist chuẩn từ Xschem (`logs/T15_cell_mux2.log` L1–28):
   - Pre-layout: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_mux2.spice schematic/cell/cell_mux2.sch'` → `EXIT_CODE: 0` (`796` B).
   - LVS: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_mux2_sch.spice schematic/cell/cell_mux2.sch'` → `EXIT_CODE: 0` (`384` B).
4. Tạo testbench `sim/tb/tb_mux2.spice` (`.include "../pre_layout/cell_inv.spice"`, `.include "../pre_layout/cell_mux2.spice"`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `Xinv_s S SB VDD 0 cell_inv`, `Xmux D0 D1 S SB Y VDD 0 cell_mux2`, `Cload Y 0 10f`, phủ đủ 8 tổ hợp `(S,D0,D1) = 000 → 001 → 010 → 011 → 100 → 101 → 110 → 111`, `20 ns`/vector, tổng `160 ns`, `tr=tf=100 ps`, `.tran 10p 160n`, `.meas tran`, `wrdata sim/pre_layout/tb_mux2_wave.dat v(S) v(SB) v(D0) v(D1) v(Y)`).
5. Chạy mô phỏng Ngspice (`logs/T15_cell_mux2.log` L29–85):
   `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice'` → `EXIT_CODE: 0`.
6. Viết `reports/RR_T15.md`, cập nhật `TASKS.md` (`T14 → [x]`, `T15 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/cell/cell_mux2.sch` |
| Tạo | `schematic/cell/cell_mux2.sym` |
| Tạo | `sim/pre_layout/cell_mux2.spice` (`796` B) |
| Tạo | `verification/lvs/cell_mux2_sch.spice` (`384` B) |
| Tạo | `sim/tb/tb_mux2.spice` |
| Tạo | `sim/pre_layout/tb_mux2_wave.dat` (`1556947` B, `16051` dòng) |
| Tạo | `logs/T15_cell_mux2.log` (`85`+ dòng) |
| Tạo | `logs/T15_ngspice.log` (`30` dòng) |
| Tạo | `reports/RR_T15.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_mux2.spice` (`logs/T15_cell_mux2.log` L5–16):
```spice
** sch_path: /foss/designs/schematic/cell/cell_mux2.sch
.subckt cell_mux2 D0 D1 S SB Y VDD GND
*.PININFO VDD:B D0:I D1:I S:I SB:I Y:O GND:B
XMp0 Y S D0 VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn0 D0 SB Y GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
XMp1 D1 SB Y VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn1 Y S D1 GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends
```

Nội dung nguyên văn `verification/lvs/cell_mux2_sch.spice` (`logs/T15_cell_mux2.log` L21–28):
```spice
** sch_path: /foss/designs/schematic/cell/cell_mux2.sch
.subckt cell_mux2 D0 D1 S SB Y VDD GND
*.PININFO VDD:B D0:I D1:I S:I SB:I Y:O GND:B
XMp0 Y S D0 VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn0 D0 SB Y GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
XMp1 D1 SB Y VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn1 Y S D1 GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
.ends
```

Nội dung nguyên văn `logs/T15_ngspice.log` (L1–30):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t15 testbench: cell_mux2 (transmission gate) 8-combo truth table & delay (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 16050

  Measurements for Transient Analysis

y_000               =  7.25664e-09
y_001               =  1.21975e-06
y_010               =  1.80000e+00
y_011               =  1.80000e+00
y_100               =  8.77408e-09
y_101               =  1.80000e+00
y_110               =  1.21975e-06
y_111               =  1.80000e+00
tplh                =  5.80190e-11 targ=  4.01080e-08 trig=  4.00500e-08
tphl                =  5.76770e-11 targ=  1.20108e-07 trig=  1.20050e-07
tphl_sel            =  7.83768e-11 targ=  8.01284e-08 trig=  8.00500e-08

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_mux2_wave.dat` (`logs/T15_cell_mux2.log` L79–85):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 1556947 Nov 29 12:31 sim/pre_layout/tb_mux2_wave.dat
 time            v(S)            v(SB)           v(D0)           v(D1)           v(Y)           
 0.00000000e+00  0.00000000e+00  1.79999999e+00  0.00000000e+00  0.00000000e+00  7.25666836e-09 
 1.00000000e-13  0.00000000e+00  1.79999999e+00  0.00000000e+00  0.00000000e+00  7.25666945e-09 
 2.00000000e-13  0.00000000e+00  1.79999999e+00  0.00000000e+00  0.00000000e+00  7.25667028e-09 
 4.00000000e-13  0.00000000e+00  1.79999999e+00  0.00000000e+00  0.00000000e+00  7.25667273e-09 
16051 sim/pre_layout/tb_mux2_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
### Đếm thiết bị từ netlist
- `.subckt cell_mux2`: `4` MOSFET (`XMp0, XMp1` `sky130_fd_pr__pfet_01v8` `W=0.84, L=0.15` + `XMn0, XMn1` `sky130_fd_pr__nfet_01v8` `W=0.42, L=0.15`) (`sim/pre_layout/cell_mux2.spice` L4–11).

### Bảng chân trị 8 tổ hợp (expected vs actual)
| Vector `(S, D0, D1)` | Thời điểm đo | Kỳ vọng `Y = S ? D1 : D0` | Thực đo `v(Y)` | File nguồn | Lệnh |
|---|---|---|---|---|---|
| `(0, 0, 0)` | `AT=19n` | `0` (`< 0.1 V`) | `7.25664e-09` V | `logs/T15_ngspice.log` (L18) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(0, 0, 1)` | `AT=39n` | `0` (`< 0.1 V`) | `1.21975e-06` V | `logs/T15_ngspice.log` (L19) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(0, 1, 0)` | `AT=59n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T15_ngspice.log` (L20) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(0, 1, 1)` | `AT=79n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T15_ngspice.log` (L21) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(1, 0, 0)` | `AT=99n` | `0` (`< 0.1 V`) | `8.77408e-09` V | `logs/T15_ngspice.log` (L22) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(1, 0, 1)` | `AT=119n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T15_ngspice.log` (L23) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(1, 1, 0)` | `AT=139n` | `0` (`< 0.1 V`) | `1.21975e-06` V | `logs/T15_ngspice.log` (L24) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `(1, 1, 1)` | `AT=159n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T15_ngspice.log` (L25) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |

### Tham số delay tại `50% VDD (0.9 V)` (`CL = 10 fF`, `tt`)
| Đại lượng | Giá trị | Cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `tplh` (`D0` lên, `S=0`) | `5.80190e-11` s (`58.0190 ps`) | `TRIG v(D0) VAL=0.9 RISE=1` (`4.00500e-08` s) → `TARG v(Y) VAL=0.9 RISE=1` (`4.01080e-08` s) | `logs/T15_ngspice.log` (L26) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `tphl` (`D1` xuống, `S=1`) | `5.76770e-11` s (`57.6770 ps`) | `TRIG v(D1) VAL=0.9 FALL=3` (`1.20050e-07` s) → `TARG v(Y) VAL=0.9 FALL=2` (`1.20108e-07` s) | `logs/T15_ngspice.log` (L27) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |
| `tphl_sel` (`S` lên `011→100`) | `7.83768e-11` s (`78.3768 ps`) | `TRIG v(S) VAL=0.9 RISE=1` (`8.00500e-08` s) → `TARG v(Y) VAL=0.9 FALL=1` (`8.01284e-08` s) | `logs/T15_ngspice.log` (L28) | `ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/cell/cell_mux2.sch` chỉ dùng 4 transistor (`2× pfet_01v8 W=0.84, L=0.15` + `2× nfet_01v8 W=0.42, L=0.15`, 2 TG); `cell_mux2.sym` đủ 7 chân (`D0, D1, S, SB, Y, VDD, GND`) | Có (`schematic/cell/cell_mux2.sch`, `schematic/cell/cell_mux2.sym`) | Đủ 4 MOSFET, 7 chân khớp tên |
| `sim/pre_layout/cell_mux2.spice` (`top_is_subckt=1`, đủ `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_mux2_sch.spice` (`lvs_netlist=1`) xuất tự động `EXIT_CODE: 0`, có `.subckt cell_mux2` và `.ends` hợp lệ | Có (`sim/pre_layout/cell_mux2.spice`, `verification/lvs/cell_mux2_sch.spice`, `logs/T15_cell_mux2.log` L1–28) | `796` B & `384` B |
| Ngspice chạy `sim/tb/tb_mux2.spice` `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T15_cell_mux2.log` L29–85, `logs/T15_ngspice.log` L1–30) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 16050` |
| Đủ 8 tổ hợp `(S,D0,D1)` khớp 100% (`< 0.1 V` / `> 1.7 V`, full rail-to-rail, không rò) và có đủ `tplh`, `tphl` dương tại `0.9 V` kèm `trig`/`targ` | Có (`logs/T15_ngspice.log` L18–28) | Mức 1 đạt `1.80000e+00 V`, mức 0 `≤ 1.21975e-06 V`; `tplh=58.02 ps`, `tphl=57.68 ps`, `tphl_sel=78.38 ps` |
| `sim/pre_layout/tb_mux2_wave.dat > 0` B; đã gắn `pass-T14`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T15.md` và commit sạch | Có (`sim/pre_layout/tb_mux2_wave.dat`, `reports/RR_T15.md`) | `1556947` B, `16051` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi khi xuất netlist hay chạy mô phỏng.
- Cảnh báo chuẩn SKY130 trong `logs/T15_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. `cell_mux2` hoạt động full rail-to-rail khi nhận `S` và `SB` tạo bởi `cell_inv`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit c55b9997cb7719fc2caaa64948d727e82200801a
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 12:32:46 2026 +0700

    T15: schematic symbol cell_mux2 TG va mo phong 8 to hop

 CHANGELOG.md                         |     3 +
 INBOX.md                             |    62 +
 STATE.md                             |    22 +-
 TASKS.md                             |    12 +-
 logs/T14_cell_xor2.log               |    33 +
 logs/T15_cell_mux2.log               |    86 +
 logs/T15_ngspice.log                 |    30 +
 reports/RR_T14.md                    |    30 +-
 reports/RR_T15.md                    |   147 +
 schematic/cell/cell_mux2.sch         |    73 +
 schematic/cell/cell_mux2.sym         |    36 +
 sim/pre_layout/cell_mux2.spice       |    12 +
 sim/pre_layout/tb_mux2_wave.dat      | 16051 +++++++++++++++++++++++++++++++++
 sim/tb/tb_mux2.spice                 |    52 +
 verification/lvs/cell_mux2_sch.spice |     8 +
 15 files changed, 16642 insertions(+), 15 deletions(-)
```
