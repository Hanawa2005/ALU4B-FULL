# HƯỚNG DẪN LỆNH KIỂM TRA KẾT QUẢ MÔ PHỎNG, LAYOUT & BÁO CÁO (TRÌNH BÀY / BẢO VỆ)

- **Thư mục làm việc:** `/home/hanyuihanawa/VLSI/alu4`
- **Container EDA đã khóa:** `hpretl/iic-osic-tools` (`2026.04`, PDK `sky130A`) qua wrapper [`scripts/run_eda.sh`](../scripts/run_eda.sh)
- **Tài liệu chính dùng để trình bày:**
  - Báo cáo cuối kỳ: [`reports/FINAL_REPORT_ALU4.md`](../reports/FINAL_REPORT_ALU4.md)
  - Gói dữ liệu chuẩn hóa: [`reports/t60_report_data.md`](../reports/t60_report_data.md)

> **Lưu ý khi demo bảo vệ để giữ sạch trạng thái Git:** Với các lệnh mô phỏng lại bằng `ngspice` / `iverilog`, nên xuất log tạm ra `/tmp/...` thay vì ghi đè thư mục `logs/`. Nếu chạy script Python trực tiếp trên host sinh ra `scripts/__pycache__`, xóa lại bằng `rm -rf scripts/__pycache__`.

---

## 1. Kiểm tra trạng thái tổng thể, Git tags & Báo cáo cuối kỳ
```bash
# Kiểm tra cây thư mục sạch và toàn bộ 38 tag pass-* (pass-T00 .. pass-T61)
git status --short && git tag -l "pass-*" | sort

# Kiểm tra tự động báo cáo cuối kỳ (7/7 chương, 13/13 ảnh PNG, 18/18 chỉ số chốt khớp t60_report_data.md)
python3 scripts/verify_t61_report.py

# Xem nhanh bảng chỉ số tổng hợp từ gói dữ liệu báo cáo
cat reports/t60_report_data.md
```

---

## 2. Mở Schematic & Layout trực quan qua GUI (`Xschem`, `Magic` trên WSLg)
```bash
# Mở Schematic (top_alu4 và slice_alu1b)
./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'
./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/slice/slice_alu1b.sch'

# Mở Layout (dùng -d X11 thay cho -d XR để tránh lỗi đen canvas do Cairo/XRender trên WSLg; nhấn phím 'f' hoặc 'v' để zoom vừa)
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_inv.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_nand2.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_nor2.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_xor2.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_mux2.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/cell/cell_fa.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/slice/slice_alu1b.mag'
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/top/top_alu4.mag'
```

---

## 3. Kiểm tra Layout, Đếm MOSFET (`488T`), DRC (`0` lỗi), LVS (`5` cấp) & GDSII

### 3.1. Xem nhanh báo cáo Sign-off đã lưu
```bash
# DRC toàn chip top_alu4 (Magic drc(full): 0 errors)
cat verification/drc/top_alu4_drc.rpt

# LVS Netgen phân cấp 5 cấp (Circuits match uniquely., 18 pins)
tail -n 45 verification/lvs/top_alu4_lvs.rpt

# Kiểm tra file GDSII đầu ra (82166 bytes)
ls -la layout/top/top_alu4.gds && sha256sum layout/top/top_alu4.gds
```

### 3.2. Chạy kiểm tra trực tiếp trên container
```bash
# Chạy lại DRC (drc(full)) + Netgen LVS cho toàn chip hoặc khối con
./scripts/run_drc_lvs.sh top_alu4
./scripts/run_drc_lvs.sh slice_alu1b

# Đếm đệ quy PMOS/NMOS khớp schematic vs layout (244P + 244N = 488 MOSFET)
python3 scripts/count_devices.py verification/lvs/top_alu4_sch.spice verification/lvs/top_alu4_lay.spice

# Kiểm kê nhanh 8 khối phân cấp (kích thước, MOSFET, ports, DRC, LVS)
./scripts/run_eda.sh python3 -c '
import sys; sys.path.insert(0, ".")
from scripts.plot_common import collect_cell_metadata
for n, m, s, d, l in [
  ("cell_inv",    "layout/cell/cell_inv.mag",      "verification/lvs/cell_inv_lay.spice",    "verification/drc/cell_inv_drc.rpt",    "verification/lvs/cell_inv_lvs.rpt"),
  ("cell_nand2",  "layout/cell/cell_nand2.mag",    "verification/lvs/cell_nand2_lay.spice",  "verification/drc/cell_nand2_drc.rpt",  "verification/lvs/cell_nand2_lvs.rpt"),
  ("cell_nor2",   "layout/cell/cell_nor2.mag",     "verification/lvs/cell_nor2_lay.spice",   "verification/drc/cell_nor2_drc.rpt",   "verification/lvs/cell_nor2_lvs.rpt"),
  ("cell_mux2",   "layout/cell/cell_mux2.mag",     "verification/lvs/cell_mux2_lay.spice",   "verification/drc/cell_mux2_drc.rpt",   "verification/lvs/cell_mux2_lvs.rpt"),
  ("cell_xor2",   "layout/cell/cell_xor2.mag",     "verification/lvs/cell_xor2_lay.spice",   "verification/drc/cell_xor2_drc.rpt",   "verification/lvs/cell_xor2_lvs.rpt"),
  ("cell_fa",     "layout/cell/cell_fa.mag",       "verification/lvs/cell_fa_lay.spice",     "verification/drc/cell_fa_drc.rpt",     "verification/lvs/cell_fa_lvs.rpt"),
  ("slice_alu1b", "layout/slice/slice_alu1b.mag",  "verification/lvs/slice_alu1b_lay.spice", "verification/drc/slice_alu1b_drc.rpt", "verification/lvs/slice_alu1b_lvs.rpt"),
  ("top_alu4",    "layout/top/top_alu4.mag",       "verification/lvs/top_alu4_lay.spice",    "verification/drc/top_alu4_drc.rpt",    "verification/lvs/top_alu4_lvs.rpt"),
]:
  r = collect_cell_metadata(n, m, s, d, l)
  print(f"{n:12s} | {r[\"width_str\"]}x{r[\"height_str\"]} um | {r[\"spice\"][\"mosfets\"]}T ({r[\"spice\"][\"pmos\"]}P+{r[\"spice\"][\"nmos\"]}N) | {r[\"port_count\"]} ports | DRC={r[\"drc\"][\"errors\"]} | LVS={r[\"lvs\"][\"ok\"]}")
'
```

