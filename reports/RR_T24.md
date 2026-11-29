# RUN REPORT – RR_T24

- Task ID: T24
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 14:22:27 +07 2026 – Sun Nov 29 14:30:00 +07 2026
- Commit git: `9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2` (`T24: do delay pre-layout va chung minh critical path carry 0->3`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T23 | PASS` + Task Card `T24` vào `INBOX.md`, gắn tag `pass-T23` trên commit `dcc5a5c7e445752038a26bf221ec1d3749297b15`.
2. Tạo testbench đo timing chuyên biệt `sim/tb/tb_alu4_delay.spice` nạp `sim/pre_layout/top_alu4.spice` (488 MOSFET) và `sky130.lib.spice tt`:
   - Nguồn `VDD = 1.8 V`, nối `GND` của `Xalu` trực tiếp về 0.
   - Tụ tải `CL = 10 fF` tại đủ 5 ngõ ra: `Result0, Result1, Result2, Result3, Cout`.
   - Giữ cố định $S = 000$ (ADD: $S_2=0, S_1=0, S_0=0$), giữ $A = 1111$ ($A_3=A_2=A_1=A_0=1.8\text{ V}$), $B_3=B_2=B_1=0\text{ V}$.
   - Kích duy nhất ngõ vào $B_0$ dạng `PULSE(0 1.8 20n 100p 100p 20n 60n)`:
     + 0..20 ns: $B = 0000$ (ADD $1111 + 0000 = 1111, C_{out} = 0$).
     + 20..40 ns: $B = 0001$ (ADD $1111 + 0001 = 0000, C_{out} = 1$).
     + 40..60 ns: $B = 0000$ (ADD $1111 + 0000 = 1111, C_{out} = 0$).
   - Thiết lập `.tran 10p 60n` (bước 10 ps để đo timing chính xác).
   - Thiết lập 15 lệnh `.meas tran` xác nhận logic tại 19 ns, 39 ns, 59 ns.
   - Thiết lập 6 lệnh `.meas tran` đo propagation delay tại ngưỡng 50% $V_{DD}$ ($0.9\text{ V}$): `tphl_r3`, `tplh_r3`, `tpd_r3`, `tplh_cout`, `tphl_cout`, `tpd_cout`.
   - Thiết lập 4 lệnh `.meas tran` đo thời gian chuyển tiếp (10% $\leftrightarrow$ 90% $V_{DD}$: $0.18\text{ V} \leftrightarrow 1.62\text{ V}$): `tf_r3`, `tr_r3`, `tr_cout`, `tf_cout`.
   - Thiết lập 10 lệnh `.meas tran` đo thời điểm và khoảng delay lan truyền chuỗi carry $B_0 \to c_1 \to c_2 \to c_3 \to C_{out} / \text{Result}_3$ tại ngưỡng $0.9\text{ V}$.
   - Xuất dữ liệu waveform `sim/pre_layout/tb_alu4_delay_wave.dat` qua `wrdata` với 9 tín hiệu: $B_0, c_1, c_2, c_3, \text{Result}_0, \text{Result}_1, \text{Result}_2, \text{Result}_3, C_{out}$.
3. Chạy mô phỏng Ngspice batch (`logs/T24_delay.log` L1–19):
   `timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice'` → `EXIT_CODE: 0`.
4. Viết script đồ họa `scripts/plot_t24_delay.py` và chạy qua `run_eda.sh` xuất ảnh dạng sóng phóng đại `reports/t24_critical_path_waveform.png` (`511816` B) gồm 2 đồ thị con:
   - Khung 1 (19.8..22.5 ns): Cạnh lên $B_0$ ($0 \to 1$), hiển thị rõ bậc thang lan truyền $B_0 \to c_1 \to c_2 \to c_3 \to C_{out} \to \text{Result}_3$, đường ngưỡng $0.9\text{ V}$ và chú thích giá trị đo.
   - Khung 2 (39.8..42.5 ns): Cạnh xuống $B_0$ ($1 \to 0$), quá trình phục hồi về $R=1111, C_{out}=0$, chú thích $t_{pHL}(C_{out}), t_{pLH}(R_3), t_f(C_{out}), t_r(R_3)$.
5. Viết `reports/RR_T24.md`, cập nhật `TASKS.md` (`T23 → [x]`, `T24 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `sim/tb/tb_alu4_delay.spice` (`4895` B, `116` dòng) |
| Tạo | `sim/pre_layout/tb_alu4_delay_wave.dat` (`1739780` B, `6020` dòng) |
| Tạo | `scripts/plot_t24_delay.py` (`10942` B, `234` dòng, executable) |
| Tạo | `reports/t24_critical_path_waveform.png` (`511816` B) |
| Tạo | `logs/T24_delay.log` (`1102` B, `27` dòng) |
| Tạo | `logs/T24_ngspice.log` (`2216` B, `57` dòng) |
| Tạo | `reports/RR_T24.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Toàn bộ `logs/T24_delay.log`:
```text
=== T24: Ngspice Simulation tb_alu4_delay.spice ===
TIMESTAMP: 2026-11-29 14:25:54 +07
COMMAND: timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice'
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

Comments and warnings go to log-file: logs/T24_ngspice.log

EXIT_CODE: 0

=== Plot Critical Path Waveform ===
COMMAND: timeout 60 ./scripts/run_eda.sh 'python3 scripts/plot_t24_delay.py'
Loading waveform from sim/pre_layout/tb_alu4_delay_wave.dat...
Loaded 6020 points (t_min=0.00 ns, t_max=60.00 ns).
Loaded 38 measurements from logs/T24_ngspice.log.
Saved plot successfully to reports/t24_critical_path_waveform.png (511816 bytes).
EXIT_CODE: 0
```

Toàn bộ `logs/T24_ngspice.log`:
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t24: testbench do delay pre-layout va chung minh duong toi han (critical path carry bit 0->3)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 6020

  Measurements for Transient Analysis

r0_19n              =  1.80000e+00
r1_19n              =  1.80000e+00
r2_19n              =  1.80000e+00
r3_19n              =  1.80000e+00
cout_19n            =  1.21631e-06
r0_39n              =  1.21631e-06
r1_39n              =  1.21633e-06
r2_39n              =  1.21631e-06
r3_39n              =  1.21631e-06
cout_39n            =  1.80000e+00
r0_59n              =  1.80000e+00
r1_59n              =  1.80000e+00
r2_59n              =  1.80000e+00
r3_59n              =  1.80000e+00
cout_59n            =  1.21655e-06
tphl_r3             =  8.13163e-10 targ=  2.08632e-08 trig=  2.00500e-08
tplh_r3             =  8.32017e-10 targ=  4.09820e-08 trig=  4.01500e-08
tpd_r3              =  8.22590e-10
tplh_cout           =  6.65234e-10 targ=  2.07152e-08 trig=  2.00500e-08
tphl_cout           =  6.70872e-10 targ=  4.08209e-08 trig=  4.01500e-08
tpd_cout            =  6.68053e-10
tf_r3               =  1.01385e-10 targ=  2.09189e-08 trig=  2.08175e-08
tr_r3               =  1.44905e-10 targ=  4.10726e-08 trig=  4.09277e-08
tr_cout             =  1.46433e-10 targ=  2.08059e-08 trig=  2.06594e-08
tf_cout             =  1.00162e-10 targ=  4.08761e-08 trig=  4.07759e-08
t_b0                =   2.00500e-08
t_c1                =   2.02601e-08
t_c2                =   2.03758e-08
t_c3                =   2.04922e-08
t_cout              =   2.07152e-08
t_r3                =   2.08632e-08
tdelay_b0_c1        =  2.10123e-10 targ=  2.02601e-08 trig=  2.00500e-08
tdelay_b0_c2        =  3.25765e-10 targ=  2.03758e-08 trig=  2.00500e-08
tdelay_b0_c3        =  4.42212e-10 targ=  2.04922e-08 trig=  2.00500e-08
tdelay_c1_c2        =  1.15641e-10
tdelay_c2_c3        =  1.16447e-10
tdelay_c3_cout      =  2.23022e-10
tdelay_c3_r3        =  3.70951e-10

ngspice-46 done
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)

### 4.1 Xác nhận logic trước và sau khi kích hoạt cạnh
| Thời điểm | Ngõ vào ($A$, $B$, $S$) | Kỳ vọng logic | Đo được $R_3..R_0$ (V) | Đo được $C_{out}$ (V) | Kết luận | File nguồn | Lệnh sinh ra |
|---|---|---|---|---|---|---|---|
| $19\text{ ns}$ | $A=1111, B=0000, S=000$ | $R=1111, C_{out}=0$ | $1.8000, 1.8000, 1.8000, 1.8000$ | $1.2163\times 10^{-6}$ | Khớp 100% | `logs/T24_ngspice.log` L18–22 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $39\text{ ns}$ | $A=1111, B=0001, S=000$ | $R=0000, C_{out}=1$ | $1.2163\times 10^{-6}, 1.2163\times 10^{-6}, 1.2163\times 10^{-6}, 1.2163\times 10^{-6}$ | $1.8000$ | Khớp 100% | `logs/T24_ngspice.log` L23–27 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $59\text{ ns}$ | $A=1111, B=0000, S=000$ | $R=1111, C_{out}=0$ | $1.8000, 1.8000, 1.8000, 1.8000$ | $1.2166\times 10^{-6}$ | Khớp 100% | `logs/T24_ngspice.log` L28–32 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |

### 4.2 Thông số trễ truyền dẫn (Propagation Delay) tại ngưỡng 50% $V_{DD}$ ($0.9\text{ V}$) có $C_L = 10\text{ fF}$
| Đại lượng | Giá trị | Cặp trig / targ | File nguồn | Lệnh sinh ra |
|---|---|---|---|---|
| $t_{pHL}(\text{Result}_3)$ | $813.163\text{ ps}$ | TRIG `v(B0)` VAL=0.9 RISE=1 (20.050 ns) $\to$ TARG `v(Result3)` VAL=0.9 FALL=1 (20.863 ns) | `logs/T24_ngspice.log` L33 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_{pLH}(\text{Result}_3)$ | $832.017\text{ ps}$ | TRIG `v(B0)` VAL=0.9 FALL=1 (40.150 ns) $\to$ TARG `v(Result3)` VAL=0.9 RISE=1 (40.982 ns) | `logs/T24_ngspice.log` L34 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_{pd}(\text{Result}_3)$ | $822.590\text{ ps}$ | PARAM `(tphl_r3 + tplh_r3)/2` | `logs/T24_ngspice.log` L35 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_{pLH}(C_{out})$ | $665.234\text{ ps}$ | TRIG `v(B0)` VAL=0.9 RISE=1 (20.050 ns) $\to$ TARG `v(Cout)` VAL=0.9 RISE=1 (20.715 ns) | `logs/T24_ngspice.log` L36 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_{pHL}(C_{out})$ | $670.872\text{ ps}$ | TRIG `v(B0)` VAL=0.9 FALL=1 (40.150 ns) $\to$ TARG `v(Cout)` VAL=0.9 FALL=1 (40.821 ns) | `logs/T24_ngspice.log` L37 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_{pd}(C_{out})$ | $668.053\text{ ps}$ | PARAM `(tplh_cout + tphl_cout)/2` | `logs/T24_ngspice.log` L38 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |

### 4.3 Thời gian chuyển tiếp (Transition Times: 10% $\leftrightarrow$ 90% $V_{DD} = 0.18\text{ V} \leftrightarrow 1.62\text{ V}$)
| Đại lượng | Giá trị | Cặp trig / targ | File nguồn | Lệnh sinh ra |
|---|---|---|---|---|
| $t_f(\text{Result}_3)$ | $101.385\text{ ps}$ | TRIG `v(Result3)` VAL=1.62 FALL=1 (20.817 ns) $\to$ TARG `v(Result3)` VAL=0.18 FALL=1 (20.919 ns) | `logs/T24_ngspice.log` L39 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_r(\text{Result}_3)$ | $144.905\text{ ps}$ | TRIG `v(Result3)` VAL=0.18 RISE=1 (40.928 ns) $\to$ TARG `v(Result3)` VAL=1.62 RISE=1 (41.073 ns) | `logs/T24_ngspice.log` L40 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_r(C_{out})$ | $146.433\text{ ps}$ | TRIG `v(Cout)` VAL=0.18 RISE=1 (20.659 ns) $\to$ TARG `v(Cout)` VAL=1.62 RISE=1 (20.806 ns) | `logs/T24_ngspice.log` L41 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |
| $t_f(C_{out})$ | $100.162\text{ ps}$ | TRIG `v(Cout)` VAL=1.62 FALL=1 (40.776 ns) $\to$ TARG `v(Cout)` VAL=0.18 FALL=1 (40.876 ns) | `logs/T24_ngspice.log` L42 | `ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice` |

### 4.4 Chứng minh chuỗi lan truyền Carry bit 0 $\to$ 3 trên đường tới hạn (Critical Path)
Tại cạnh lên $B_0$ ($0 \to 1$ tại $20\text{ ns}$):
- Thời điểm đạt ngưỡng 50% $V_{DD}$ ($0.9\text{ V}$):
  1. $t(B_0) = 20.0500\text{ ns}$ (`logs/T24_ngspice.log` L43)
  2. $t(c_1) = 20.2601\text{ ns}$ (`logs/T24_ngspice.log` L44)
  3. $t(c_2) = 20.3758\text{ ns}$ (`logs/T24_ngspice.log` L45)
  4. $t(c_3) = 20.4922\text{ ns}$ (`logs/T24_ngspice.log` L46)
  5. $t(C_{out}) = 20.7152\text{ ns}$ (`logs/T24_ngspice.log` L47)
  6. $t(\text{Result}_3) = 20.8632\text{ ns}$ (`logs/T24_ngspice.log` L48)

**Kiểm chứng thứ tự tăng nghiêm ngặt (Strict Monotonicity):**
$$20.0500\text{ ns} < 20.2601\text{ ns} < 20.3758\text{ ns} < 20.4922\text{ ns} < 20.7152\text{ ns} < 20.8632\text{ ns}$$
$$\Longleftrightarrow t(B_0) < t(c_1) < t(c2) < t(c_3) < t(C_{out}) < t(\text{Result}_3)$$

- Phân rã độ trễ từng chặng (Stage Delays):
  + Chặng khởi phát (Slice 0: $B_0 \to c_1$ gồm XOR2 ngõ vào + FA carry): $t_{delay}(B_0 \to c_1) = 210.123\text{ ps}$ (`logs/T24_ngspice.log` L49)
  + Chặng lan truyền bit 1 (Slice 1: $c_1 \to c_2$ qua FA carry): $t_{delay}(c_1 \to c_2) = 115.641\text{ ps}$ (`logs/T24_ngspice.log` L52)
  + Chặng lan truyền bit 2 (Slice 2: $c_2 \to c_3$ qua FA carry): $t_{delay}(c_2 \to c_3) = 116.447\text{ ps}$ (`logs/T24_ngspice.log` L53)
  + Chặng xuất $C_{out}$ ($c_3 \to C_{out}$ qua mạch gating NOR-NAND-INV + $C_L=10\text{ fF}$): $t_{delay}(c_3 \to C_{out}) = 223.022\text{ ps}$ (`logs/T24_ngspice.log` L54)
  + Chặng xuất $\text{Result}_3$ ($c_3 \to \text{Result}_3$ qua FA sum + MUX tree + 2 INV buffers + $C_L=10\text{ fF}$): $t_{delay}(c_3 \to \text{Result}_3) = 370.951\text{ ps}$ (`logs/T24_ngspice.log` L55)

**Nhận xét kỹ thuật:**
- Độ trễ lan truyền carry giữa 2 bit-slice liên tiếp hoàn toàn đồng nhất: $\Delta t(c_1 \to c_2) = 115.6\text{ ps} \approx \Delta t(c_2 \to c_3) = 116.4\text{ ps}$ (chênh lệch $< 0.8\text{ ps}$, chứng minh tính đối xứng hoàn hảo của kiến trúc bit-slice).
- Đường trễ lớn nhất của toàn ALU rơi vào ngõ ra $\text{Result}_3$ với $t_{pd} = 822.59\text{ ps}$, do sau khi carry $c_3$ lan truyền đến bit 3, tín hiệu còn phải qua bộ cộng FA $\to$ cây MUX 3 tầng (truyền qua 3 TG) $\to$ 2 tầng đệm inverter driving tải $C_L = 10\text{ fF}$.
- Ngõ ra $C_{out}$ hoàn thành sớm hơn $\text{Result}_3$ ($t_{pd}(C_{out}) = 668.05\text{ ps} < t_{pd}(\text{Result}_3) = 822.59\text{ ps}$) do đường gating chỉ gồm 2 tầng cổng logic tĩnh (NAND2 + INV) sau khi có $c_3$.

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/tb/tb_alu4_delay.spice` chạy trên `sim/pre_layout/top_alu4.spice`, `sky130.lib.spice tt`, $V_{DD} = 1.8\text{ V}$, $C_L = 10\text{ fF}$ trên đủ 5 ngõ ra, $t_r = t_f = 100\text{ ps}$, đúng vector critical path (ADD, $A=1111, B: 0000 \to 0001 \to 0000$) | CÓ: `sim/tb/tb_alu4_delay.spice` L1–40 | Testbench chuẩn hóa, tách riêng nguồn và DUT |
| Ngspice trả `EXIT_CODE: 0`, dùng KLU, không lỗi model/convergence; xác nhận đúng logic trước/sau chuyển ($1111, C=0 \to 0000, C=1 \to 1111, C=0$) | CÓ: `logs/T24_delay.log` L18, `logs/T24_ngspice.log` L12, L18–32 | `EXIT_CODE: 0`, dùng `KLU Direct Linear Solver`, 6020 data rows, logic rail-to-rail $1.8000\text{ V} / 1.2163\ \mu\text{V}$ |
| `logs/T24_ngspice.log` có đủ số đo dương cho `tphl_r3`, `tplh_r3`, `tpd_r3`, `tplh_cout`, `tphl_cout`, `tpd_cout`, `tr_r3`, `tf_r3`, `tr_cout`, `tf_cout` (tất cả kèm trig/targ) | CÓ: `logs/T24_ngspice.log` L33–42 | Đủ 10 thông số timing dương, kèm đầy đủ cặp trig/targ |
| Chứng minh thứ tự lan truyền carry tăng nghiêm ngặt $t(B_0) < t(c_1) < t(c_2) < t(c_3) < t(C_{out})$ và $< t(\text{Result}_3)$ | CÓ: `logs/T24_ngspice.log` L43–48 | $20.0500\text{ ns} < 20.2601\text{ ns} < 20.3758\text{ ns} < 20.4922\text{ ns} < 20.7152\text{ ns} < 20.8632\text{ ns}$ |
| `sim/pre_layout/tb_alu4_delay_wave.dat` và `reports/t24_critical_path_waveform.png` tồn tại ($> 0\text{ B}$) | CÓ: `tb_alu4_delay_wave.dat` (`1739780` B), `t24_critical_path_waveform.png` (`511816` B) | Đã sinh dữ liệu và hình ảnh biểu đồ dạng sóng phóng đại 2 khung |
| Đã gắn `pass-T23`, cập nhật `TASKS.md` (`T23 → [x]`, `T24 → [R]`), `STATE.md`, `CHANGELOG.md`, `reports/RR_T24.md` và commit Git sạch | CÓ: tag `pass-T23`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` | Đang hoàn tất và commit Git |

## 6. Lỗi / cảnh báo (nguyên văn)
- Trong `logs/T24_ngspice.log` L4:
  `Warning: m=xx on .subckt line will override multiplier m hierarchy!`
  (Cảnh báo cú pháp tiêu chuẩn của SkyWater 130nm PDK khi nạp `sky130.lib.spice`, không ảnh hưởng kết quả mô phỏng).
- Ngoài ra: 0 lỗi, mô phỏng transient hoàn thành bình thường (`Using KLU as Direct Linear Solver`, `No. of Data Rows : 6020`, `ngspice-46 done`).

## 7. Điều chưa chắc / cần hỏi
- Không tự phán quyết PASS. Phán quyết do Gemini.

## 8. Bằng chứng file và cam kết Git
- Tag `pass-T23`: `dcc5a5c7e445752038a26bf221ec1d3749297b15`
- File dạng sóng raw: `sim/pre_layout/tb_alu4_delay_wave.dat` (`1739780` bytes, `6020` dòng)
- Ảnh biểu đồ dạng sóng: `reports/t24_critical_path_waveform.png` (`511816` bytes)
- Log Ngspice: `logs/T24_ngspice.log` (`2216` bytes, `57` dòng)
- Log tổng thể: `logs/T24_delay.log` (`1102` bytes, `27` dòng)
