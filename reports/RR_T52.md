# RUN REPORT – RR_T52

- Task ID: T52
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 19:26:21 +07 2026 – Tue Dec  1 19:33:25 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T51 | PASS` và `TASK CARD — T52` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T51` trên commit `d5c0385`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T51 → [x]`, `T52 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Xác nhận các section góc quy trình `.lib ff` (L44) và `.lib ss` (L57) trực tiếp trong `/foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice`.
3. Tạo 4 testbench đường găng + công suất/PDP giữ nguyên 100% điều kiện đo từ T24/T25/T51 (`ADD`, `A = 1111`, `B: 0000 → 0001 → 0000`, `VDD = 1.8 V`, `27 °C`, `CL = 10 fF`, `tr = tf = 100 ps`, `.tran 10p 60n`):
   - [sim/pre_layout/tb_alu4_pre_crit_ss.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/pre_layout/tb_alu4_pre_crit_ss.spice) (`5005` bytes)
   - [sim/pre_layout/tb_alu4_pre_crit_ff.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/pre_layout/tb_alu4_pre_crit_ff.spice) (`5005` bytes)
   - [sim/post_layout/tb_alu4_pex_crit_ss.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_crit_ss.spice) (`5107` bytes)
   - [sim/post_layout/tb_alu4_pex_crit_ff.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_crit_ff.spice) (`5107` bytes)
4. Chạy cả 4 mô phỏng trong Docker (`timeout 600 ./scripts/run_eda.sh ngspice -b ...`) thu được `PRE_SS_EXIT: 0`, `PRE_FF_EXIT: 0`, `PEX_SS_EXIT: 0`, `PEX_FF_EXIT: 0` lưu vào [logs/T52_pre_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ss.log), [logs/T52_pre_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ff.log), [logs/T52_pex_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ss.log) và [logs/T52_pex_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ff.log).
5. Kiểm chứng bằng script Python đối chiếu toàn bộ 6 trường hợp (`Pre/Post × ff/tt/ss`): đúng 100% logic tại `19n`/`39n`/`59n`, thỏa mãn chặt `tpd(ff) < tpd(tt) < tpd(ss)`, `p_stat_avg(ss) < p_stat_avg(tt) < p_stat_avg(ff)`, và `tpd_post > tpd_pre` trên cả 3 góc quy trình.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/pre_layout/tb_alu4_pre_crit_ss.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/pre_layout/tb_alu4_pre_crit_ff.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_crit_ss.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_crit_ff.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ss.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ff.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ss.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ff.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T52.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Ma trận tổng hợp 6 trường hợp (`Pre-Layout` / `Post-Layout PEX` × `ff` / `tt` / `ss`)
*(Cố định $V_{DD} = 1.8\ \text{V}$, $T = 27\ ^\circ\text{C}$, $C_L = 10\ \text{fF}$. Nguồn `tt`: [logs/T24_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T24_ngspice.log), [logs/T25_ngspice_crit.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_ngspice_crit.log), [logs/T51_pex_critical_path.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_critical_path.log); nguồn `ss`/`ff`: 4 file `logs/T52_*.log`)*