---

## 4. Kiểm tra Mô phỏng Pre-Layout (`Ngspice-46`: T23, T24, T25)

### 4.1. Đọc lại số liệu đo từ log gốc
```bash
# Bảng hồi quy 24 vector / 120 bit (T23)
cat reports/t23_regression_table.md

# Đường găng & chuỗi carry đơn điệu (T24: tpd_r3 = 822.590 ps, tpd_cout = 668.053 ps)
tail -n 30 logs/T24_ngspice.log

# Công suất, năng lượng & PDP (T25: p_avg_crit = 19.3451 uW, p_avg_reg = 26.1112 uW)
tail -n 25 logs/T25_ngspice_crit.log
tail -n 35 logs/T25_ngspice_reg.log
```

### 4.2. Chạy lại mô phỏng Ngspice trực tiếp (xuất tạm `/tmp/`)
```bash
# Hồi quy 8 phép toán (24 vector, 120 bit) & đối chiếu mô hình vàng Python
./scripts/run_eda.sh ngspice -b -o /tmp/t23_check.log sim/tb/tb_alu4_regression.spice
python3 scripts/verify_t23_regression.py --log /tmp/t23_check.log --out-table /tmp/t23_table.md

# Đường găng Pre-Layout (T24)
./scripts/run_eda.sh ngspice -b -o /tmp/t24_check.log sim/tb/tb_alu4_delay.spice && tail -n 30 /tmp/t24_check.log

# Công suất Pre-Layout (T25)
./scripts/run_eda.sh ngspice -b -o /tmp/t25_crit.log sim/tb/tb_alu4_power_crit.spice && tail -n 22 /tmp/t25_crit.log
./scripts/run_eda.sh ngspice -b -o /tmp/t25_reg.log  sim/tb/tb_alu4_power_reg.spice  && tail -n 35 /tmp/t25_reg.log
```

---

## 5. Kiểm tra Post-Layout PEX (`T50`) & Process Corners `ff / tt / ss` (`T51–T53`)

### 5.1. Đọc nhanh thống kê ký sinh PEX & ma trận 6 góc
```bash
# Thống kê ký sinh PEX (1174 C* = 879.633410 fF, 2594 R* avg 532.061878 ohm)
grep -E "TOTAL_MOSFET|PARASITIC_" logs/T50_pex.log

# Ma trận 6 góc Pre/Post × ff/tt/ss và bảng hồi quy PEX 24/24
column -t -s, reports/t53_comparison_metrics.csv
cat reports/t51_pex_regression_table.md
```

### 5.2. Chạy lại mô phỏng Post-Layout PEX & Corners
```bash
# Sanity .op PEX
./scripts/run_eda.sh ngspice -b -o /tmp/t50_op.log sim/post_layout/tb_alu4_pex_op.spice

# Hồi quy 24 vector trên netlist PEX
./scripts/run_eda.sh ngspice -b -o /tmp/t51_reg.log sim/post_layout/tb_alu4_pex_regression.spice
python3 scripts/verify_t23_regression.py --log /tmp/t51_reg.log --out-table /tmp/t51_table.md

# Đường găng PEX trên cả 3 góc tt / ss / ff (1755.04 ps @ tt, 2663.67 ps @ ss, 1263.54 ps @ ff)
./scripts/run_eda.sh ngspice -b -o /tmp/t51_tt.log sim/post_layout/tb_alu4_pex_critical_path.spice && tail -n 25 /tmp/t51_tt.log
./scripts/run_eda.sh ngspice -b -o /tmp/t52_ss.log sim/post_layout/tb_alu4_pex_crit_ss.spice && tail -n 25 /tmp/t52_ss.log
./scripts/run_eda.sh ngspice -b -o /tmp/t52_ff.log sim/post_layout/tb_alu4_pex_crit_ff.spice && tail -n 25 /tmp/t52_ff.log
```

