# RUN REPORT – RR_T12

- Task ID: T12
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sat Nov 28 23:23:17 +07 2026 – Sat Nov 28 23:27:25 +07 2026
- Commit git: `4abbdbfbf014008318699c3448ebb8af170b525b` (`T12: schematic symbol cell_nand2 va mo phong bang chan tri`, 15 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T11 | PASS` + Task Card `T12` vào `INBOX.md`, gắn tag `pass-T11` trên commit `7dae3e180f1880a4a809a3b6ec1338c474dfe91e`.
2. Tạo schematic mức transistor `schematic/cell/cell_nand2.sch` (2 PMOS `sky130_fd_pr/pfet_01v8.sym` `W=0.84, L=0.15, nf=1, mult=1` mắc song song kéo `Y` lên `VDD`, body→`VDD`; 2 NMOS `sky130_fd_pr/nfet_01v8.sym` `W=0.42, L=0.15, nf=1, mult=1` mắc nối tiếp qua nút nội bộ kéo `Y` xuống `GND`, body→`GND`; đủ 5 chân `A, B, Y, VDD, GND`) và symbol `schematic/cell/cell_nand2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 5 chân `A, B, Y, VDD, GND`).
3. Xuất 2 netlist chuẩn từ Xschem (`logs/T12_cell_nand2.log` L1–28):
   - Pre-layout: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_nand2.spice schematic/cell/cell_nand2.sch'` → `EXIT_CODE: 0` (`786` B).
   - LVS: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_nand2_sch.spice schematic/cell/cell_nand2.sch'` → `EXIT_CODE: 0` (`374` B).
4. Tạo testbench `sim/tb/tb_nand2.spice` (`.include "../pre_layout/cell_nand2.spice"`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `X1 A B Y VDD 0 cell_nand2`, `Cload Y 0 10f`, chuỗi `(A,B) = 00 → 01 → 10 → 11 → 10` mỗi vector giữ `20 ns`, `tr=tf=100 ps`, `.tran 10p 100n`, `.meas tran`, `wrdata sim/pre_layout/tb_nand2_wave.dat v(A) v(B) v(Y)`).
5. Chạy mô phỏng Ngspice (`logs/T12_cell_nand2.log` L29–81):
   `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice'` → `EXIT_CODE: 0`.
