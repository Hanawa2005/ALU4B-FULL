# KỊCH BẢN BẢO VỆ GỌN NHẸ — BÁM SÁT 7 YÊU CẦU ĐỀ `VLSI DESIGN - FINAL LAB`

> **Nguyên tắc vàng khi bảo vệ:** Đề bài môn **VLSI Design (Full-Custom)** chỉ có **7 yêu cầu lõi** (từ transistor → schematic/symbol → testbench/sim → layout → DRC/LVS → waveform & propagation delay).
> Bạn **chỉ cần bám đúng 1 trục 7 bước + nắm chắc 3 file Testbench cốt lõi** trong trang này. Toàn bộ các file còn lại trong `defense/` chỉ là **kho dự phòng** — giảng viên hỏi sâu mục nào mới mở đúng mục đó.

---

## 1. Bản đồ 7 Yêu cầu Đề bài → Đúng file cần mở

| Yêu cầu đề bài | Ý chính cần nói (1–2 câu) | File quan trọng nhất cần mở |
|---|---|---|
| **1. Transistor-level schematic** | Thiết kế Full-Custom 5 cấp phân cấp (`inv/nand2/nor2/mux2` → `xor2` → `fa` → `slice_alu1b` → `top_alu4`), sizing `L = 0.15 µm`, `Wn = 0.42 µm`, `Wp = 0.84 µm`, tổng **488 MOSFET** (`244P + 244N`). | Mở Xschem: `schematic/top/top_alu4.sch`, `schematic/slice/slice_alu1b.sch` (xem lệnh ở [04_LENH_KIEM_TRA.md](04_LENH_KIEM_TRA.md)). |
| **2. Create symbol** | Mỗi khối đều có `.sym` chuẩn thứ tự chân để ghép phân cấp (`cell_*.sym` → `slice_alu1b.sym` → `top_alu4.sym`, đủ 18 pins). | Mở Xschem trên `top_alu4.sch` (nhìn thấy 4 symbol `slice_alu1b` + 6 symbol cổng điều khiển) hoặc nhấn `e` để chui vào khối con. |
| **3. Design testbench & perform simulation** | Dùng **Ngspice-46** trên PDK `sky130A`, điều kiện chuẩn `VDD = 1.8 V`, `CL = 10 fF`, `tr = tf = 100 ps`, ngưỡng logic `0.9 V` (`50% VDD`). | **TB #1 (Chức năng 8 phép):** [tb_alu4_regression.spice](09_TESTBENCHES/02_pre_top/tb_alu4_regression.spice) |
| **4. Analyze transient response & verify functionality** | Chạy hồi quy gộp đủ **8 phép toán / 24 vector = 120 bit ngõ ra** trong `480 ns` → khớp **24/24 (100%)**, mức `1 = 1.8000 V`, mức `0 < 3.6 µV`, `Cout = 0` khi không phải `ADD/SUB`. | Kết quả hồi quy trong [03_GOI_SO_LIEU_T60.md](03_GOI_SO_LIEU_T60.md) (§4) hoặc chạy live `tb_alu4_regression.spice`. |
| **5. Perform layout design** | Layout phân cấp chuẩn chiều cao `H = 3.6 µm`, xếp chồng 4 `slice_alu1b` + hàng điều khiển trên đỉnh, 4 tầng kim loại `M1–M4`, tổng `53.000 × 100.950 µm` (`5350.350 µm²`, core `4684.400 µm²`). | Ảnh sắc nét [08_top_alu4_layout.png](08_ANH_TRINH_CHIEU/08_top_alu4_layout.png) & [07_slice_alu1b_layout.png](08_ANH_TRINH_CHIEU/07_slice_alu1b_layout.png) (hoặc mở Magic `-d X11`). |
| **6. Run DRC and LVS verification** | Kiểm sạch từ dưới lên (bottom-up): **8/8 khối đạt `0` lỗi Magic `drc(full)`**, **Netgen LVS 5 cấp `Circuits match uniquely.`** (khớp `488T`, đủ `18` pins), xuất GDSII `82166 B` (`0` lỗi offgrid/CIF). | [06_DRC_TOP.rpt](06_DRC_TOP.rpt) · [07_LVS_TOP.rpt](07_LVS_TOP.rpt) · Bảng đủ 8 khối [10_LOGS_DRC_LVS/README.md](10_LOGS_DRC_LVS/README.md) |
| **7. Analyze waveform, performance & propagation delay** | Kích đường găng carry-chain (`ADD: 1111 + 0000 → 0001`): Pre-Layout `tpd_r3 = 822.59 ps`, `tpd_cout = 668.05 ps`, `p_avg_crit = 19.35 µW`, carry lan đơn điệu `B0 → c1 → c2 → c3 → R3`. | **TB #2 (Đường găng):** [tb_alu4_delay.spice](09_TESTBENCHES/02_pre_top/tb_alu4_delay.spice) + ảnh [09_t24_critical_path_waveform.png](08_ANH_TRINH_CHIEU/09_t24_critical_path_waveform.png) & [10_t25_power_waveform.png](08_ANH_TRINH_CHIEU/10_t25_power_waveform.png) |
| **Điểm cộng (Post-Layout PEX & Corners `ff/tt/ss`)** | Trích xuất RCX thật (`1174 C = 879.63 fF`, `2594 R`), `tpd_r3` tăng lên `1755.04 ps` (`tt`, ~`2.13×`), biến thiên góc quy trình `ff / tt / ss`: `1263.5 / 1755.0 / 2663.7 ps`. | **TB #3 (PEX + Power + Corners):** [tb_alu4_pex_critical_path.spice](09_TESTBENCHES/03_post_pex/tb_alu4_pex_critical_path.spice) + ảnh [11_t51_pex_critical_path_waveform.png](08_ANH_TRINH_CHIEU/11_t51_pex_critical_path_waveform.png), [12_t53_delay_pdp_corners.png](08_ANH_TRINH_CHIEU/12_t53_delay_pdp_corners.png), [13_t53_carry_stage_breakdown.png](08_ANH_TRINH_CHIEU/13_t53_carry_stage_breakdown.png) |

