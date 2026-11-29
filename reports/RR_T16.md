# RUN REPORT – RR_T16

- Task ID: T16
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 12:37:06 +07 2026 – Sun Nov 29 12:46:02 +07 2026
- Commit git: `34f37e77ac432f6836fbee476e68fe40d27a0a02` (`T16: schematic symbol cell_fa va mo phong 8 to hop`, 15 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T15 | PASS` + Task Card `T16` vào `INBOX.md`, gắn tag `pass-T15` trên commit `c55b9997cb7719fc2caaa64948d727e82200801a`.
2. Tạo schematic phân cấp `schematic/cell/cell_fa.sch` ghép `2× cell/cell_xor2.sym` + `3× cell/cell_nand2.sym` (`Xxor1: p=A⊕B`, `Xxor2: Sum=p⊕Cin`, `Xnand1: n_ab=NAND(A,B)`, `Xnand2: n_pc=NAND(p,Cin)`, `Xnand3: Cout=NAND(n_ab,n_pc)`), nối dây vật lý rail `VDD`/`GND` tới cả 5 instance, 7 chân ngoài `A, B, Cin, Sum, Cout, VDD, GND`; và symbol `schematic/cell/cell_fa.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 7 chân `A, B, Cin, Sum, Cout, VDD, GND`).
3. Xuất 2 netlist chuẩn từ Xschem (`logs/T16_cell_fa.log` L1–78):
   - Pre-layout: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_fa.spice schematic/cell/cell_fa.sch'` → `EXIT_CODE: 0` (`1609` B).
   - LVS: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_fa_sch.spice schematic/cell/cell_fa.sch'` → `EXIT_CODE: 0` (`1197` B).
4. Tạo testbench `sim/tb/tb_fa.spice` (`.include "../pre_layout/cell_fa.spice"`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `Xfa A B Cin Sum Cout VDD 0 cell_fa`, `CloadSum Sum 0 10f`, `CloadCout Cout 0 10f`, phủ đủ 8 tổ hợp `(A,B,Cin) = 000 → 001 → 010 → 011 → 100 → 101 → 110 → 111`, `20 ns`/vector, tổng `160 ns`, `tr=tf=100 ps`, `.tran 10p 160n`, `.meas tran`, `wrdata sim/pre_layout/tb_fa_wave.dat v(A) v(B) v(Cin) v(Sum) v(Cout)`).
5. Chạy mô phỏng Ngspice (`logs/T16_cell_fa.log` L79–143):
   `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice'` → `EXIT_CODE: 0`.