---

## 6. Kiểm tra RTL kiểm chứng ngược & Tổng hợp tham khảo Yosys (`T70–T73`)
```bash
# 1) Biên dịch & chạy RTL vét cạn 2048 tổ hợp (Icarus Verilog 14.0) + kiểm định Python
./scripts/run_eda.sh iverilog -Wall -o /tmp/tb_rtl.vvp rtl/src/alu4_rtl.v rtl/tb/tb_alu4_exhaustive.v
./scripts/run_eda.sh vvp /tmp/tb_rtl.vvp | tail -n 18
python3 scripts/rtl_verify_exhaustive.py

# 2) Xem bảng đối chiếu 3 chiều RTL ↔ Pre-Ngspice (T23) ↔ PEX-Ngspice (T51)
cat rtl/results/t71_rtl_vs_ngspice.md

# 3) Biên dịch & chạy Gate-Level Simulation (GLS) 2048 vector cho netlist Yosys (chỉ mang tính tham khảo)
./scripts/run_eda.sh iverilog -Wall -DFUNCTIONAL -DUNIT_DELAY=#1 \
  -o /tmp/tb_gls.vvp \
  /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/primitives.v \
  /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v \
  rtl/synth/alu4_synth_sky130.v rtl/tb/tb_alu4_gls_exhaustive.v
./scripts/run_eda.sh vvp /tmp/tb_gls.vvp | tail -n 18
cat rtl/results/t72_synth_vs_custom.md
```
*(Ghi chú: Testbench `tb_alu4_exhaustive.v` và `tb_alu4_gls_exhaustive.v` mặc định mở lại `rtl/results/t70_rtl_exhaustive.csv` và `t72_gls_exhaustive.csv` với cùng nội dung 2048 dòng chuẩn xác.)*

---

## 7. Tổng hợp 13 hình ảnh minh họa & số liệu chốt đưa vào Slide

| Nhóm nội dung | File ảnh PNG (`reports/`) | Độ phân giải (px) | Số liệu chốt cần trình bày |
|---|---|---:|---|
| Layout 6 leaf/mid cells | `t903/cell_{inv,nand2,nor2,xor2,mux2,fa}_layout.png` | `2158×1781` – `5180×1440` | $H_{\text{cell}} = 3.600\ \mu\text{m}$, `DRC=0`, `LVS=PASS` |
| Layout bit-slice | `t903/slice_alu1b_layout.png` | `4027 × 2023` | `49.000 × 18.950 µm`, `16` subcells = `118T` (`59P+59N`), `15` ports |
| Layout toàn chip + GDSII | `t38_top_alu4_layout.png` | `2810 × 4146` | `53.000 × 100.950 µm` (`5350.350 µm²`, core `4684.400 µm²`), `488T` (`244P+244N`), `18` ports, `DRC=0`, `LVS=PASS` (5 cấp) |
| Đường găng Pre-Layout (T24) | `t24_critical_path_waveform.png` | `2800 × 2200` | `tpd_r3 = 822.590 ps`, `tpd_cout = 668.053 ps`, chuỗi carry đơn điệu chặt; hồi quy `24/24` (`120/120` bit) |
| Công suất Pre-Layout (T25) | `t25_power_waveform.png` | `3000 × 2000` | `p_stat_avg = 95.3962 nW`, `p_avg_crit = 19.3451 µW`, `pdp_crit = 15.9131 fJ`, `p_avg_reg = 26.1112 µW` |
| So sánh Pre vs Post PEX (T51) | `t51_pex_critical_path_waveform.png` | `2787 × 1870` | PEX `1174 C*` (`879.63 fF`) + `2594 R*`; `tpd_r3 = 1755.04 ps` (`2.134×`), `tpd_cout = 1370.93 ps`, hồi quy PEX `24/24` |
| 6 góc `Pre/Post × ff/tt/ss` (T53) | `t53_delay_pdp_corners.png` | `2952 × 1994` | PEX `tpd_r3`: `1263.54 ps` (`ff`) → `1755.04 ps` (`tt`) → `2663.67 ps` (`ss`); rò tĩnh `ff/ss = 241.6×` |
| Phân rã 4 chặng carry (T53) | `t53_carry_stage_breakdown.png` | `3042 × 1356` | Cổ chai 1: `c3 → Result3` (`42.2%–46.2%`); Cổ chai 2: `B0 → c1` (`25.2%–28.6%`) |
| Kiểm chứng ngược RTL & Yosys (T70–T72) | `rtl/results/t73_rtl_report_data.md` | *(bảng số liệu)* | RTL & GLS `2048/2048` (`100%`), đối chiếu 3 chiều `24/24`; Yosys tham khảo: `66` cells, `460T`, `401.635 µm²` pre-P&R |