---

## 2. Giải thích từng dòng của ĐÚNG 3 FILE TESTBENCH CỐT LÕI (thầy chỉ đâu trả lời đó)

### TB #1 — [tb_alu4_regression.spice](09_TESTBENCHES/02_pre_top/tb_alu4_regression.spice) *(Kiểm chứng chức năng đủ 8 phép toán)*
- **Dòng 2–3:** `.include "../pre_layout/top_alu4.spice"` nạp mạch ALU 4-bit (488 transistor); `.lib ... sky130.lib.spice tt` nạp mô hình transistor góc chuẩn `tt` (`27 °C`).
- **Dòng 5:** `Vdd VDD 0 1.8` cấp nguồn `1.8 V`.
- **Dòng 8–18:** 11 nguồn xung `PWL` cho `S2..S0`, `A3..A0`, `B3..B0`. Mỗi vector giữ ổn định `20 ns`, sườn chuyển `tr = tf = 100 ps` (`0.1 ns`) → tổng `24 vector × 20 ns = 480 ns`.
- **Dòng 22:** `Xalu A0..A3 B0..B3 S0..S2 Result0..Result3 Cout VDD 0 top_alu4` — gọi khối ALU 4-bit cần kiểm tra (DUT).
- **Dòng 25–29:** 5 tụ tải `Cload0..3`, `CloadC = 10f` (`10 fF`) mô phỏng tải ngõ ra thực tế.
- **Dòng 31:** `.tran 50p 480n` — chạy mô phỏng quá độ (transient) bước `50 ps` trong `480 ns`.
- **Dòng 35 trở đi:** Các lệnh `.meas tran r0_v00 find v(Result0) at=19n ...` lấy mẫu điện áp cuối mỗi cửa sổ (`19 ns, 39 ns, ..., 479 ns`) để đối chiếu tự động với bảng chân trị (so ngưỡng `0.9 V`).

### TB #2 — [tb_alu4_delay.spice](09_TESTBENCHES/02_pre_top/tb_alu4_delay.spice) *(Đo Propagation Delay đường găng)*
- **Dòng 14–28:** Đặt chế độ **ADD (`S = 000`)**, giữ cố định **`A = 1111`** (`1.8 V`), **`B3 = B2 = B1 = 0 V`**, chỉ kích **`B0`** bằng xung `PULSE(0 1.8 20n 100p 100p 20n 60n)`.
  - *Vì sao chọn vector này?* Vì khi `B0: 0 → 1` (`1111 + 0000 → 1111 + 0001`), bit nhớ buộc phải lan truyền **qua đủ 4 tầng Full Adder (`B0 → c1 → c2 → c3 → Result3/Cout`)** — đây là đường găng dài nhất (worst-case critical path).
