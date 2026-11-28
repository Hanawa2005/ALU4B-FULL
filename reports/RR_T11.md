# RUN REPORT – RR_T11

- Task ID: T11
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sat Nov 28 23:12:56 +07 2026 – Sat Nov 28 23:17:21 +07 2026
- Commit git: `7dae3e180f1880a4a809a3b6ec1338c474dfe91e` (`T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS`, 16 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T10 | PASS` + Task Card `T11` vào `INBOX.md`, gắn tag `pass-T10` trên commit `f0af0213c4cf95d68029341c251353fdb20151c6`.
2. Kiểm tra biến Tcl xuất netlist trong Xschem (`logs/T11_cell_inv.log` L1–159):
   `timeout 30 ./scripts/run_eda.sh 'grep -n -E "lvs_netlist|top_subckt|spice_top_subckt" /foss/tools/xschem/share/xschem/xschem.tcl; ...'` → `EXIT_CODE: 0`.
   `timeout 30 ./scripts/run_eda.sh 'sed -n "9690,9725p" /foss/tools/xschem/share/xschem/xschem.tcl; ...; grep -n -i "subckt" /foss/tools/xschem/share/xschem/xschem.tcl | head -n 25'` → `EXIT_CODE: 0`. Phát hiện biến `top_is_subckt` tại `/foss/tools/xschem/share/xschem/xschem.tcl:10798,11332` (`"Top level is a .subckt"`).
3. Xuất LVS netlist `verification/lvs/cell_inv_sch.spice` (`logs/T11_cell_inv.log` L160–168):
   `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_inv_sch.spice schematic/cell/cell_inv.sch'` → `EXIT_CODE: 0`.
4. Xuất Pre-layout netlist `sim/pre_layout/cell_inv.spice` đủ `ad/as/pd/ps/nrd/nrs` với `--tcl "set top_is_subckt 1"` (`logs/T11_cell_inv.log` L169–179):
   `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_inv.spice schematic/cell/cell_inv.sch'` → `EXIT_CODE: 0`.
5. Kiểm tra cơ chế tìm symbol phân cấp (`logs/T11_cell_inv.log` L180–267):
   - Đọc `xschemrc` L802–804 thấy biến môi trường `XSCHEM_USER_LIBRARY_PATH` được cộng vào `XSCHEM_LIBRARY_PATH`.
   - Bổ sung `XSCHEM_USER_LIBRARY_PATH=/foss/designs/schematic:/foss/designs` vào `scripts/run_eda.sh` (L38, L68) để cả chế độ headless và `--gui` tự tìm thấy symbol `cell/*.sym`, `slice/*.sym`, `top/*.sym`.
   - Tạo `sim/tb/tb_inv_hier.sch` đặt 1 instance `cell/cell_inv.sym` nối 4 chân `A, Y, VDD, GND`.
   - Chạy `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" -o sim/pre_layout -N tb_inv_hier_check.spice sim/tb/tb_inv_hier.sch'` → `EXIT_CODE: 0`, xuất `sim/pre_layout/tb_inv_hier_check.spice` (`729` B).
6. Cập nhật `sim/tb/tb_inv.spice` dùng `sim/pre_layout/cell_inv.spice` (bản đầy đủ `ad/as/pd/ps/nrd/nrs`), bổ sung `.meas tran` cho `tpd`, `tr`, `tf`, và chạy Ngspice (`logs/T11_cell_inv.log` L268–313):
   `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice'` → `EXIT_CODE: 0`.
7. Ghi chuẩn xuất netlist vào `STATE.md`, cập nhật `TASKS.md` (`T10 → [x]`, `T11 → [R]`), `CHANGELOG.md`, viết `reports/RR_T11.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `verification/lvs/cell_inv_sch.spice` (`238` B) |
| Tạo | `sim/tb/tb_inv_hier.sch` |
| Tạo | `sim/pre_layout/tb_inv_hier_check.spice` (`729` B) |
| Tạo | `logs/T11_cell_inv.log` (`313`+ dòng) |
| Tạo | `logs/T11_ngspice.log` (`27` dòng) |
| Tạo | `reports/RR_T11.md` |
| Sửa | `scripts/run_eda.sh` (thêm `XSCHEM_USER_LIBRARY_PATH=/foss/designs/schematic:/foss/designs`) |
| Sửa | `sim/pre_layout/cell_inv.spice` (bản `top_is_subckt=1` đủ `ad/as/pd/ps/nrd/nrs`) |
| Sửa | `sim/tb/tb_inv.spice`, `sim/pre_layout/tb_inv_wave.dat` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_inv.spice` (`logs/T11_cell_inv.log` L172–179):
```spice
** sch_path: /foss/designs/schematic/cell/cell_inv.sch
.subckt cell_inv A Y VDD GND
*.PININFO VDD:B A:I Y:O GND:B
XMp Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn Y A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends
```

Nội dung nguyên văn `verification/lvs/cell_inv_sch.spice` (`logs/T11_cell_inv.log` L163–168):
```spice
** sch_path: /foss/designs/schematic/cell/cell_inv.sch
.subckt cell_inv A Y VDD GND
*.PININFO VDD:B A:I Y:O GND:B
XMp Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn Y A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
.ends
```

Nội dung nguyên văn `sim/pre_layout/tb_inv_hier_check.spice` (`logs/T11_cell_inv.log` L244–267):
```spice
** sch_path: /foss/designs/sim/tb/tb_inv_hier.sch
**.subckt tb_inv_hier A Y VDD GND
*.ipin A
*.opin Y
*.iopin VDD
*.iopin GND
X1 A Y VDD GND cell_inv
**.ends

* expanding   symbol:  cell/cell_inv.sym # of pins=4
** sym_path: /foss/designs/schematic/cell/cell_inv.sym
** sch_path: /foss/designs/schematic/cell/cell_inv.sch
.subckt cell_inv A Y VDD GND
*.iopin VDD
*.ipin A
*.opin Y
*.iopin GND
XMp Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn Y A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
.ends

.end
```

Nội dung nguyên văn `logs/T11_ngspice.log` (L1–27):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t11 testbench: cell_inv full characterization (sky130a corner tt, pre-layout with ad/as/pd/ps/nrd/nrs)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 5026

  Measurements for Transient Analysis

vout_high_init      =  1.80000e+00
vout_low            =  1.21631e-06
vout_high           =  1.80000e+00
tphl                =  7.93875e-11 targ=  5.12939e-09 trig=  5.05000e-09
tplh                =  9.22868e-11 targ=  2.52423e-08 trig=  2.51500e-08
tpd                 =  8.58372e-11
tr                  =  1.45768e-10 targ=  2.53325e-08 trig=  2.51867e-08
tf                  =  9.96689e-11 targ=  5.18402e-09 trig=  5.08435e-09

ngspice-46 done
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | Điều kiện / cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `vout_high_init` | `1.80000e+00` V | `FIND v(Y) AT=4n` (`A=0`) | `logs/T11_ngspice.log` (L18) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `vout_low` | `1.21631e-06` V | `FIND v(Y) AT=24n` (`A=1.8 V`) | `logs/T11_ngspice.log` (L19) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `vout_high` | `1.80000e+00` V | `FIND v(Y) AT=44n` (`A=0`) | `logs/T11_ngspice.log` (L20) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `tphl` | `7.93875e-11` s (`79.3875 ps`) | `TRIG v(A) VAL=0.9 RISE=1` (`5.05000e-09` s) → `TARG v(Y) VAL=0.9 FALL=1` (`5.12939e-09` s) | `logs/T11_ngspice.log` (L21) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `tplh` | `9.22868e-11` s (`92.2868 ps`) | `TRIG v(A) VAL=0.9 FALL=1` (`2.51500e-08` s) → `TARG v(Y) VAL=0.9 RISE=1` (`2.52423e-08` s) | `logs/T11_ngspice.log` (L22) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `tpd` | `8.58372e-11` s (`85.8372 ps`) | `PARAM='(tphl+tplh)/2'` | `logs/T11_ngspice.log` (L23) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `tr` | `1.45768e-10` s (`145.768 ps`) | `TRIG v(Y) VAL=0.18 RISE=1` (`2.51867e-08` s) → `TARG v(Y) VAL=1.62 RISE=1` (`2.53325e-08` s) | `logs/T11_ngspice.log` (L24) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |
| `tf` | `9.96689e-11` s (`99.6689 ps`) | `TRIG v(Y) VAL=1.62 FALL=1` (`5.08435e-09` s) → `TARG v(Y) VAL=0.18 FALL=1` (`5.18402e-09` s) | `logs/T11_ngspice.log` (L25) | `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/pre_layout/tb_inv_hier_check.spice` xuất từ `sim/tb/tb_inv_hier.sch` (`EXIT_CODE: 0`) chứng minh `cell_inv.sym` nối đúng 4 chân (`A, Y, VDD, GND`) tới `cell_inv.sch` và sinh `.subckt cell_inv` đủ `ad/as/pd/ps/nrd/nrs` | Có (`sim/pre_layout/tb_inv_hier_check.spice`, `logs/T11_cell_inv.log` L240–267) | `X1 A Y VDD GND cell_inv`, `* expanding symbol: cell/cell_inv.sym # of pins=4` |
| Đủ 2 netlist: `sim/pre_layout/cell_inv.spice` (đủ `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_inv_sch.spice` (`lvs_netlist=1`, sẵn sàng cho LVS) | Có (`sim/pre_layout/cell_inv.spice`, `verification/lvs/cell_inv_sch.spice`, `logs/T11_cell_inv.log` L160–179) | `set top_is_subckt 1` vs `set lvs_netlist 1` |
| Ngspice chạy `sim/tb/tb_inv.spice` `EXIT_CODE: 0`, bảng chân trị khớp 100% (`vout_low < 0.1 V`, `vout_high > 1.7 V`), `logs/T11_ngspice.log` đủ 5 số đo dương (`tphl`, `tplh`, `tpd`, `tr`, `tf`) kèm `trig`/`targ` | Có (`logs/T11_ngspice.log` L18–25, `logs/T11_cell_inv.log` L268–313) | `vout_low=1.21631e-06 V`, `vout_high=1.80000e+00 V`; `tphl=79.39 ps`, `tplh=92.29 ps`, `tpd=85.84 ps`, `tr=145.77 ps`, `tf=99.67 ps` |
| Chuẩn xuất netlist ghi vào `STATE.md`; `TASKS.md` (`T10 → [x]`, `T11 → [R]`), `CHANGELOG.md`, `reports/RR_T11.md` khớp 100% log và commit Git sạch | Có (`STATE.md`, `TASKS.md`, `CHANGELOG.md`, `reports/RR_T11.md`) | Gắn `pass-T10`, commit sạch ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Lượt đầu xuất `sim/tb/tb_inv_hier.sch` dùng đường dẫn tương đối `{../../schematic/cell/cell_inv.sym}` trả về `EXIT_CODE: 10` (`logs/T11_cell_inv.log` L194–206):
  ```text
  *  X1 -  cell_inv  IS MISSING !!!!
  ```
  Nguyên nhân: Xschem tìm symbol theo `XSCHEM_LIBRARY_PATH`, không theo đường dẫn tương đối của `.sch` con. Đã xử lý triệt để bằng cách cấu hình `XSCHEM_USER_LIBRARY_PATH=/foss/designs/schematic:/foss/designs` trong `scripts/run_eda.sh` (theo hỗ trợ sẵn có tại `$PDKPATH/libs.tech/xschem/xschemrc` L802–804) và dùng `{cell/cell_inv.sym}` trong `sim/tb/tb_inv_hier.sch`; lượt chạy lại đạt `EXIT_CODE: 0` (`logs/T11_cell_inv.log` L240–267).
- Cảnh báo chuẩn SKY130 trong `logs/T11_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Chuẩn xuất 2 đường netlist đã chốt trong `STATE.md`: `--tcl "set top_is_subckt 1"` cho `sim/pre_layout/<cell>.spice` và `--tcl "set lvs_netlist 1"` cho `verification/lvs/<cell>_sch.spice`; sẵn sàng áp dụng đồng nhất cho `T12–T18`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit 7dae3e180f1880a4a809a3b6ec1338c474dfe91e
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 23:17:21 +07 2026 +0700

    T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS

 CHANGELOG.md                           |    3 +
 INBOX.md                               |   62 +
 STATE.md                               |   24 +-
 TASKS.md                               |   15 +-
 logs/T10_inv.log                       |   35 +
 logs/T11_cell_inv.log                  |  314 ++
 logs/T11_ngspice.log                   |   27 +
 reports/RR_T10.md                      |   31 +-
 reports/RR_T11.md                      |  154 +
 scripts/run_eda.sh                     |    2 +
 sim/pre_layout/cell_inv.spice          |    6 +-
 sim/pre_layout/tb_inv_hier_check.spice |   24 +
 sim/pre_layout/tb_inv_wave.dat         | 5714 ++++++++++++++++----------------
 sim/tb/tb_inv.spice                    |   13 +-
 sim/tb/tb_inv_hier.sch                 |   15 +
 verification/lvs/cell_inv_sch.spice    |    6 +
 16 files changed, 3563 insertions(+), 2882 deletions(-)
```