6. Viết `reports/RR_T12.md`, cập nhật `TASKS.md` (`T11 → [x]`, `T12 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/cell/cell_nand2.sch` |
| Tạo | `schematic/cell/cell_nand2.sym` |
| Tạo | `sim/pre_layout/cell_nand2.spice` (`786` B) |
| Tạo | `verification/lvs/cell_nand2_sch.spice` (`374` B) |
| Tạo | `sim/tb/tb_nand2.spice` |
| Tạo | `sim/pre_layout/tb_nand2_wave.dat` (`652145` B, `10033` dòng) |
| Tạo | `logs/T12_cell_nand2.log` (`81`+ dòng) |
| Tạo | `logs/T12_ngspice.log` (`26` dòng) |
| Tạo | `reports/RR_T12.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_nand2.spice` (`logs/T12_cell_nand2.log` L5–16):
```spice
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

Nội dung nguyên văn `verification/lvs/cell_nand2_sch.spice` (`logs/T12_cell_nand2.log` L21–28):
```spice
** sch_path: /foss/designs/schematic/cell/cell_nand2.sch
.subckt cell_nand2 A B Y VDD GND
*.PININFO VDD:B A:I B:I Y:O GND:B
XMp1 Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMp2 Y B VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn1 Y A net1 GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
XMn2 net1 B GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
.ends
```

Nội dung nguyên văn `logs/T12_ngspice.log` (L1–26):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t12 testbench: cell_nand2 truth table & propagation delay (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 10032

  Measurements for Transient Analysis

y_00                =  1.80000e+00
y_01                =  1.80000e+00
y_10                =  1.80000e+00
y_11                =  4.86521e-06
y_10_back           =  1.80000e+00
tphl                =  1.20660e-10 targ=  6.01707e-08 trig=  6.00500e-08
tplh                =  1.00963e-10 targ=  8.01510e-08 trig=  8.00500e-08

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_nand2_wave.dat` (`logs/T12_cell_nand2.log` L75–81):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 652145 Nov 28 23:26 sim/pre_layout/tb_nand2_wave.dat
 time            v(A)            v(B)            v(Y)           
 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.80000000e+00 
 1.00000000e-13  0.00000000e+00  0.00000000e+00  1.80000000e+00 
 2.00000000e-13  0.00000000e+00  0.00000000e+00  1.80000000e+00 
 4.00000000e-13  0.00000000e+00  0.00000000e+00  1.80000000e+00 
10033 sim/pre_layout/tb_nand2_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
### Bảng chân trị kiểm chứng (expected vs actual)
| Vector `(A, B)` | Thời điểm đo | Kỳ vọng `Y = ~(A·B)` | Thực đo `v(Y)` | File nguồn | Lệnh |
|---|---|---|---|---|---|
| `(0, 0)` | `AT=19n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T12_ngspice.log` (L18) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |
| `(0, 1)` | `AT=39n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T12_ngspice.log` (L19) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |
| `(1, 0)` | `AT=59n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T12_ngspice.log` (L20) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |
| `(1, 1)` | `AT=79n` | `0` (`< 0.1 V`) | `4.86521e-06` V | `logs/T12_ngspice.log` (L21) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |
| `(1, 0)` (quay lại) | `AT=99n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T12_ngspice.log` (L22) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |

### Tham số delay tại `50% VDD (0.9 V)` (`CL = 10 fF`, `tt`)
| Đại lượng | Giá trị | Cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `tphl` (chuyển `10→11`) | `1.20660e-10` s (`120.660 ps`) | `TRIG v(B) VAL=0.9 RISE=2` (`6.00500e-08` s) → `TARG v(Y) VAL=0.9 FALL=1` (`6.01707e-08` s) | `logs/T12_ngspice.log` (L23) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |
| `tplh` (chuyển `11→10`) | `1.00963e-10` s (`100.963 ps`) | `TRIG v(B) VAL=0.9 FALL=2` (`8.00500e-08` s) → `TARG v(Y) VAL=0.9 RISE=1` (`8.01510e-08` s) | `logs/T12_ngspice.log` (L24) | `ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/cell/cell_nand2.sch` chỉ dùng 4 transistor (`2× pfet_01v8 W=0.84, L=0.15` song song + `2× nfet_01v8 W=0.42, L=0.15` nối tiếp); `cell_nand2.sym` đủ 5 chân (`A, B, Y, VDD, GND`) | Có (`schematic/cell/cell_nand2.sch`, `schematic/cell/cell_nand2.sym`) | Đủ 4 MOSFET, nút nội bộ `net1` giữa 2 NMOS |
| `sim/pre_layout/cell_nand2.spice` (`top_is_subckt=1`, đủ `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_nand2_sch.spice` (`lvs_netlist=1`) đều xuất tự động `EXIT_CODE: 0`, có `.subckt cell_nand2` và `.ends` hợp lệ | Có (`sim/pre_layout/cell_nand2.spice`, `verification/lvs/cell_nand2_sch.spice`, `logs/T12_cell_nand2.log` L1–28) | `786` B & `374` B |
| Ngspice chạy `sim/tb/tb_nand2.spice` `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T12_cell_nand2.log` L29–81, `logs/T12_ngspice.log` L1–26) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 10032` |
| Bảng chân trị khớp 100% (`y_00, y_01, y_10, y_10_back > 1.7 V`; `y_11 < 0.1 V`) và có đủ `tphl`, `tplh` dương tại `0.9 V` kèm `trig`/`targ` | Có (`logs/T12_ngspice.log` L18–24) | `y_11=4.86521e-06 V`; `tphl=120.660 ps`, `tplh=100.963 ps` |
| `sim/pre_layout/tb_nand2_wave.dat > 0` B; đã gắn `pass-T11`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T12.md` và commit sạch | Có (`sim/pre_layout/tb_nand2_wave.dat`, `reports/RR_T12.md`) | `652145` B, `10033` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi khi xuất netlist hay chạy mô phỏng.
- Cảnh báo chuẩn SKY130 trong `logs/T12_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Có thể thấy `tphl` của `cell_nand2` là `120.660 ps` do 2 NMOS `W=0.42 µm` mắc nối tiếp, giữ nguyên `Wn=0.42 µm` theo `DECISIONS.md` mục C cho tới bước đánh giá/tinh chỉnh sau `T24`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit 4abbdbfbf014008318699c3448ebb8af170b525b
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 23:27:25 2026 +0700

    T12: schematic symbol cell_nand2 va mo phong bang chan tri

 CHANGELOG.md                          |     3 +
 INBOX.md                              |    59 +
 STATE.md                              |    21 +-
 TASKS.md                              |    12 +-
 logs/T11_cell_inv.log                 |    31 +
 logs/T12_cell_nand2.log               |    82 +
 logs/T12_ngspice.log                  |    26 +
 reports/RR_T11.md                     |    31 +-
 reports/RR_T12.md                     |   136 +
 schematic/cell/cell_nand2.sch         |    66 +
 schematic/cell/cell_nand2.sym         |    31 +
 sim/pre_layout/cell_nand2.spice       |    12 +
 sim/pre_layout/tb_nand2_wave.dat      | 10033 ++++++++++++++++++++++++++++++++
 sim/tb/tb_nand2.spice                 |    42 +
 verification/lvs/cell_nand2_sch.spice |     8 +
 15 files changed, 10579 insertions(+), 14 deletions(-)
```
