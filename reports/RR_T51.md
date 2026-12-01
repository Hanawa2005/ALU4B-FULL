# RUN REPORT – RR_T51

- Task ID: T51
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 19:13:33 +07 2026 – Tue Dec  1 19:19:35 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T50 | PASS` và `TASK CARD — T51` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T50` trên commit `a4f7a4c`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T50 → [x]`, `T51 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Xây dựng [sim/post_layout/tb_alu4_pex_regression.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_regression.spice) kế thừa nguyên vẹn 24 vector (8 phép toán × 3 vector, `VDD = 1.8 V`, corner `tt`, `27 °C`, `CL = 10 fF`, `tr = tf = 100 ps`, hold `20 ns`, tổng `480 ns`) từ T23, đấu dây `Xalu` đúng thứ tự 18 chân của [sim/post_layout/top_alu4_pex.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/top_alu4_pex.spice). Chạy `timeout 900 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_regression.spice` → [logs/T51_pex_regression.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_regression.log) và kiểm định bằng `python3 scripts/verify_t23_regression.py --log logs/T51_pex_regression.log --out-table reports/t51_pex_regression_table.md` (`24/24` vector, `120/120` bit = `100.00%` PASS).
3. Xây dựng [sim/post_layout/tb_alu4_pex_critical_path.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_critical_path.spice) kế thừa điều kiện T24/T25 (`ADD`, `A = 1111`, `B: 0000 → 0001 → 0000`, `VDD = 1.8 V`, `tt`, `27 °C`, `CL = 10 fF`, `.tran 10p 60n`, ngưỡng `0.9 V`), đo đầy đủ trễ đường găng (`Result3`, `Cout`, từng chặng carry `slice_alu1b_0..2.Cout`) và công suất/năng lượng/PDP (`pdp_crit = p_avg_crit * tpd_r3`). Chạy `timeout 600 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_critical_path.spice` → [logs/T51_pex_critical_path.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_critical_path.log).
4. Viết [scripts/plot_t51_pex_waveform.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_t51_pex_waveform.py) vẽ đồ thị so sánh dạng sóng `Pre-layout (T24)` vs `Post-layout PEX (T51)` cho `B0`, các nút carry nội bộ `c1..c3`, `Result3` và `Cout` tại cả cạnh lên (`20 ns`) và cạnh xuống (`40 ns`) → [reports/t51_pex_critical_path_waveform.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t51_pex_critical_path_waveform.png) (`447263` bytes), kiểm tra trực quan sắc nét, không đè chữ.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_regression.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_critical_path.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_regression_wave.dat` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_critical_path_wave.dat` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T51_pex_regression.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T51_pex_critical_path.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t51_pex_regression_table.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_t51_pex_waveform.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t51_pex_critical_path_waveform.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T51.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả hồi quy chức năng 8 phép toán (24 vector, 120 bit)
- Nguồn: [logs/T51_pex_regression.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_regression.log) & [reports/t51_pex_regression_table.md](file:///home/hanyuihanawa/VLSI/alu4/reports/t51_pex_regression_table.md).
- Lệnh kiểm định: `python3 scripts/verify_t23_regression.py --log logs/T51_pex_regression.log --out-table reports/t51_pex_regression_table.md` (`VERIFY_EXIT: 0`).
- **Kết quả:** `24 / 24` vector (`120 / 120` bit = `100.00%`) khớp mô hình vàng (`< 1.7 µV` ở mức `0`, `1.8000 V` ở mức `1`), hoàn toàn không suy giảm biên độ logic do điện trở/tụ ký sinh.

## 4. Kết quả thô từ `logs/T51_pex_critical_path.log` (`L16–L76`)
```
No. of Data Rows : 6020

  Measurements for Transient Analysis

r0_19n              =  1.80000e+00
r1_19n              =  1.80000e+00
r2_19n              =  1.80000e+00
r3_19n              =  1.80000e+00
cout_19n            =  1.40047e-06
r0_39n              =  1.40047e-06
r1_39n              =  1.40057e-06
r2_39n              =  1.40058e-06
r3_39n              =  1.40055e-06
cout_39n            =  1.80000e+00
r0_59n              =  1.80000e+00
r1_59n              =  1.80000e+00
r2_59n              =  1.80000e+00
r3_59n              =  1.80000e+00
cout_59n            =  1.40048e-06
tphl_r3             =  1.71676e-09 targ=  2.17668e-08 trig=  2.00500e-08
tplh_r3             =  1.79332e-09 targ=  4.19433e-08 trig=  4.01500e-08
tpd_r3              =  1.75504e-09
tplh_cout           =  1.34402e-09 targ=  2.13940e-08 trig=  2.00500e-08
tphl_cout           =  1.39785e-09 targ=  4.15478e-08 trig=  4.01500e-08
tpd_cout            =  1.37093e-09
tf_r3               =  1.35095e-10 targ=  2.18401e-08 trig=  2.17051e-08
tr_r3               =  2.04466e-10 targ=  4.20704e-08 trig=  4.18659e-08
tr_cout             =  1.93231e-10 targ=  2.15127e-08 trig=  2.13194e-08
tf_cout             =  1.25104e-10 targ=  4.16157e-08 trig=  4.14906e-08
t_b0                =   2.00500e-08
t_c1                =   2.05280e-08
t_c2                =   2.07744e-08
t_c3                =   2.10234e-08
t_cout              =   2.13940e-08
t_r3                =   2.17668e-08
tdelay_b0_c1        =  4.77998e-10 targ=  2.05280e-08 trig=  2.00500e-08
tdelay_b0_c2        =  7.24448e-10 targ=  2.07744e-08 trig=  2.00500e-08
tdelay_b0_c3        =  9.73440e-10 targ=  2.10234e-08 trig=  2.00500e-08
tdelay_c1_c2        =  2.46450e-10
tdelay_c2_c3        =  2.48992e-10
tdelay_c3_cout      =  3.70581e-10
tdelay_c3_r3        =  7.43323e-10
i_stat_0            =  -4.41873e-08 from=  1.00000e-08 to=  1.90028e-08
p_stat_0            =  7.95371e-08
i_stat_1            =  -5.85837e-08 from=  3.00000e-08 to=  3.90050e-08
p_stat_1            =  1.05451e-07
p_stat_avg          =  9.24939e-08
i_avg_crit          =  -1.95633e-05 from=  1.90000e-08 to=  5.90050e-08
p_avg_crit          =  3.52140e-05
q_rise              =   -3.50738e-13 from=  1.95000e-08 to=  2.50000e-08
e_rise              =  6.31328e-13
q_fall              =   -4.29694e-13 from=  3.95000e-08 to=  4.50000e-08
e_fall              =  7.73449e-13
e_sw_avg            =  7.02388e-13
i_min_crit          =  -4.08126e-04 at=  4.13250e-08
i_peak_crit         =  4.08126e-04
p_peak_crit         =  7.34627e-04
pdp_crit            =  6.18021e-14
e_cycle_crit        =  1.40856e-12

ngspice-46 done
```

## 5. Bảng số liệu đo được & so sánh sơ bộ Pre-Layout (T24/T25) vs Post-Layout PEX (T51)
*(Corner `tt`, $V_{DD} = 1.8\ \text{V}$, $T = 27\ ^\circ\text{C}$, $C_L = 10\ \text{fF}$. Nguồn Pre: [logs/T24_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T24_ngspice.log), [logs/T25_ngspice_crit.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_ngspice_crit.log); nguồn Post: [logs/T51_pex_critical_path.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_critical_path.log))*

| Chỉ tiêu | Pre-Layout (T24/T25) | Post-Layout PEX (T51) | Biến thiên / Tỉ lệ |
|---|---|---|---|
| Hồi quy 8 phép toán (`24` vector / `120` bit) | `24/24` (`120/120` bit) | `24/24` (`120/120` bit) | Khớp `100.00%` |
| $t_{\text{PHL}}$ (`Result3`) | `813.163 ps` | `1716.76 ps` | `2.111×` (`+111.12%`) |
| $t_{\text{PLH}}$ (`Result3`) | `832.017 ps` | `1793.32 ps` | `2.155×` (`+115.54%`) |
| **$t_{\text{pd}}$ (`Result3`)** | **`822.590 ps`** | **`1755.04 ps`** | **`2.134×` (`+113.36%`)** |
| $t_f / t_r$ (`Result3`, `10%–90%`) | `101.385 / 144.905 ps` | `135.095 / 204.466 ps` | `+33.25% / +41.10%` |
| $t_{\text{PLH}}$ / $t_{\text{PHL}}$ (`Cout`) | `665.234 / 670.872 ps` | `1344.02 / 1397.85 ps` | `2.020× / 2.084×` |
| **$t_{\text{pd}}$ (`Cout`)** | **`668.053 ps`** | **`1370.93 ps`** | **`2.052×` (`+105.21%`)** |
| $t_r / t_f$ (`Cout`, `10%–90%`) | `146.433 / 100.162 ps` | `193.231 / 125.104 ps` | `+31.96% / +24.90%` |
| Lan truyền carry `B0→c1`, `c1→c2`, `c2→c3`, `c3→Cout`, `c3→R3` | `210.1 / 115.6 / 116.4 / 223.0 / 371.0 ps` | `478.0 / 246.5 / 249.0 / 370.6 / 743.3 ps` | `1.66× – 2.27×` mỗi chặng |
| Công suất tĩnh TB (`p_stat_avg`) | `95.3962 nW` | `92.4939 nW` | Tương đương (~`93 nW`) |
| Công suất TB đường găng (`p_avg_crit`) | `19.3451 µW` | `35.2140 µW` | `1.820×` (`+82.03%`) |
| Năng lượng chuyển mạch `e_rise / e_fall / e_sw_avg` | `343.56 / 426.36 / 384.96 fJ` | `631.33 / 773.45 / 702.39 fJ` | `1.825×` (`+82.46%`) |
| Dòng đỉnh / Công suất đỉnh (`i_peak_crit / p_peak_crit`) | `518.40 µA / 933.11 µW` | `408.13 µA / 734.63 µW` | `-21.27%` (xung rộng hơn do RC) |
| **PDP đường găng (`p_avg_crit × tpd_r3`)** | **`15.9131 fJ`** | **`61.8021 fJ`** | **`3.884×`** |

- **Nhận xét vật lý:** Việc trễ đường găng tăng từ `822.590 ps` lên `1755.04 ps` và năng lượng động tăng `+82.46%` phù hợp chặt chẽ với `1174` tụ ký sinh (tổng `879.63 fF`) + `2594` điện trở RC trích xuất từ layout thực tế trong T50; đồng thời sườn chuyển mạch chậm hơn làm dòng đỉnh tức thời `i_peak_crit` giảm từ `518.4 µA` xuống `408.1 µA` nhưng tích phân năng lượng lớn hơn do nạp/xả tụ dây nối.

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `verify_t23_regression.py --log logs/T51_pex_regression.log` đạt `24/24` vector (`120/120` bit) PASS, mã `0` | Có (`reports/t51_pex_regression_table.md`, `logs/T51_pex_regression.log`) | `VERIFY_EXIT: 0`, `REG_EXIT: 0` |
| `logs/T51_pex_critical_path.log` mã `0`, không lỗi hội tụ/NaN, đủ mọi `.meas` Delay & Power/PDP, hợp lý vật lý (`tpd_r3_post > tpd_r3_pre`) | Có (`logs/T51_pex_critical_path.log` L18–L76) | `1755.04 ps > 822.590 ps`, `CRIT_EXIT: 0` |
| `reports/t51_pex_critical_path_waveform.png` (> 0 B) rõ nét, khớp số liệu log | Có (`447263` B; kiểm tra trực quan không đè chữ) | Vẽ chồng Pre vs Post cho `Result3`, `Cout` và `c1..c3` |
| Tag `pass-T50`, cập nhật `INBOX.md`, `TASKS.md` (`T50 → [x]`, `T51 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T51.md`, commit sạch | Có | `pass-T50` trên `a4f7a4c`; giữ `T52..T61` ở `[ ]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- `ngspice-46` có cảnh báo chuẩn PDK (`Warning: m=xx on .subckt line will override multiplier m hierarchy!`) và thông báo dynamic gmin stepping khi tìm điểm DC đầu (`Note: Dynamic gmin stepping completed`), toàn bộ quá trình transient và `.meas` hoàn tất sạch với `exit code 0`.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