- **Dòng 42:** `.tran 10p 60n` — bước nhỏ `10 ps` để đo trễ chính xác tới mức picosecond.
- **Dòng 73–79:** Đo `tphl_r3`, `tplh_r3` tại ngưỡng `50% VDD = 0.9 V` rồi lấy trung bình `tpd_r3 = (tphl_r3 + tplh_r3)/2` (`822.59 ps`), và `tpd_cout` (`668.05 ps`).
- **Dòng 84–87:** Đo thời gian sườn lên/xuống `tr / tf` giữa `10% ↔ 90% VDD` (`0.18 V ↔ 1.62 V`).
- **Dòng 93–109:** Đo thời điểm chạm `0.9 V` của từng nút nội bộ `B0 → Xalu.c1 → Xalu.c2 → Xalu.c3 → Cout / Result3` để **chứng minh trực tiếp chuỗi lan truyền carry đơn điệu** và tách trễ từng chặng.

### TB #3 — [tb_alu4_pex_critical_path.spice](09_TESTBENCHES/03_post_pex/tb_alu4_pex_critical_path.spice) *(Post-Layout PEX + Công suất + Corners)*
- Giống hệt kịch bản TB #2 để so sánh công bằng, chỉ khác **3 điểm**:
  1. **Dòng 6:** `.include "top_alu4_pex.spice"` — dùng netlist **Post-Layout đã trích xuất `1174` tụ C + `2594` điện trở R ký sinh**.
  2. **Dòng 7:** `.lib ... sky130.lib.spice tt` — đổi đúng 1 chữ `tt` thành `ff` ([tb_alu4_pex_crit_ff.spice](09_TESTBENCHES/03_post_pex/tb_alu4_pex_crit_ff.spice)) hoặc `ss` ([tb_alu4_pex_crit_ss.spice](09_TESTBENCHES/03_post_pex/tb_alu4_pex_crit_ss.spice)) để khảo sát biến thiên quy trình.
  3. **Dòng 102–119:** Đo công suất tĩnh `p_stat = -1.8 * AVG(i(Vvdd))`, công suất trung bình `p_avg_crit`, năng lượng chuyển mạch `e_rise / e_fall = -1.8 * INTEG(i(Vvdd))`, và `PDP = p_avg_crit * tpd_r3` *(dấu trừ vì dòng đi ra khỏi cực dương nguồn `Vvdd` mang giá trị âm theo quy ước SPICE)*.

---

## 3. Kịch bản nói trôi chảy trong 4 phút (đọc theo thứ tự này)

1. **Mở đầu (30 giây):** *"Đề tài nhóm em là Thiết kế & Phân tích ALU 4-bit Full-Custom trên công nghệ SKY130A (`1.8 V`, 8 phép toán `ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`). Em thiết kế theo luồng phân cấp 5 cấp từ mức transistor (`L = 0.15 µm`, `Wn = 0.42 µm`, `Wp = 0.84 µm`), tổng cộng **488 MOSFET (`244P + 244N`)**."*
2. **Schematic & Symbol (45 giây):** Mở Xschem `top_alu4.sch` → chui vào `slice_alu1b.sch` giải thích datapath 1 bit (1 `cell_fa`, 2 `cell_xor2`, 1 `cell_nand2`, 1 `cell_nor2`, 5 `cell_inv`, 6 `cell_mux2` = `118T`), và giải thích cách nối carry nối tiếp + mạch gating `Cout = 0` khi không phải `ADD/SUB`.
3. **Testbench & Chức năng (45 giây):** Mở **TB #1** (`tb_alu4_regression.spice`), giải thích nguồn `PWL`, tải `10 fF`, lấy mẫu `.meas` cuối mỗi cửa sổ `20 ns` → đạt **24/24 vector (120/120 bit = 100%)**. *(Nhấn mạnh: trước đó em đã kiểm từng cell con bằng testbench riêng trước khi ghép.)*
4. **Layout + DRC/LVS (45 giây):** Mở ảnh `08_top_alu4_layout.png` (hoặc Magic `-d X11`): chiều cao cell chuẩn `3.6 µm`, 4 bit-slice + hàng điều khiển trên đỉnh, 4 lớp kim loại `M1–M4`, diện tích `53.0 × 100.95 µm`. Mở `06_DRC_TOP.rpt` (`0` lỗi `drc(full)`) và `07_LVS_TOP.rpt` (`Circuits match uniquely.` đủ 5 cấp, 18 pins).
5. **Waveform, Delay & Mở rộng PEX/Corners (1 phút):** Mở **TB #2** + ảnh `09_t24_critical_path_waveform.png`: đường găng `ADD 1111 + 0000→0001` cho Pre-Layout `tpd_r3 = 822.6 ps`, `tpd_cout = 668.1 ps`, công suất TB `19.35 µW`. Sau khi trích xuất ký sinh RCX (`1174 C`, `2594 R`), trễ tăng lên `1755.0 ps` (`tt`, ~`2.13×`), và qua 3 góc `ff / tt / ss` là `1263.5 / 1755.0 / 2663.7 ps` (mở ảnh `11` & `12`).

