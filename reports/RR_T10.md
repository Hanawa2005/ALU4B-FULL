# RUN REPORT – RR_T10

- Task ID: T10
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sat Nov 28 22:46:24 +07 2026 – Sat Nov 28 22:51:44 +07 2026
- Commit git: `f0af0213c4cf95d68029341c251353fdb20151c6` (`T10: schematic symbol cell_inv va mo phong transient`, 16 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Kiểm tra biến `lvs_netlist` trong `xschemrc`/Xschem, đường dẫn thư viện `iopin.sym`, cú pháp symbol `type=subcircuit`, và `matplotlib` trong container (`logs/T10_inv.log` L1–123):
   `./scripts/run_eda.sh 'grep -n "lvs_netlist" "$PDKPATH/libs.tech/xschem/xschemrc" || true; ...; python3 -c "import matplotlib; print(\"matplotlib:\", matplotlib.__version__)"'` → `EXIT_CODE: 0` (`matplotlib: 3.10.8`).
   `./scripts/run_eda.sh '...; grep -rn "lvs_netlist" /foss/tools/xschem/ 2>/dev/null | head -n 10'` → `EXIT_CODE: 0` (xác nhận `lvs_netlist` nằm tại `/foss/tools/xschem/share/xschem/xschem.tcl:11331` và `developer_info.html:1971`).
2. Tạo schematic mức transistor `schematic/cell/cell_inv.sch` (`pfet_01v8` `W=0.84, L=0.15, nf=1, mult=1` body→`VDD`; `nfet_01v8` `W=0.42, L=0.15, nf=1, mult=1` body→`GND`; 4 chân `VDD`, `A`, `Y`, `GND`) và symbol `schematic/cell/cell_inv.sym` (`type=subcircuit`, 4 chân khớp tên `A`, `Y`, `VDD`, `GND`).
3. Xuất SPICE subcircuit từ Xschem (`logs/T10_inv.log` L124–135):
   `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o sim/pre_layout -N cell_inv.spice schematic/cell/cell_inv.sch'` → `EXIT_CODE: 0`.
4. Tạo testbench `sim/tb/tb_inv.spice` (`.include "../pre_layout/cell_inv.spice"`, `.lib .../sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `Cload Y 0 10f`, `Vin A 0 PULSE(0 1.8 5n 100p 100p 20n 40n)`, `.tran 10p 50n`, `.meas tran`, `wrdata sim/pre_layout/tb_inv_wave.dat v(A) v(Y)`).
   - Lượt 1 (`logs/T10_inv.log` L136–174): lỗi `Fatal error: instance vgnd is a shorted VSRC` vì đặt `Vgnd GND 0 0` trong khi `GND` trùng nút `0` của SPICE.
   - Sửa `sim/tb/tb_inv.spice`: bỏ `Vgnd`, nối trực tiếp chân `GND` của `X1 A Y VDD 0 cell_inv` xuống `0`.
   - Lượt 2 (`logs/T10_inv.log` L175–225): `timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice'` → `EXIT_CODE: 0`.
5. Vẽ waveform PNG bằng Python (`matplotlib 3.10.8`) qua script `scripts/plot_t10_inv.py` (`logs/T10_inv.log` L226–230):
   `timeout 60 ./scripts/run_eda.sh 'python3 scripts/plot_t10_inv.py'` → `EXIT_CODE: 0`, xuất `reports/t10_inv_waveform.png` (`79687` B).
6. Cập nhật `TASKS.md` (`T10 → [R]`), `STATE.md`, `CHANGELOG.md`, viết `reports/RR_T10.md` và commit Git `"T10: schematic symbol cell_inv va mo phong transient"`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/cell/cell_inv.sch` |
| Tạo | `schematic/cell/cell_inv.sym` |
| Tạo | `sim/pre_layout/cell_inv.spice` (`238` B) |
| Tạo | `sim/tb/tb_inv.spice` |
| Tạo | `sim/pre_layout/tb_inv_wave.dat` (`246323` B, `5027` dòng) |
| Tạo | `scripts/plot_t10_inv.py` |
| Tạo | `reports/t10_inv_waveform.png` (`79687` B) |
| Tạo | `logs/T10_inv.log` (`230`+ dòng) |
| Tạo | `logs/T10_ngspice.log` (`24` dòng) |
| Tạo | `reports/RR_T10.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Nội dung nguyên văn `sim/pre_layout/cell_inv.spice` (`logs/T10_inv.log` L129–135):
```spice
** sch_path: /foss/designs/schematic/cell/cell_inv.sch
.subckt cell_inv A Y VDD GND
*.PININFO VDD:B A:I Y:O GND:B
XMp Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1
XMn Y A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1
.ends
```

Nội dung nguyên văn `logs/T10_ngspice.log` (L1–24):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t10 testbench: cell_inv transient & propagation delay (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 5026

  Measurements for Transient Analysis

vout_high_init      =  1.80000e+00
vout_low            =  1.21543e-06
vout_high           =  1.80000e+00
tphl                =  7.73389e-11 targ=  5.12734e-09 trig=  5.05000e-09
tplh                =  8.98878e-11 targ=  2.52399e-08 trig=  2.51500e-08

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_inv_wave.dat` (`logs/T10_inv.log` L220–225):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 246323 Nov 28 22:50 sim/pre_layout/tb_inv_wave.dat
 time            v(A)            v(Y)           
 0.00000000e+00  0.00000000e+00  1.79999999e+00 
 1.00000000e-13  0.00000000e+00  1.79999999e+00 
 2.00000000e-13  0.00000000e+00  1.79999999e+00 
 4.00000000e-13  0.00000000e+00  1.79999999e+00 
5027 sim/pre_layout/tb_inv_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | Điều kiện / cặp `trig`/`targ` | File nguồn | Lệnh |
|---|---|---|---|---|
| `vout_high_init` | `1.80000e+00` V | `FIND v(Y) AT=4n` (`A=0`) | `logs/T10_ngspice.log` (L18) | `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice` |
| `vout_low` | `1.21543e-06` V | `FIND v(Y) AT=24n` (`A=1.8 V`) | `logs/T10_ngspice.log` (L19) | `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice` |
| `vout_high` | `1.80000e+00` V | `FIND v(Y) AT=44n` (`A=0`) | `logs/T10_ngspice.log` (L20) | `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice` |
| `tphl` | `7.73389e-11` s (`77.3389 ps`) | `TRIG v(A) VAL=0.9 RISE=1` (`5.05000e-09` s) → `TARG v(Y) VAL=0.9 FALL=1` (`5.12734e-09` s) | `logs/T10_ngspice.log` (L21) | `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice` |
| `tplh` | `8.98878e-11` s (`89.8878 ps`) | `TRIG v(A) VAL=0.9 FALL=1` (`2.51500e-08` s) → `TARG v(Y) VAL=0.9 RISE=1` (`2.52399e-08` s) | `logs/T10_ngspice.log` (L22) | `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice` |
| Mẫu waveform | `5026` dòng dữ liệu (`246323` B) | `.tran 10p 50n`, `CL=10 fF`, `tt` | `sim/pre_layout/tb_inv_wave.dat`, `logs/T10_ngspice.log` (L14) | `wrdata sim/pre_layout/tb_inv_wave.dat v(A) v(Y)` |
| Ảnh waveform PNG | `79687` B | Đồ thị `V(A)` & `V(Y)` theo ns/V + ngưỡng `0.9 V` | `reports/t10_inv_waveform.png`, `logs/T10_inv.log` (L226–230) | `python3 scripts/plot_t10_inv.py` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/cell/cell_inv.sch` chỉ dùng transistor `pfet_01v8` (`W=0.84, L=0.15`) & `nfet_01v8` (`W=0.42, L=0.15`), `cell_inv.sym` đủ 4 chân `A, Y, VDD, GND` | Có (`schematic/cell/cell_inv.sch`, `schematic/cell/cell_inv.sym`) | `type=subcircuit`, `format="@name @pinlist @symname"` |
| `sim/pre_layout/cell_inv.spice` xuất tự động từ Xschem (>0 B), có `.subckt cell_inv` và `.ends` hợp lệ (không bị comment `**`), đúng 2 transistor theo `DECISIONS.md` | Có (`sim/pre_layout/cell_inv.spice`, `logs/T10_inv.log` L124–135) | `238` B, dùng `--tcl "set lvs_netlist 1"` |
| Ngspice chạy `sim/tb/tb_inv.spice` (`.include cell_inv.spice`, `sky130.lib.spice tt`, `VDD=1.8 V`, `CL=10 fF`) `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T10_inv.log` L175–192, `logs/T10_ngspice.log` L1–24) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 5026` |
| `logs/T10_ngspice.log` chứng minh `Vout` đảo đúng: `vout_low < 0.1 V`, `vout_high > 1.7 V`, `tphl`/`tplh` dương tại `0.9 V` kèm `trig`/`targ` | Có (`logs/T10_ngspice.log` L18–22) | `vout_low=1.21543e-06 V`, `vout_high=1.80000e+00 V`, `tphl=77.3389 ps`, `tplh=89.8878 ps` |
| File dữ liệu waveform, ảnh PNG, `TASKS.md` (`T10 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T10.md` và commit Git sạch | Có (`sim/pre_layout/tb_inv_wave.dat`, `reports/t10_inv_waveform.png`, `reports/RR_T10.md`) | Đã kiểm tra ảnh trực quan; chờ ghi `git log -n 1 --stat` sau commit |

## 6. Lỗi / cảnh báo (nguyên văn)
- Lượt 1 chạy `ngspice` gặp lỗi vì đặt `Vgnd GND 0 0` trong khi `GND` là nút `0` toàn cục của SPICE (`logs/T10_inv.log` L161–168):
  ```text
  Fatal error: instance vgnd is a shorted VSRC
  doAnalyses: operation not supported
  run simulation(s) aborted
  ```
  Đã khắc phục bằng cách bỏ nguồn `Vgnd` và nối trực tiếp chân `GND` của `X1` xuống `0` trong `sim/tb/tb_inv.spice`; lượt 2 chạy sạch không còn lỗi (`logs/T10_ngspice.log`).
- Cảnh báo vô hại chuẩn của mô hình PDK SKY130 trong `logs/T10_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- Ghi chú kỹ thuật về `lvs_netlist`: biến Tcl `lvs_netlist` nằm trong `/foss/tools/xschem/share/xschem/xschem.tcl:11331` (`set_ne lvs_netlist 0`), không nằm trong `$PDKPATH/libs.tech/xschem/xschemrc`. Khi bật `--tcl "set lvs_netlist 1"`, Xschem xuất `.subckt cell_inv A Y VDD GND` không bị comment `**`, nhưng lược bỏ tham số hình học `ad/as/pd/ps/nrd/nrs` trên từng MOSFET (chỉ giữ `L=0.15 W=0.84 nf=1` và `L=0.15 W=0.42 nf=1`). Nhờ vậy `tphl` (`77.34 ps`) / `tplh` (`89.89 ps`) hơi khác `T01` (`79.39 ps` / `92.29 ps`) do T01 dùng `ad/as/pd/ps` mặc định của Xschem khi `lvs_netlist=0`. Xin Gemini xác nhận có tiếp tục giữ chuẩn `--tcl "set lvs_netlist 1"` cho `T11–T18` hay cần thêm cờ để xuất kèm `ad/as` cho pre-layout.
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit f0af0213c4cf95d68029341c251353fdb20151c6
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 22:51:44 2026 +0700

    T10: schematic symbol cell_inv va mo phong transient

 CHANGELOG.md                   |    8 +-
 INBOX.md                       |   85 +-
 STATE.md                       |   24 +-
 TASKS.md                       |   19 +-
 logs/T02_gui_check.log         |   53 +
 logs/T10_inv.log               |  231 ++
 logs/T10_ngspice.log           |   24 +
 reports/RR_T02.md              |   26 +-
 reports/RR_T10.md              |  122 +
 reports/t10_inv_waveform.png   |  Bin 0 -> 79687 bytes
 schematic/cell/cell_inv.sch    |   40 +
 schematic/cell/cell_inv.sym    |   27 +
 scripts/plot_t10_inv.py        |   69 +
 sim/pre_layout/cell_inv.spice  |    6 +
 sim/pre_layout/tb_inv_wave.dat | 5027 ++++++++++++++++++++++++++++++++++++++++
 sim/tb/tb_inv.spice            |   37 +
 16 files changed, 5777 insertions(+), 21 deletions(-)
```