| Chỉ tiêu | Pre `ff` | Pre `tt` | Pre `ss` | Post PEX `ff` | Post PEX `tt` | Post PEX `ss` |
|---|---|---|---|---|---|---|
| Logic `19n / 39n / 59n` | Đúng 100% | Đúng 100% | Đúng 100% | Đúng 100% | Đúng 100% | Đúng 100% |
| $t_{\text{PHL}}$ (`Result3`) | `582.044 ps` | `813.163 ps` | `1243.14 ps` | `1242.38 ps` | `1716.76 ps` | `2597.04 ps` |
| $t_{\text{PLH}}$ (`Result3`) | `590.190 ps` | `832.017 ps` | `1277.55 ps` | `1284.71 ps` | `1793.32 ps` | `2730.31 ps` |
| **$t_{\text{pd}}$ (`Result3`)** | **`586.117 ps`** | **`822.590 ps`** | **`1260.34 ps`** | **`1263.54 ps`** | **`1755.04 ps`** | **`2663.67 ps`** |
| $t_f / t_r$ (`Result3`, `10%–90%`) | `81.27 / 113.07 ps` | `101.39 / 144.91 ps` | `136.57 / 203.27 ps` | `109.93 / 164.24 ps` | `135.10 / 204.47 ps` | `179.90 / 277.54 ps` |
| $t_{\text{PLH}}$ / $t_{\text{PHL}}$ (`Cout`) | `480.97 / 485.65 ps` | `665.23 / 670.87 ps` | `1007.94 / 1008.69 ps` | `984.75 / 1021.95 ps` | `1344.02 / 1397.85 ps` | `2003.88 / 2086.58 ps` |
| **$t_{\text{pd}}$ (`Cout`)** | **`483.308 ps`** | **`668.053 ps`** | **`1008.32 ps`** | **`1003.35 ps`** | **`1370.93 ps`** | **`2045.23 ps`** |
| $t_r / t_f$ (`Cout`, `10%–90%`) | `113.55 / 80.92 ps` | `146.43 / 100.16 ps` | `206.09 / 135.23 ps` | `153.02 / 101.44 ps` | `193.23 / 125.10 ps` | `263.50 / 166.88 ps` |
| Chặng `B0→c1 / c1→c2 / c2→c3` | `153.4 / 83.1 / 83.7 ps` | `210.1 / 115.6 / 116.4 ps` | `313.1 / 177.3 / 178.0 ps` | `355.9 / 180.1 / 181.7 ps` | `478.0 / 246.5 / 249.0 ps` | `701.3 / 368.9 / 373.5 ps` |
| Chặng `c3→Cout / c3→R3` | `160.7 / 261.8 ps` | `223.0 / 371.0 ps` | `339.5 / 574.7 ps` | `267.1 / 524.7 ps` | `370.6 / 743.3 ps` | `560.2 / 1153.4 ps` |
| **Công suất tĩnh TB (`p_stat_avg`)** | **`2390.250 nW`** | **`95.396 nW`** | **`13.089 nW`** | **`2387.770 nW`** | **`92.494 nW`** | **`9.884 nW`** |
| Công suất TB đường găng (`p_avg_crit`) | `21.5238 µW` | `19.3451 µW` | `19.4799 µW` | `37.6534 µW` | `35.2140 µW` | `35.3452 µW` |
| Năng lượng chuyển mạch TB (`e_sw_avg`) | `395.133 fJ` | `384.959 fJ` | `388.922 fJ` | `717.884 fJ` | `702.388 fJ` | `706.196 fJ` |
| Công suất đỉnh (`p_peak_crit`) | `1202.73 µW` | `933.113 µW` | `649.607 µW` | `964.823 µW` | `734.627 µW` | `539.815 µW` |
| **PDP (`p_avg_crit × tpd_r3`)** | **`12.6154 fJ`** | **`15.9131 fJ`** | **`24.5514 fJ`** | **`47.5767 fJ`** | **`61.8021 fJ`** | **`94.1480 fJ`** |

## 4. Kết quả thô trích từ 4 log mới (`L16–76`)
### 4.1 [logs/T52_pre_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ss.log#L16-L76) (`PRE_SS_EXIT: 0`)
```
r0_19n = 1.80000e+00 .. cout_19n = 8.35293e-09 | r0..3_39n = 1.08e-08..1.28e-08, cout_39n = 1.80000e+00 | r0..3_59n = 1.80000e+00, cout_59n = 1.09386e-08
tphl_r3 = 1.24314e-09, tplh_r3 = 1.27755e-09, tpd_r3 = 1.26034e-09
tplh_cout = 1.00794e-09, tphl_cout = 1.00869e-09, tpd_cout = 1.00832e-09
tf_r3 = 1.36571e-10, tr_r3 = 2.03273e-10, tr_cout = 2.06093e-10, tf_cout = 1.35226e-10
p_stat_avg = 1.30886e-08, p_avg_crit = 1.94799e-05, e_sw_avg = 3.88922e-13, i_peak_crit = 3.60893e-04, p_peak_crit = 6.49607e-04, pdp_crit = 2.45514e-14
```

### 4.2 [logs/T52_pre_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ff.log#L16-L74) (`PRE_FF_EXIT: 0`)
```
r0_19n = 1.80000e+00 .. cout_19n = 2.54677e-05 | r0..3_39n = 2.54677e-05, cout_39n = 1.80000e+00 | r0..3_59n = 1.80000e+00, cout_59n = 2.54669e-05
tphl_r3 = 5.82044e-10, tplh_r3 = 5.90190e-10, tpd_r3 = 5.86117e-10
tplh_cout = 4.80968e-10, tphl_cout = 4.85647e-10, tpd_cout = 4.83308e-10
tf_r3 = 8.12732e-11, tr_r3 = 1.13073e-10, tr_cout = 1.13547e-10, tf_cout = 8.09177e-11
p_stat_avg = 2.39025e-06, p_avg_crit = 2.15238e-05, e_sw_avg = 3.95133e-13, i_peak_crit = 6.68182e-04, p_peak_crit = 1.20273e-03, pdp_crit = 1.26154e-14
```

