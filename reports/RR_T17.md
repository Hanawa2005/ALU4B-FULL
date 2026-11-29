# RUN REPORT – RR_T17

- Task ID: T17
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 12:52:34 +07 2026 – Sun Nov 29 12:57:40 +07 2026
- Commit git: `d8525aecb78f117349e95e0ad728ca9c538a5f1f` (`T17: schematic symbol slice_alu1b va mo phong du 8 phep`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T16 | PASS` + Task Card `T17` vào `INBOX.md`, gắn tag `pass-T16` trên commit `34f37e77ac432f6836fbee476e68fe40d27a0a02`.
2. Kiểm tra `devices/lab_pin.sym` trong container (`./scripts/run_eda.sh 'cat /foss/tools/xschem/share/xschem/xschem_library/devices/lab_pin.sym'`) → `EXIT_CODE: 0`.
3. Tạo schematic phân cấp `schematic/slice/slice_alu1b.sch` ghép hoàn toàn từ 6 cell đã PASS (`Xxor_b` + `Xfa`; `Xnand_and+Xinv_and`, `Xnor_or+Xinv_or`, `Xxor_log`, `Xinv_not`; cây MUX 8:1 `6× cell_mux2`; buffer 2 tầng `Xbuf1+Xbuf2`), đủ 15 chân ngoài `A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND`, và symbol `schematic/slice/slice_alu1b.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`).
4. Xuất 2 netlist chuẩn từ Xschem (`logs/T17_slice_alu1b.log` L1–148):
   - Pre-layout: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N slice_alu1b.spice schematic/slice/slice_alu1b.sch'` → `EXIT_CODE: 0` (`4999` B).
   - LVS: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N slice_alu1b_sch.spice schematic/slice/slice_alu1b.sch'` → `EXIT_CODE: 0` (`3557` B).
5. Tạo testbench `sim/tb/tb_slice_alu1b.spice` (`.include "../pre_layout/slice_alu1b.spice"`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `Vdd VDD 0 1.8`, `Xinv_s0/s1/s2` dùng `cell_inv`, `Xalu ... slice_alu1b`, `CloadRes Result 0 10f`, `CloadCout Cout 0 10f`, 17 vector `20 ns`/vector = `340 ns`, `tr=tf=100 ps`, `.tran 20p 340n`, `.meas tran`, `wrdata sim/pre_layout/tb_slice_alu1b_wave.dat`).
6. Chạy mô phỏng Ngspice (`logs/T17_slice_alu1b.log` L149–216):
   `timeout 180 ./scripts/run_eda.sh 'ngspice -b -o logs/T17_ngspice.log sim/tb/tb_slice_alu1b.spice'` → `EXIT_CODE: 0`.
7. Viết `reports/RR_T17.md`, cập nhật `TASKS.md` (`T16 → [x]`, `T17 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `schematic/slice/slice_alu1b.sch` |
| Tạo | `schematic/slice/slice_alu1b.sym` |
| Tạo | `sim/pre_layout/slice_alu1b.spice` (`4999` B) |
| Tạo | `verification/lvs/slice_alu1b_sch.spice` (`3557` B) |
| Tạo | `sim/tb/tb_slice_alu1b.spice` |
| Tạo | `sim/pre_layout/tb_slice_alu1b_wave.dat` (`3027585` B, `17105` dòng) |
| Tạo | `logs/T17_slice_alu1b.log` (`216`+ dòng) |
| Tạo | `logs/T17_ngspice.log` (`41` dòng) |
| Tạo | `reports/RR_T17.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log và netlist, không diễn giải)
Khối `.subckt slice_alu1b` trong `sim/pre_layout/slice_alu1b.spice` (`logs/T17_slice_alu1b.log` L5–23):
```spice
** sch_path: /foss/designs/schematic/slice/slice_alu1b.sch
.subckt slice_alu1b A B Cin A_prev A_next S0 S1 S2 S0B S1B S2B Result Cout VDD GND
*.PININFO VDD:B GND:B A:I B:I Cin:I A_prev:I A_next:I S0:I S1:I S2:I S0B:I S1B:I S2B:I Result:O Cout:O
Xxor_b B S0 B_mod VDD GND cell_xor2
Xfa A B_mod Cin sum_i Cout VDD GND cell_fa
Xnand_and A B and_n VDD GND cell_nand2
Xinv_and and_n y_and VDD GND cell_inv
Xnor_or A B or_n VDD GND cell_nor2
Xinv_or or_n y_or VDD GND cell_inv
Xxor_log A B y_xor VDD GND cell_xor2
Xinv_not A y_not VDD GND cell_inv
Xmux_01 y_and y_or S0 S0B m0_1 VDD GND cell_mux2
Xmux_10 y_xor y_not S0 S0B m0_2 VDD GND cell_mux2
Xmux_11 A_prev A_next S0 S0B m0_3 VDD GND cell_mux2
Xmux_l2_0 sum_i m0_1 S1 S1B m1_0 VDD GND cell_mux2
Xmux_l2_1 m0_2 m0_3 S1 S1B m1_1 VDD GND cell_mux2
Xmux_l3 m1_0 m1_1 S2 S2B mux_out VDD GND cell_mux2
Xbuf1 mux_out buf_n VDD GND cell_inv
Xbuf2 buf_n Result VDD GND cell_inv
.ends
```

Nội dung nguyên văn `logs/T17_ngspice.log` (L1–41):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t17 testbench: slice_alu1b (1-bit alu slice) all 8 operations (sky130a corner tt)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 17104

  Measurements for Transient Analysis

res_v00             =  1.80000e+00
cout_v00            =  4.86521e-06
res_v01             =  1.80000e+00
cout_v01            =  1.80000e+00
res_v02             =  1.80000e+00
cout_v02            =  1.80000e+00
res_v03             =  1.21650e-06
cout_v03            =  1.80000e+00
res_v04             =  1.80000e+00
cout_v04            =  5.75686e-06
res_v05             =  1.80000e+00
res_v06             =  1.24636e-06
res_v07             =  1.80000e+00
res_v08             =  1.24657e-06
res_v09             =  1.80000e+00
res_v10             =  1.21611e-06
res_v11             =  1.80000e+00
res_v12             =  1.80000e+00
res_v13             =  1.21604e-06
res_v14             =  1.80000e+00
res_v15             =  1.80000e+00
res_v16             =  1.21601e-06

ngspice-46 done
```

Đầu file `sim/pre_layout/tb_slice_alu1b_wave.dat` (`logs/T17_slice_alu1b.log` L210–216):
```text
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 3027585 Nov 29 12:56 sim/pre_layout/tb_slice_alu1b_wave.dat
 time            v(S2)           v(S1)           v(S0)           v(A)            v(B)            v(Cin)          v(A_prev)       v(A_next)       v(Result)       v(Cout)        
 0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.80000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.79999999e+00  4.86520690e-06 
 2.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.80000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.79999999e+00  4.86520690e-06 
 4.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.80000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.79999999e+00  4.86520690e-06 
 8.00000000e-13  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.80000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  0.00000000e+00  1.79999999e+00  4.86520690e-06 
17105 sim/pre_layout/tb_slice_alu1b_wave.dat
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
### Đếm thiết bị từ netlist `sim/pre_layout/slice_alu1b.spice`
| Cell con | Số instance trong `slice_alu1b` | Tên instance | MOSFET / instance | Tổng MOSFET | File nguồn |
|---|---|---|---|---|---|
| `cell_inv` | `5` | `Xinv_and, Xinv_or, Xinv_not, Xbuf1, Xbuf2` | `2` | `10` | `sim/pre_layout/slice_alu1b.spice` (L7, L9, L11, L18, L19) |
| `cell_nand2` | `1` | `Xnand_and` | `4` | `4` | `sim/pre_layout/slice_alu1b.spice` (L6) |
| `cell_nor2` | `1` | `Xnor_or` | `4` | `4` | `sim/pre_layout/slice_alu1b.spice` (L8) |
| `cell_xor2` | `2` | `Xxor_b, Xxor_log` | `16` | `32` | `sim/pre_layout/slice_alu1b.spice` (L4, L10) |
| `cell_mux2` | `6` | `Xmux_01, Xmux_10, Xmux_11, Xmux_l2_0, Xmux_l2_1, Xmux_l3` | `4` | `24` | `sim/pre_layout/slice_alu1b.spice` (L12–17) |
| `cell_fa` | `1` | `Xfa` | `44` | `44` | `sim/pre_layout/slice_alu1b.spice` (L5) |
| **Tổng `slice_alu1b`** | **16** | — | — | **118 MOSFET** | — |

### Bảng kiểm chứng 8 phép (expected vs actual)
| Vector | Phép (`S2 S1 S0`) | Ngõ vào `(A, B, Cin, A_prev, A_next)` | Thời điểm | Kỳ vọng `Result` | Thực đo `v(Result)` | Kỳ vọng `Cout` | Thực đo `v(Cout)` | File nguồn |
|---|---|---|---|---|---|---|---|---|
| `V00` | `ADD (000)` | `(1, 0, 0, 0, 0)` | `19n` | `1` (`>1.7 V`) | `1.80000e+00` V | `0` (`<0.1 V`) | `4.86521e-06` V | `logs/T17_ngspice.log` (L18–19) |
| `V01` | `ADD (000)` | `(1, 1, 1, 0, 0)` | `39n` | `1` (`>1.7 V`) | `1.80000e+00` V | `1` (`>1.7 V`) | `1.80000e+00` V | `logs/T17_ngspice.log` (L20–21) |
| `V02` | `SUB (001)` | `(1, 0, 1, 0, 0)` | `59n` | `1` (`>1.7 V`) | `1.80000e+00` V | `1` (`>1.7 V`) | `1.80000e+00` V | `logs/T17_ngspice.log` (L22–23) |
| `V03` | `SUB (001)` | `(1, 1, 1, 0, 0)` | `79n` | `0` (`<0.1 V`) | `1.21650e-06` V | `1` (`>1.7 V`) | `1.80000e+00` V | `logs/T17_ngspice.log` (L24–25) |
| `V04` | `SUB (001)` | `(0, 1, 1, 0, 0)` | `99n` | `1` (`>1.7 V`) | `1.80000e+00` V | `0` (`<0.1 V`) | `5.75686e-06` V | `logs/T17_ngspice.log` (L26–27) |
| `V05` | `AND (010)` | `(1, 1, 0, 0, 0)` | `119n` | `1` (`>1.7 V`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L28) |
| `V06` | `AND (010)` | `(1, 0, 0, 0, 0)` | `139n` | `0` (`<0.1 V`) | `1.24636e-06` V | *(thô)* | — | `logs/T17_ngspice.log` (L29) |
| `V07` | `OR  (011)` | `(0, 1, 0, 0, 0)` | `159n` | `1` (`>1.7 V`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L30) |
| `V08` | `OR  (011)` | `(0, 0, 0, 0, 0)` | `179n` | `0` (`<0.1 V`) | `1.24657e-06` V | *(thô)* | — | `logs/T17_ngspice.log` (L31) |
| `V09` | `XOR (100)` | `(1, 0, 0, 0, 0)` | `199n` | `1` (`>1.7 V`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L32) |
| `V10` | `XOR (100)` | `(1, 1, 0, 0, 0)` | `219n` | `0` (`<0.1 V`) | `1.21611e-06` V | *(thô)* | — | `logs/T17_ngspice.log` (L33) |
| `V11` | `NOT (101)` | `(0, 0, 0, 0, 0)` | `239n` | `1` (`>1.7 V`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L34) |
| `V12` | `NOT (101)` | `(0, 1, 0, 0, 0)` | `259n` | `1` (`>1.7 V`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L35) |
| `V13` | `NOT (101)` | `(1, 0, 0, 0, 0)` | `279n` | `0` (`<0.1 V`) | `1.21604e-06` V | *(thô)* | — | `logs/T17_ngspice.log` (L36) |
| `V14` | `SHL (110)` | `(0, 0, 0, 1, 0)` | `299n` | `1` (`=A_prev`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L37) |
| `V15` | `SHR (111)` | `(0, 0, 0, 0, 1)` | `319n` | `1` (`=A_next`) | `1.80000e+00` V | *(thô)* | — | `logs/T17_ngspice.log` (L38) |
| `V16` | `SHR (111)` | `(1, 0, 0, 1, 0)` | `339n` | `0` (`=A_next`) | `1.21601e-06` V | *(thô)* | — | `logs/T17_ngspice.log` (L39) |

*(Lệnh chạy: `ngspice -b -o logs/T17_ngspice.log sim/tb/tb_slice_alu1b.spice`.)*

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `schematic/slice/slice_alu1b.sch` ghép hoàn toàn từ 6 cell đã PASS (`118` MOSFET); `slice_alu1b.sym` đủ 15 chân khớp tên | Có (`schematic/slice/slice_alu1b.sch`, `schematic/slice/slice_alu1b.sym`, `sim/pre_layout/slice_alu1b.spice`) | `16` instance con, `118` MOSFET |
| `sim/pre_layout/slice_alu1b.spice` (`top_is_subckt=1`) và `verification/lvs/slice_alu1b_sch.spice` (`lvs_netlist=1`) đều xuất tự động `EXIT_CODE: 0`, mở rộng đủ 6 cell con, không `IS MISSING`/nút nổi | Có (`sim/pre_layout/slice_alu1b.spice`, `verification/lvs/slice_alu1b_sch.spice`, `logs/T17_slice_alu1b.log` L1–148) | `4999` B & `3557` B |
| Ngspice chạy `sim/tb/tb_slice_alu1b.spice` `EXIT_CODE: 0`, không lỗi model/convergence | Có (`logs/T17_slice_alu1b.log` L149–216, `logs/T17_ngspice.log` L1–41) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 17104` |
| `100%` vector phủ đủ 8 phép (`ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`) khớp kỳ vọng (`< 0.1 V` / `> 1.7 V`) | Có (`logs/T17_ngspice.log` L18–39) | Tất cả 17/17 vector đạt `1.80000e+00 V` hoặc `≤ 5.75686e-06 V` |
| `sim/pre_layout/tb_slice_alu1b_wave.dat > 0` B; đã gắn `pass-T16`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T17.md` và commit sạch | Có (`sim/pre_layout/tb_slice_alu1b_wave.dat`, `reports/RR_T17.md`) | `3027585` B, `17105` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi khi xuất netlist hay chạy mô phỏng.
- Cảnh báo chuẩn SKY130 trong `logs/T17_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Sẵn sàng sang `T18` ghép 4 slice thành `top_alu4` kèm mạch gating `Cout = 0` khi không phải `ADD/SUB` và inverter tạo `S0B, S1B, S2B` dùng chung ở mức top.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit d8525aecb78f117349e95e0ad728ca9c538a5f1f
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 12:57:40 2026 +0700

    T17: schematic symbol slice_alu1b va mo phong du 8 phep

 CHANGELOG.md                           |     3 +
 INBOX.md                               |    85 +
 STATE.md                               |    22 +-
 TASKS.md                               |    14 +-
 logs/T16_cell_fa.log                   |    33 +
 logs/T17_ngspice.log                   |    41 +
 logs/T17_slice_alu1b.log               |   216 +
 reports/RR_T16.md                      |    30 +-
 reports/RR_T17.md                      |   167 +
 schematic/slice/slice_alu1b.sch        |   143 +
 schematic/slice/slice_alu1b.sym        |    60 +
 sim/pre_layout/slice_alu1b.spice       |   105 +
 sim/pre_layout/tb_slice_alu1b_wave.dat | 17105 +++++++++++++++++++++++++++++++
 sim/tb/tb_slice_alu1b.spice            |    86 +
 verification/lvs/slice_alu1b_sch.spice |    91 +
 15 files changed, 18184 insertions(+), 17 deletions(-)
```