---

## 4. Khi giảng viên hỏi xoáy → Mở ngay đúng file này

| Câu hỏi giảng viên có thể hỏi | Mở ngay file này |
|---|---|
| Hỏi bảng chân trị / giải thích 1 cổng nhỏ (`INV`, `NAND2`, `FA`, `MUX2`) | [02_HOI_DAP_BO_PHAP_MA_TRANG.md](02_HOI_DAP_BO_PHAP_MA_TRANG.md) (§1–§2) + [tb_fa.spice](09_TESTBENCHES/01_pre_cell_leaf/tb_fa.spice) / [tb_inv.spice](09_TESTBENCHES/01_pre_cell_leaf/tb_inv.spice) |
| Hỏi lý do chọn layer `M1–M4`, DRC & cách sửa lỗi DRC | [02_HOI_DAP_BO_PHAP_MA_TRANG.md](02_HOI_DAP_BO_PHAP_MA_TRANG.md) (§3–§4) + [10_LOGS_DRC_LVS/README.md](10_LOGS_DRC_LVS/README.md) |
| Hỏi công thức logic từ `2T → 488T`, Datapath, đường Euler `A-C-D-B`, Logical Effort | [02_HOI_DAP_BO_PHAP_MA_TRANG.md](02_HOI_DAP_BO_PHAP_MA_TRANG.md) (§5–§7, §9) |
| Hỏi biến thiên `TT / SS / FF` và vì sao rò tĩnh `ff` gấp ~242× `ss` | [02_HOI_DAP_BO_PHAP_MA_TRANG.md](02_HOI_DAP_BO_PHAP_MA_TRANG.md) (§8) + [05_BANG_CORNERS_T53.csv](05_BANG_CORNERS_T53.csv) + [12_t53_delay_pdp_corners.png](08_ANH_TRINH_CHIEU/12_t53_delay_pdp_corners.png) |
| Hỏi *"24 vector SPICE có chắc hết 2048 tổ hợp không?"* | [09_TESTBENCHES/04_rtl_gls/alu4_rtl.v](09_TESTBENCHES/04_rtl_gls/alu4_rtl.v) (nêu rõ đây chỉ là mô hình hành vi kiểm chứng ngược quét 2048/2048 tổ hợp, khớp 24/24 với Ngspice) |

---

## 5. 5 lệnh Live Demo an toàn nhất (chỉ chạy khi thầy yêu cầu chạy trực tiếp)

```bash
# 1. Mở Schematic toàn chip (Xschem)
./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'

# 2. Mở Layout toàn chip (Magic -d X11, không bị đen màn hình trên WSLg)
./scripts/run_eda.sh --gui 'magic -d X11 -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" layout/top/top_alu4.mag'

# 3. Chạy lại DRC + LVS toàn chip top_alu4
./scripts/run_drc_lvs.sh top_alu4

# 4. Chạy lại mô phỏng Ngspice 24 vector (ghi log tạm /tmp, không bẩn Git)
./scripts/run_eda.sh ngspice -b -o /tmp/t23_demo.log sim/tb/tb_alu4_regression.spice
python3 scripts/verify_t23_regression.py --log /tmp/t23_demo.log --out-table /tmp/t23_demo.md

# 5. Chạy menu mở nhanh mọi mục trong 1 cửa sổ
./scripts/defense_menu.sh
```