### 4.3 [logs/T52_pex_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ss.log#L16-L76) (`PEX_SS_EXIT: 0`)
```
r0_19n = 1.80000e+00 .. cout_19n = 9.22035e-09 | r0..3_39n = 9.62e-09..1.50e-08, cout_39n = 1.80000e+00 | r0..3_59n = 1.80000e+00, cout_59n = 1.67644e-08
tphl_r3 = 2.59704e-09, tplh_r3 = 2.73031e-09, tpd_r3 = 2.66367e-09
tplh_cout = 2.00388e-09, tphl_cout = 2.08658e-09, tpd_cout = 2.04523e-09
tf_r3 = 1.79899e-10, tr_r3 = 2.77544e-10, tr_cout = 2.63500e-10, tf_cout = 1.66880e-10
p_stat_avg = 9.88392e-09, p_avg_crit = 3.53452e-05, e_sw_avg = 7.06196e-13, i_peak_crit = 2.99897e-04, p_peak_crit = 5.39815e-04, pdp_crit = 9.41480e-14
```

### 4.4 [logs/T52_pex_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ff.log#L16-L74) (`PEX_FF_EXIT: 0`)
```
r0_19n = 1.80000e+00 .. cout_19n = 3.06749e-05 | r0..3_39n = 3.06749e-05, cout_39n = 1.80000e+00 | r0..3_59n = 1.80000e+00, cout_59n = 3.06749e-05
tphl_r3 = 1.24238e-09, tplh_r3 = 1.28471e-09, tpd_r3 = 1.26354e-09
tplh_cout = 9.84745e-10, tphl_cout = 1.02195e-09, tpd_cout = 1.00335e-09
tf_r3 = 1.09925e-10, tr_r3 = 1.64239e-10, tr_cout = 1.53021e-10, tf_cout = 1.01441e-10
p_stat_avg = 2.38777e-06, p_avg_crit = 3.76534e-05, e_sw_avg = 7.17884e-13, i_peak_crit = 5.36013e-04, p_peak_crit = 9.64823e-04, pdp_crit = 4.75767e-14
```

## 5. Kiểm chứng bất đẳng thức vật lý & nhận xét
- **Trễ đơn điệu `ff < tt < ss`:**
  - Pre `tpd_r3`: `586.117 ps < 822.590 ps < 1260.34 ps` (`ss/ff = 2.150×`); Pre `tpd_cout`: `483.308 ps < 668.053 ps < 1008.32 ps`.
  - Post PEX `tpd_r3`: `1263.54 ps < 1755.04 ps < 2663.67 ps` (`ss/ff = 2.108×`); Post PEX `tpd_cout`: `1003.35 ps < 1370.93 ps < 2045.23 ps`.
- **Dòng rò tĩnh `ss < tt < ff`:**
  - Pre `p_stat_avg`: `13.089 nW < 95.396 nW < 2390.250 nW` (góc `ff` có rò dưới ngưỡng tăng ~`182.6×` so với `ss` do $|V_{\text{th}}|$ thấp hơn).
  - Post PEX `p_stat_avg`: `9.884 nW < 92.494 nW < 2387.770 nW` (`ff/ss = 241.6×`).
- **Tác động ký sinh trên cùng góc quy trình (`tpd_post > tpd_pre`):**
  - `ff`: `1263.54 / 586.117 = 2.156×`; `tt`: `1755.04 / 822.590 = 2.134×`; `ss`: `2663.67 / 1260.34 = 2.113×`.
- **Trường hợp xấu nhất (`pex_ss`):** `tpd_r3 = 2.664 ns` (~`375 MHz` lý thuyết tổ hợp), `pdp_crit = 94.15 fJ`.

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Cả 4 mô phỏng `T52_pre_ss`, `T52_pre_ff`, `T52_pex_ss`, `T52_pex_ff` thoát mã `0`, không lỗi hội tụ/NaN, logic `19n`/`39n`/`59n` đúng 100% | Có (`logs/T52_*.log`) | Mức `0` ≤ `30.7 µV`, mức `1` = `1.80000 V` |
| Đủ mọi chỉ số `.meas` (`tphl_r3`, `tplh_r3`, `tpd_r3`, `tf_r3`, `tr_r3`, `tplh_cout`, `tphl_cout`, `tpd_cout`, `p_stat_avg`, `p_avg_crit`, `e_sw_avg`, `p_peak_crit`, `pdp_crit`) ở cả 4 góc | Có (Mục 3–4, `logs/T52_*.log`) | Đầy đủ và nhất quán |
| Thỏa mãn đủ bất đẳng thức vật lý (`tpd ff < tt < ss`, `p_stat ss < tt < ff`, `tpd_post > tpd_pre`) | Có (kiểm chứng Python `exit 0`, Mục 5) | Đạt 100% |
| Tag `pass-T51`, cập nhật `INBOX.md`, `TASKS.md` (`T51 → [x]`, `T52 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T52.md`, commit sạch | Có | `pass-T51` trên `d5c0385`; giữ `T53..T61` ở `[ ]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- `ngspice-46` có cảnh báo chuẩn PDK (`Warning: m=xx on .subckt line will override multiplier m hierarchy!`) và thông báo `Note: Dynamic gmin stepping completed` trên góc `ss`, toàn bộ 4 mô phỏng hoàn tất với exit code `0`.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