6. Viết `reports/RR_T16.md`, cập nhật `TASKS.md` (`T15 → [x]`, `T16 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/cell/cell_fa.sch` |
| Tạo | `schematic/cell/cell_fa.sym` |
| Tạo | `sim/pre_layout/cell_fa.spice` (`1609` B) |
| Tạo | `verification/lvs/cell_fa_sch.spice` (`1197` B) |
| Tạo | `sim/tb/tb_fa.spice` |
| Tạo | `sim/pre_layout/tb_fa_wave.dat` (`1556947` B, `16051` dòng) |
| Tạo | `logs/T16_cell_fa.log` (`143`+ dòng) |
| Tạo | `logs/T16_ngspice.log` (`38` dòng) |
| Tạo | `reports/RR_T16.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_fa.spice` (`logs/T16_cell_fa.log` L5–41):
```spice
** sch_path: /foss/designs/schematic/cell/cell_fa.sch
.subckt cell_fa A B Cin Sum Cout VDD GND
*.PININFO VDD:B A:I B:I Cin:I Sum:O Cout:O GND:B
Xxor1 A B net1 VDD GND cell_xor2
Xxor2 net1 Cin Sum VDD GND cell_xor2
Xnand1 A B net2 VDD GND cell_nand2
Xnand2 net1 Cin net3 VDD GND cell_nand2
Xnand3 net2 net3 Cout VDD GND cell_nand2
.ends

* expanding   symbol:  cell/cell_xor2.sym # of pins=5
** sym_path: /foss/designs/schematic/cell/cell_xor2.sym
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

Nội dung nguyên văn `verification/lvs/cell_fa_sch.spice` (`logs/T16_cell_fa.log` L46–78):
```spice
** sch_path: /foss/designs/schematic/cell/cell_fa.sch
.subckt cell_fa A B Cin Sum Cout VDD GND
*.PININFO VDD:B A:I B:I Cin:I Sum:O Cout:O GND:B
Xxor1 A B net1 VDD GND cell_xor2
Xxor2 net1 Cin Sum VDD GND cell_xor2
Xnand1 A B net2 VDD GND cell_nand2
Xnand2 net1 Cin net3 VDD GND cell_nand2
Xnand3 net2 net3 Cout VDD GND cell_nand2
.ends

* expanding   symbol:  cell/cell_xor2.sym # of pins=5
** sym_path: /foss/designs/schematic/cell/cell_xor2.sym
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

Nội dung nguyên văn `logs/T16_ngspice.log` (L1–38):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t16 testbench: cell_fa (full adder 1-bit) 8-combo truth table & delay (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 16050

  Measurements for Transient Analysis

sum_000             =  4.86521e-06
sum_001             =  1.80000e+00
sum_010             =  1.80000e+00
sum_011             =  4.86586e-06
sum_100             =  1.80000e+00
sum_101             =  4.86585e-06
sum_110             =  4.86561e-06
sum_111             =  1.80000e+00
cout_000            =  4.86521e-06
cout_001            =  4.86521e-06
cout_010            =  4.86558e-06
cout_011            =  1.80000e+00
cout_100            =  4.86618e-06
cout_101            =  1.80000e+00
cout_110            =  1.80000e+00
cout_111            =  1.80000e+00
t_cin_cout_lh       =  1.46711e-10 targ=  6.01967e-08 trig=  6.00500e-08
t_cin_sum_lh        =  1.46244e-10 targ=  2.01962e-08 trig=  2.00500e-08
t_cin_sum_hl        =  2.17539e-10 targ=  6.02675e-08 trig=  6.00500e-08

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_fa_wave.dat` (`logs/T16_cell_fa.log` L137–143):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 1556947 Nov 29 12:42 sim/pre_layout/tb_fa_wave.dat
 time            v(A)            v(B)            v(Cin)          v(Sum)          v(Cout)        
 0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  4.86520647e-06  4.86520575e-06 
 1.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  4.86520646e-06  4.86520575e-06 
 2.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  4.86520646e-06  4.86520575e-06 
 4.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  4.86520646e-06  4.86520576e-06 
16051 sim/pre_layout/tb_fa_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
### Đếm thiết bị từ netlist
- `.subckt cell_fa` (`sim/pre_layout/cell_fa.spice` L4–8): `2` instance `cell_xor2` (`Xxor1, Xxor2`) + `3` instance `cell_nand2` (`Xnand1, Xnand2, Xnand3`).
- `.subckt cell_xor2` (`sim/pre_layout/cell_fa.spice` L15–18): `4` instance `cell_nand2` (`= 16` MOSFET).
- `.subckt cell_nand2` (`sim/pre_layout/cell_fa.spice` L26–33): `4` MOSFET (`2` PMOS + `2` NMOS).
- Tổng số MOSFET mức transistor trong `cell_fa`: `2 × 16 + 3 × 4 = 44` MOSFET (`22` PMOS + `22` NMOS).

### Bảng chân trị 8 tổ hợp (expected vs actual)
| Vector `(A, B, Cin)` | Thời điểm | Kỳ vọng `Sum` | Thực đo `v(Sum)` | Kỳ vọng `Cout` | Thực đo `v(Cout)` | File nguồn |
|---|---|---|---|---|---|---|
| `(0, 0, 0)` | `AT=19n` | `0` (`< 0.1 V`) | `4.86521e-06` V | `0` (`< 0.1 V`) | `4.86521e-06` V | `logs/T16_ngspice.log` (L18, L26) |
| `(0, 0, 1)` | `AT=39n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `0` (`< 0.1 V`) | `4.86521e-06` V | `logs/T16_ngspice.log` (L19, L27) |
| `(0, 1, 0)` | `AT=59n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `0` (`< 0.1 V`) | `4.86558e-06` V | `logs/T16_ngspice.log` (L20, L28) |
| `(0, 1, 1)` | `AT=79n` | `0` (`< 0.1 V`) | `4.86586e-06` V | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T16_ngspice.log` (L21, L29) |
| `(1, 0, 0)` | `AT=99n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `0` (`< 0.1 V`) | `4.86618e-06` V | `logs/T16_ngspice.log` (L22, L30) |
| `(1, 0, 1)` | `AT=119n` | `0` (`< 0.1 V`) | `4.86585e-06` V | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T16_ngspice.log` (L23, L31) |
| `(1, 1, 0)` | `AT=139n` | `0` (`< 0.1 V`) | `4.86561e-06` V | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T16_ngspice.log` (L24, L32) |
| `(1, 1, 1)` | `AT=159n` | `1` (`> 1.7 V`) | `1.80000e+00` V | `1` (`> 1.7 V`) | `1.80000e+00` V | `logs/T16_ngspice.log` (L25, L33) |

*(Lệnh chạy: `ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice`.)*

### Tham số delay tại `50% VDD (0.9 V)` (`CL = 10 fF`, `tt`)
| Đại lượng | Giá trị | Cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `t_cin_cout_lh` (`010→011`) | `1.46711e-10` s (`146.711 ps`) | `TRIG v(Cin) VAL=0.9 RISE=2` (`6.00500e-08` s) → `TARG v(Cout) VAL=0.9 RISE=1` (`6.01967e-08` s) | `logs/T16_ngspice.log` (L34) | `ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice` |
| `t_cin_sum_lh` (`000→001`) | `1.46244e-10` s (`146.244 ps`) | `TRIG v(Cin) VAL=0.9 RISE=1` (`2.00500e-08` s) → `TARG v(Sum) VAL=0.9 RISE=1` (`2.01962e-08` s) | `logs/T16_ngspice.log` (L35) | `ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice` |
| `t_cin_sum_hl` (`010→011`) | `2.17539e-10` s (`217.539 ps`) | `TRIG v(Cin) VAL=0.9 RISE=2` (`6.00500e-08` s) → `TARG v(Sum) VAL=0.9 FALL=1 TD=55n` (`6.02675e-08` s) | `logs/T16_ngspice.log` (L36) | `ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/cell/cell_fa.sch` ghép đúng `2× cell/cell_xor2.sym + 3× cell/cell_nand2.sym` (tổng 44 MOSFET); `cell_fa.sym` đủ 7 chân (`A, B, Cin, Sum, Cout, VDD, GND`) | Có (`schematic/cell/cell_fa.sch`, `schematic/cell/cell_fa.sym`, `sim/pre_layout/cell_fa.spice`) | `2 × 16 + 3 × 4 = 44` MOSFET |
| `sim/pre_layout/cell_fa.spice` (đủ `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_fa_sch.spice` (`lvs_netlist=1`) đều xuất tự động `EXIT_CODE: 0`, mở rộng đủ `cell_xor2` & `cell_nand2`, không `IS MISSING`/nút nổi | Có (`sim/pre_layout/cell_fa.spice`, `verification/lvs/cell_fa_sch.spice`, `logs/T16_cell_fa.log` L1–78) | `1609` B & `1197` B; cả 5 instance nối đúng `VDD GND` |
| Ngspice chạy `sim/tb/tb_fa.spice` `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T16_cell_fa.log` L79–143, `logs/T16_ngspice.log` L1–38) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 16050` |
| Đủ 8 tổ hợp `Sum` & `Cout` khớp 100% (`< 0.1 V` / `> 1.7 V`) và có đủ 3 delay dương tại `0.9 V` kèm `trig`/`targ` | Có (`logs/T16_ngspice.log` L18–36) | Mức 1 đạt `1.80000e+00 V`, mức 0 `≤ 4.86618e-06 V`; `146.711 ps`, `146.244 ps`, `217.539 ps` |
| `sim/pre_layout/tb_fa_wave.dat > 0` B; đã gắn `pass-T15`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T16.md` và commit sạch | Có (`sim/pre_layout/tb_fa_wave.dat`, `reports/RR_T16.md`) | `1556947` B, `16051` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi khi xuất netlist hay chạy mô phỏng.
- Cảnh báo chuẩn SKY130 trong `logs/T16_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Đã kiểm chứng chéo thành công `cell/cell_xor2.sym` ở chế độ phân cấp trong `cell_fa.sch` với `EXIT_CODE: 0`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit 34f37e77ac432f6836fbee476e68fe40d27a0a02
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 12:46:02 2026 +0700

    T16: schematic symbol cell_fa va mo phong 8 to hop

 CHANGELOG.md                       |     3 +
 INBOX.md                           |    64 +
 STATE.md                           |    22 +-
 TASKS.md                           |    12 +-
 logs/T15_cell_mux2.log             |    33 +
 logs/T16_cell_fa.log               |   144 +
 logs/T16_ngspice.log               |    38 +
 reports/RR_T15.md                  |    30 +-
 reports/RR_T16.md                  |   208 +
 schematic/cell/cell_fa.sch         |    57 +
 schematic/cell/cell_fa.sym         |    36 +
 sim/pre_layout/cell_fa.spice       |    37 +
 sim/pre_layout/tb_fa_wave.dat      | 16051 +++++++++++++++++++++++++++++++++++
 sim/tb/tb_fa.spice                 |    60 +
 verification/lvs/cell_fa_sch.spice |    33 +
 15 files changed, 16813 insertions(+), 15 deletions(-)
```
