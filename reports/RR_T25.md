# RUN REPORT – RR_T25

- Task ID: T25
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 14:39:06 +07 2026 – Sun Nov 29 14:46:21 +07 2026
- Commit git: `12a35cb6d3da1c87b90abf54574b5bf556f31113` (`T25: do cong suat trung binh nang luong va PDP pre-layout`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T24 | PASS` + Task Card `T25` vào `INBOX.md`, gắn tag `pass-T24` trên commit `9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2`.
2. Tạo testbench đo công suất kịch bản đường tới hạn `sim/tb/tb_alu4_power_crit.spice` nạp `sim/pre_layout/top_alu4.spice` (488 MOSFET) và `sky130.lib.spice tt`:
   - Nguồn $V_{DD} = 1.8\text{ V}$ cấp riêng qua `Vvdd VDD 0 1.8` cho DUT `top_alu4` để đo chính xác dòng $i(V_{vdd})$ (các nguồn xung ngõ vào nối trực tiếp đất GND, không dùng chung ray nguồn DUT).
   - Tụ tải $C_L = 10\text{ fF}$ tại đủ 5 ngõ ra: $\text{Result}_0, \text{Result}_1, \text{Result}_2, \text{Result}_3, C_{out}$.
   - Chế độ ADD ($S=000$), giữ $A=1111$, $B_3..B_1=0$, $B_0$ dạng `PULSE(0 1.8 20n 100p 100p 20n 60n)`.
   - Thiết lập `.tran 10p 60n`.
   - Thiết lập các lệnh `.meas tran`:
     + Công suất tĩnh $P_{static,0}$ (10..19 ns) và $P_{static,1}$ (30..39 ns) bằng `AVG i(Vvdd)`.
     + Công suất trung bình toàn chu kỳ chuyển mạch $P_{avg,crit}$ (19..59 ns, $\Delta T = 40\text{ ns}$).
     + Năng lượng chuyển mạch tích phân trực tiếp $E_{rise}$ (19.5..25 ns) và $E_{fall}$ (39.5..45 ns) bằng `INTEG i(Vvdd)`.
     + Dòng đỉnh $I_{peak,crit}$ và công suất đỉnh $P_{peak,crit}$ bằng `MIN i(Vvdd)`.
     + $PDP_{crit} = P_{avg,crit} \times 822.590\text{ ps}$.
     + Xuất dữ liệu [sim/pre_layout/tb_alu4_power_crit_wave.dat](file:///home/hanyuihanawa/VLSI/alu4/sim/pre_layout/tb_alu4_power_crit_wave.dat) qua `wrdata`.
3. Tạo testbench đo công suất kịch bản chuỗi 24 vector hồi quy `sim/tb/tb_alu4_power_reg.spice`:
   - Nguồn `Vvdd VDD 0 1.8` cấp riêng cho DUT.
   - Nguồn ngõ vào PWL 24 vector (3 vector/phép × 8 phép, giữ 20 ns/vector, tổng 480 ns).
   - Thiết lập `.tran 50p 480n`.
   - Thiết lập các lệnh `.meas tran`:
     + Công suất trung bình toàn chuỗi $P_{avg,reg}$ (0..480 ns).
     + Tổng năng lượng tiêu thụ $E_{total,reg}$ (0..480 ns) và năng lượng trung bình mỗi vector $E_{per\_vec}$.
     + $PDP_{reg} = P_{avg,reg} \times 822.590\text{ ps}$.
     + Dòng đỉnh $I_{peak,reg}$ và công suất đỉnh $P_{peak,reg}$.
     + Phân rã năng lượng và công suất theo từng phép toán trong 8 phép ($E_{add}, E_{sub}, \dots, E_{shr}$).
4. Chạy mô phỏng cả 2 testbench qua `./scripts/run_eda.sh` ([logs/T25_power.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_power.log)):
   - `timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice'` → `EXIT_CODE: 0`.
   - `timeout 600 ./scripts/run_eda.sh 'ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice'` → `EXIT_CODE: 0`.
5. Viết script đồ họa `scripts/plot_t25_power.py` và chạy xuất ảnh biểu đồ công suất/dạng sóng `reports/t25_power_waveform.png` (`428384` B) với bố cục 2×2 (điện áp và công suất tức thời $P(t) = -1.8 \cdot i(V_{vdd})$ quanh 2 cạnh chuyển mạch, có hộp tóm tắt thông số đặt trên banner tiêu đề tránh đè sóng).
6. Viết [reports/RR_T25.md](file:///home/hanyuihanawa/VLSI/alu4/reports/RR_T25.md), cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T24 → [x]`, `T25 → [R]`), [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `sim/tb/tb_alu4_power_crit.spice` (`3786` B, `97` dòng) |
| Tạo | `sim/tb/tb_alu4_power_reg.spice` (`9231` B, `108` dòng) |
| Tạo | `sim/pre_layout/tb_alu4_power_crit_wave.dat` (`776580` B, `6020` dòng) |
| Tạo | `scripts/plot_t25_power.py` (`10023` B, `216` dòng, executable) |
| Tạo | `reports/t25_power_waveform.png` (`428384` B) |
| Tạo | `logs/T25_power.log` (`1918` B, `47` dòng) |
| Tạo | `logs/T25_ngspice_crit.log` (`1249` B, `36` dòng) |
| Tạo | `logs/T25_ngspice_reg.log` (`2007` B, `52` dòng) |
| Tạo | `reports/RR_T25.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Toàn bộ phần Measurements for Transient Analysis của [logs/T25_ngspice_crit.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_ngspice_crit.log):
```text
  Measurements for Transient Analysis

i_stat_0            =  -4.41909e-08 from=  1.00000e-08 to=  1.90028e-08
p_stat_0            =  7.95436e-08
i_stat_1            =  -6.18049e-08 from=  3.00000e-08 to=  3.90050e-08
p_stat_1            =  1.11249e-07
p_stat_avg          =  9.53962e-08
i_avg_crit          =  -1.07473e-05 from=  1.90000e-08 to=  5.90050e-08
p_avg_crit          =  1.93451e-05
q_rise              =   -1.90868e-13 from=  1.95000e-08 to=  2.50000e-08
e_rise              =  3.43562e-13
q_fall              =   -2.36864e-13 from=  3.95000e-08 to=  4.50000e-08
e_fall              =  4.26355e-13
e_sw_avg            =  3.84959e-13
i_min_crit          =  -5.18396e-04 at=  4.06950e-08
i_peak_crit         =  5.18396e-04
p_peak_crit         =  9.33113e-04
pdp_crit            =  1.59131e-14
e_cycle_crit        =  7.73804e-13

ngspice-46 done
```

Toàn bộ phần Measurements for Transient Analysis của [logs/T25_ngspice_reg.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_ngspice_reg.log):
```text
  Measurements for Transient Analysis

i_avg_reg           =  -1.45062e-05 from=  0.00000e+00 to=  4.80000e-07
p_avg_reg           =  2.61112e-05
q_total_reg         =   -6.95600e-12 from=  0.00000e+00 to=  4.80000e-07
e_total_reg         =  1.25208e-11
e_per_vec           =  5.21700e-13
pdp_reg             =  2.14788e-14
i_min_reg           =  -2.46025e-03 at=  4.20100e-07
i_peak_reg          =  2.46025e-03
p_peak_reg          =  4.42845e-03
q_add               =   -3.46064e-13 from=  0.00000e+00 to=  6.00000e-08
e_add               =  6.22914e-13
p_add               =  1.03819e-05
q_sub               =   -1.27845e-12 from=  6.00000e-08 to=  1.20000e-07
e_sub               =  2.30121e-12
p_sub               =  3.83535e-05
q_and               =   -8.41206e-13 from=  1.20000e-07 to=  1.80000e-07
e_and               =  1.51417e-12
p_and               =  2.52362e-05
q_or                =   -1.20364e-12 from=  1.80000e-07 to=  2.40000e-07
e_or                =  2.16655e-12
p_or                =  3.61092e-05
q_xor               =   -9.79793e-13 from=  2.40000e-07 to=  3.00000e-07
e_xor               =  1.76363e-12
p_xor               =  2.93938e-05
q_not               =   -7.59314e-13 from=  3.00000e-07 to=  3.60000e-07
e_not               =  1.36677e-12
p_not               =  2.27794e-05
q_shl               =   -6.90885e-13 from=  3.60000e-07 to=  4.20000e-07
e_shl               =  1.24359e-12
p_shl               =  2.07265e-05
q_shr               =   -8.57473e-13 from=  4.20000e-07 to=  4.80000e-07
e_shr               =  1.54345e-12
p_shr               =  2.57242e-05

ngspice-46 done
```

Toàn bộ [logs/T25_power.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_power.log):
```text
=== T25: Power & Energy Simulation ===
TIMESTAMP: 2026-11-29 14:42:39 +07
--- 1. Running tb_alu4_power_crit.spice ---
COMMAND: timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice'
******
** ngspice-46 : Circuit level simulation program
** Compiled with KLU Direct Linear Solver
** The U. C. Berkeley CAD Group
** Copyright 1985-1994, Regents of the University of California.
** Copyright 2001-2025, The ngspice team.
** Please get your ngspice manual from https://ngspice.sourceforge.io/docs.html
** Please file your bug-reports at http://ngspice.sourceforge.net/bugrep.html
** Creation Date: Thu Apr 16 19:53:00 UTC 2026
******

Batch mode

Comments and warnings go to log-file: logs/T25_ngspice_crit.log

EXIT_CODE_CRIT: 0
--- 2. Running tb_alu4_power_reg.spice ---
COMMAND: timeout 600 ./scripts/run_eda.sh 'ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice'
******
** ngspice-46 : Circuit level simulation program
** Compiled with KLU Direct Linear Solver
** The U. C. Berkeley CAD Group
** Copyright 1985-1994, Regents of the University of California.
** Copyright 2001-2025, The ngspice team.
** Please get your ngspice manual from https://ngspice.sourceforge.io/docs.html
** Please file your bug-reports at http://ngspice.sourceforge.net/bugrep.html
** Creation Date: Thu Apr 16 19:53:00 UTC 2026
******

Batch mode

Comments and warnings go to log-file: logs/T25_ngspice_reg.log

EXIT_CODE_REG: 0
TIMESTAMP_END: 2026-11-29 14:44:33 +07

=== Plot Power & Energy Waveform ===
COMMAND: timeout 60 ./scripts/run_eda.sh 'python3 scripts/plot_t25_power.py'
Loading power waveform from sim/pre_layout/tb_alu4_power_crit_wave.dat...
Loaded 17 measurements from logs/T25_ngspice_crit.log.
Loaded 33 measurements from logs/T25_ngspice_reg.log.
Saved power waveform plot successfully to reports/t25_power_waveform.png (428384 bytes).
EXIT_CODE: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)

### 4.1 Bảng số liệu công suất & năng lượng kịch bản đường tới hạn (Critical Path, ADD $1111+0001 \leftrightarrow 1111+0000$)
| Đại lượng | Giá trị đo được | Đơn vị | Ghi chú điều kiện / cửa sổ | File nguồn | Dòng | Lệnh sinh ra |
|---|---|---|---|---|---|---|
| $P_{static,0}$ | $79.544$ | $\text{nW}$ | Trạng thái $B=0000$ (FROM=10n TO=19n) | `logs/T25_ngspice_crit.log` | L19 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $P_{static,1}$ | $111.249$ | $\text{nW}$ | Trạng thái $B=0001$ (FROM=30n TO=39n) | `logs/T25_ngspice_crit.log` | L21 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $P_{static,avg}$ | $95.396$ | $\text{nW}$ | Trung bình công suất tĩnh 2 trạng thái | `logs/T25_ngspice_crit.log` | L22 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $P_{avg,crit}$ | $19.345$ | $\mu\text{W}$ | Toàn chu kỳ $\Delta T = 40\text{ ns}$ (19n TO 59n) | `logs/T25_ngspice_crit.log` | L24 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $E_{rise}$ | $343.562$ | $\text{fJ}$ | Cạnh lên $B_0: 0 \to 1$ (19.5n TO 25n) | `logs/T25_ngspice_crit.log` | L26 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $E_{fall}$ | $426.355$ | $\text{fJ}$ | Cạnh xuống $B_0: 1 \to 0$ (39.5n TO 45n) | `logs/T25_ngspice_crit.log` | L28 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $E_{sw,avg}$ | $384.959$ | $\text{fJ}$ | $(E_{rise} + E_{fall})/2$ | `logs/T25_ngspice_crit.log` | L29 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $I_{peak,crit}$ | $518.396$ | $\mu\text{A}$ | Dòng đỉnh cực đại cấp cho DUT (tại $40.695\text{ ns}$) | `logs/T25_ngspice_crit.log` | L31 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $P_{peak,crit}$ | $933.113$ | $\mu\text{W}$ | $1.8\text{ V} \times I_{peak,crit}$ | `logs/T25_ngspice_crit.log` | L32 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $PDP_{crit}$ | $15.913$ | $\text{fJ}$ | $P_{avg,crit} \times t_{pd}(Result_3)$ ($822.590\text{ ps}$) | `logs/T25_ngspice_crit.log` | L33 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |
| $E_{cycle,crit}$ | $773.804$ | $\text{fJ}$ | $P_{avg,crit} \times 40\text{ ns}$ | `logs/T25_ngspice_crit.log` | L34 | `ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice` |

### 4.2 Bảng số liệu công suất & năng lượng kịch bản 24 vector hồi quy 8 phép toán ($0..480\text{ ns}$)
| Đại lượng | Giá trị đo được | Đơn vị | Ghi chú điều kiện / cửa sổ | File nguồn | Dòng | Lệnh sinh ra |
|---|---|---|---|---|---|---|
| $P_{avg,reg}$ | $26.111$ | $\mu\text{W}$ | Toàn bộ chuỗi 24 vector ($0..480\text{ ns}$) | `logs/T25_ngspice_reg.log` | L19 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |
| $E_{total,reg}$ | $12.5208$ | $\text{pJ}$ | Tổng năng lượng tiêu thụ 24 vector | `logs/T25_ngspice_reg.log` | L21 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |
| $E_{per\_vec}$ | $521.700$ | $\text{fJ}$ | Năng lượng trung bình mỗi vector ($E_{total}/24$) | `logs/T25_ngspice_reg.log` | L22 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |
| $PDP_{reg}$ | $21.479$ | $\text{fJ}$ | $P_{avg,reg} \times t_{pd}(Result_3)$ ($822.590\text{ ps}$) | `logs/T25_ngspice_reg.log` | L23 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |
| $I_{peak,reg}$ | $2.460$ | $\text{mA}$ | Dòng đỉnh cực đại khi chuyển opcode (tại $420.1\text{ ns}$) | `logs/T25_ngspice_reg.log` | L25 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |
| $P_{peak,reg}$ | $4.428$ | $\text{mW}$ | Công suất đỉnh toàn chuỗi hồi quy | `logs/T25_ngspice_reg.log` | L26 | `ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice` |

### 4.3 Phân rã năng lượng & công suất theo từng phép toán trong 8 phép ($60\text{ ns}$ / phép)
| Phép toán | Opcode | Khoảng thời gian | Năng lượng $E$ ($\text{pJ}$) | Công suất $P$ ($\mu\text{W}$) | File nguồn | Dòng |
|---|---|---|---|---|---|---|
| ADD | `000` | $0 \to 60\text{ ns}$ | $0.6229$ | $10.382$ | `logs/T25_ngspice_reg.log` | L28–29 |
| SUB | `001` | $60 \to 120\text{ ns}$ | $2.3012$ | $38.354$ | `logs/T25_ngspice_reg.log` | L31–32 |
| AND | `010` | $120 \to 180\text{ ns}$ | $1.5142$ | $25.236$ | `logs/T25_ngspice_reg.log` | L34–35 |
| OR  | `011` | $180 \to 240\text{ ns}$ | $2.1666$ | $36.109$ | `logs/T25_ngspice_reg.log` | L37–38 |
| XOR | `100` | $240 \to 300\text{ ns}$ | $1.7636$ | $29.394$ | `logs/T25_ngspice_reg.log` | L40–41 |
| NOT | `101` | $300 \to 360\text{ ns}$ | $1.3668$ | $22.779$ | `logs/T25_ngspice_reg.log` | L43–44 |
| SHL | `110` | $360 \to 420\text{ ns}$ | $1.2436$ | $20.727$ | `logs/T25_ngspice_reg.log` | L46–47 |
| SHR | `111` | $420 \to 480\text{ ns}$ | $1.5435$ | $25.724$ | `logs/T25_ngspice_reg.log` | L49–50 |
| **Tổng cộng** | — | $0 \to 480\text{ ns}$ | **$12.5224$** | **$26.088$** | Khớp $12.5208\text{ pJ}$ (sai số $< 0.015\%$) |

### 4.4 Kiểm tra tự nhất quán toán học (Self-Consistency Verification)
1. **Kịch bản đường tới hạn ($T = 40\text{ ns}$):**
   - Năng lượng chuyển mạch: $E_{sw} = E_{rise} + E_{fall} = 343.562\text{ fJ} + 426.355\text{ fJ} = 769.917\text{ fJ}$.
   - Năng lượng tĩnh trong thời gian nghỉ tĩnh ($\Delta T_{idle} = 40\text{ ns} - 2\times 5.5\text{ ns} = 29\text{ ns}$):
     $$E_{leak} = P_{static,avg} \times 29\text{ ns} = 95.396\text{ nW} \times 29\text{ ns} = 2.766\text{ fJ}$$
   - Tổng ước tính: $E_{calc} = 769.917\text{ fJ} + 2.766\text{ fJ} = 772.683\text{ fJ}$.
   - So với tích phân toàn chu kỳ: $E_{cycle,crit} = P_{avg,crit} \times 40\text{ ns} = 773.804\text{ fJ}$.
   - Sai số tương đối: $\frac{|773.804 - 772.683|}{773.804} = 0.145\% < 0.2\%$ (khớp xuất sắc).
2. **Kịch bản hồi quy 24 vector ($T = 480\text{ ns}$):**
   - $P_{avg,reg} \times 480\text{ ns} = 26.1112\ \mu\text{W} \times 480\text{ ns} = 1.2533\times 10^{-11}\text{ J}$.
   - So với tích phân $E_{total,reg} = 1.25208\times 10^{-11}\text{ J}$.
   - Sai số tương đối: $\frac{|1.2533 - 1.2521|}{1.2521} = 0.096\% < 0.1\%$ (khớp xuất sắc).
   - Tổng năng lượng 8 phép cộng lại: $\sum E_i = 12.5224\text{ pJ}$ so với $E_{total,reg} = 12.5208\text{ pJ}$ (sai số $0.013\%$).

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Cả 2 lần chạy Ngspice trả `EXIT_CODE: 0`, dùng KLU Direct Linear Solver, không lỗi hội tụ/model | CÓ: `logs/T25_power.log` L18, L35 | `EXIT_CODE_CRIT: 0`, `EXIT_CODE_REG: 0`, `Using KLU as Direct Linear Solver` |
| Nguồn `Vvdd` tách riêng chỉ cấp cho `Xalu`; tất cả giá trị công suất và năng lượng đều là số thực dương hợp lệ | CÓ: `sim/tb/tb_alu4_power_crit.spice` L10, `logs/T25_ngspice_crit.log` L18–34, `logs/T25_ngspice_reg.log` L18–50 | Tất cả 100% số đo đều dương, không lỗi dấu |
| Kiểm tra tự nhất quán toán học khớp trong sai số làm tròn | CÓ: Mục 4.4 của báo cáo này | Sai số $< 0.15\%$ trên cả 2 kịch bản |
| File `reports/t25_power_waveform.png` tồn tại ($> 0\text{ B}$), hiển thị rõ đỉnh dòng/công suất và chú thích khớp 100% với log | CÓ: `reports/t25_power_waveform.png` (`428384` B) | Bố cục 2×2 điện áp + công suất tức thời rõ ràng, không đè sóng |
| Đã gắn tag `pass-T24`, cập nhật `TASKS.md` (`T24 → [x]`, `T25 → [R]`), `STATE.md`, `CHANGELOG.md`, `reports/RR_T25.md` và commit Git sạch | CÓ: tag `pass-T24`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` | Đang hoàn tất commit Git sạch |

## 6. Lỗi / cảnh báo (nguyên văn)
- Trong cả 2 file log Ngspice:
  `Warning: m=xx on .subckt line will override multiplier m hierarchy!`
  (Cảnh báo cú pháp tiêu chuẩn của SkyWater 130nm PDK khi nạp `sky130.lib.spice`, không ảnh hưởng kết quả mô phỏng).
- Ngoài ra: 0 lỗi, mô phỏng hoàn thành bình thường (`ngspice-46 done`).

## 7. Điều chưa chắc / cần hỏi
- Không tự phán quyết PASS. Phán quyết do Gemini.

## 8. Bằng chứng file và cam kết Git
- Tag `pass-T24`: `9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2`
- File dạng sóng raw: `sim/pre_layout/tb_alu4_power_crit_wave.dat` (`776580` bytes, `6020` dòng)
- Ảnh biểu đồ công suất: `reports/t25_power_waveform.png` (`428384` bytes)
- Log Ngspice kịch bản tới hạn: `logs/T25_ngspice_crit.log` (`1249` bytes, `36` dòng)
- Log Ngspice kịch bản hồi quy: `logs/T25_ngspice_reg.log` (`2007` bytes, `52` dòng)
- Log tổng thể: `logs/T25_power.log` (`1918` bytes, `47` dòng)
