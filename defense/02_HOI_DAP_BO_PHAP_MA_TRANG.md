# TÀI LIỆU HỎI-ĐÁP BẢO VỆ TỦ (MÁ TRANG & BỐ PHÁP) — ALU 4-BIT FULL-CUSTOM (`sky130A`)

> **Cách dùng nhanh:** Nhớ 5 từ khóa xương sống trước khi trả lời mọi câu hỏi:
> **`488T (244P+244N)`** · **`5350.350 µm² (core 4684.400 µm²)`** · **`DRC=0 / LVS 5 cấp`** · **`822.590 ps (Pre) → 1755.04 ps (PEX tt) → 2663.67 ps (PEX ss)`** · **`24/24 (120/120 bit) & 2048/2048 RTL/GLS`**.

---

## PHẦN A — CÂU HỎI CƠ BẢN CỦA CÔ "MÁ TRANG" (Vòng 1 — Bắt buộc qua)

### Câu A1. Giải thích bảng chân trị 8 phép toán & so sánh bảng chân trị với mạch transistor thực tế
- **Bảng chân trị tổng quát (`DECISIONS.md` mục A & B):**
  - Ngõ vào: `A[3:0]`, `B[3:0]`, mã chọn `S[2:0]`. Ngõ ra: `Result[3:0]`, cờ nhớ/mượn `Cout`.
  - `000 (ADD)`: `Result = (A + B)[3:0]`, `Cout = carry-out(A + B)`.
  - `001 (SUB)`: `Result = (A + ~B + 1)[3:0]`, `Cout = carry-out(A + ~B + 1)` (`1` khi `A ≥ B`, không mượn).
  - `010 (AND)`: `A · B`, `Cout = 0`.
  - `011 (OR)`: `A + B`, `Cout = 0`.
  - `100 (XOR)`: `A ⊕ B`, `Cout = 0`.
  - `101 (NOT)`: `~A` *(độc lập hoàn toàn với `B`)*, `Cout = 0`.
  - `110 (SHL)`: `{A[2:0], 0}` *(dịch trái 1 bit, chèn `0` vào LSB, bit `A3` rơi bỏ không đẩy vào `Cout`)*, `Cout = 0`.
  - `111 (SHR)`: `{0, A[3:1]}` *(dịch phải logic 1 bit, chèn `0` vào MSB, bit `A0` rơi bỏ)*, `Cout = 0`.

- **So sánh Bảng chân trị (lý thuyết) ↔ Mạch transistor thực tế (`slice_alu1b` + `top_alu4`):**
  1. **Tại sao bảng chân trị có cả `ADD` và `SUB` nhưng trong mạch chỉ có 1 bộ cộng `cell_fa`?**
     Vì ta biến đổi $A - B = A + \overline{B} + 1$. Mỗi slice gắn `Xxor_b = XOR(B_i, S0)` và đưa `S0` vào chân `Cin` của Bit 0: khi `S0=0` (`ADD`) mạch cộng `A + B + 0`; khi `S0=1` (`SUB`) mạch cộng `A + ~B + 1`. Tiết kiệm gần nửa diện tích số học.
  2. **Tại sao `SHL`/`SHR` không có cổng logic nào trong schematic/layout?**
     Vì dịch cố định 1 bit chỉ là nối dây từ slice kề (`A_prev[i] = A[i-1]`, `A_next[i] = A[i+1]`, bit biên `A_prev[0]` và `A_next[3]` nối thẳng `GND`) vào 2 ngõ vào `D0/D1` của `Xmux_11` (`cell_mux2`).
  3. **Tại sao bảng chân trị ghi `Cout = 0` với 6 phép `AND..SHR`, trong khi `cell_fa` vẫn nhận `A, B`?**
     Trong mạch thật, `cell_fa` luôn tính ngầm nên carry `c4` ở Bit 3 có thể bằng `1` ngay cả khi đang chạy `AND` hay `SHL` (ví dụ `1111 & 1111`). Vì vậy ở tầng `top_alu4` phải có **khối gating `Cout`**: `en_arith = NOR(S2, S1)` (chỉ bằng `1` khi `S2=0, S1=0`, tức `ADD`/`SUB`) → `cout_n = NAND(c4, en_arith)` → `Cout = INV(cout_n)`.
  4. **Bằng chứng khớp 100% giữa bảng chân trị và mạch thật:**
     - Mô phỏng Ngspice 24 vector biên (`T23` Pre & `T51` PEX): **24/24 vector (120/120 bit)** khớp 100% tại ngưỡng `0.9 V` (`50% VDD`), mức `0` chỉ `0.144–3.578 µV` (Pre) / `1.047–1.985 µV` (PEX), mức `1` đạt `1.8000 V`.
     - Kiểm chứng ngược RTL (`T70–T72`): quét vét cạn toàn bộ **2048/2048 tổ hợp** (`8×16×16`) đều khớp 100%.

---

## PHẦN B — 8 CÂU HỎI CHUYÊN SÂU CỦA THẦY "BỐ PHÁP"

### Câu B1. Testbench & Bảng chân trị
- **4 nhóm testbench trong dự án (`defense/09_TESTBENCHES/`):**
  1. `01_pre_cell_leaf/` (`tb_inv`, `tb_nand2`, `tb_nor2`, `tb_xor2`, `tb_mux2`, `tb_fa`, `tb_slice_alu1b`): kiểm tra từng cell/slice riêng lẻ trước khi ghép.
  2. `02_pre_top/` (`tb_alu4_arith`, `logic`, `shift`, `regression`, `delay`, `power_crit`, `power_reg`, `pre_crit_ff`, `pre_crit_ss`):
     - `tb_alu4_regression.spice`: 24 vector (`3` vector/phép × `8` phép = `120` bit), giữ `20 ns`/vector (tổng `480 ns`), `VDD=1.8 V`, `CL=10 fF`, `tr=tf=100 ps`, `.meas` cuối mỗi chu kỳ (`at=19n, 39n, ..., 479n`), kiểm định bằng `scripts/verify_t23_regression.py`.
     - `tb_alu4_delay.spice`: đo đường găng carry (`ADD`, `A=1111`, `B0` xung `PULSE(0 1.8 20n 100p 100p 20n 60n)`) + chứng minh chuỗi carry đơn điệu `t_b0 < t_c1 < t_c2 < t_c3 < t_cout < t_r3`.
     - `tb_alu4_power_crit.spice` & `tb_alu4_power_reg.spice`: tách nguồn `Vvdd` riêng cho `Xalu` để đo $P_{\text{stat}}$, $P_{\text{avg}}$, $E_{\text{sw}}$, $P_{\text{peak}}$ và $\text{PDP}$.
  3. `03_post_pex/` (`tb_alu4_pex_op`, `pex_regression`, `pex_critical_path`, `pex_crit_ff`, `pex_crit_ss`): chạy lại trên netlist trích ký sinh `top_alu4_pex.spice` (`1174 C + 2594 R`) ở 3 góc `tt / ss / ff`.
  4. `04_rtl_gls/` (`alu4_rtl.v`, `alu4_synth_sky130.v`, `tb_alu4_exhaustive.v`, `tb_alu4_t23_vectors.v`, `tb_alu4_gls_exhaustive.v`): quét vét cạn `2048/2048` tổ hợp bằng `iverilog`/`vvp` (vì SPICE chạy 2048 vector quá lâu).

- **Cách giải thích từng khối lệnh khi thầy mở file testbench SPICE ra hỏi:**
  1. **`.include` & `.lib ... sky130.lib.spice tt|ss|ff`:** Nạp netlist mạch cần test (`top_alu4.spice` cho Pre-Layout hoặc `top_alu4_pex.spice` cho Post-Layout PEX) và góc thư viện MOSFET (`tt` / `ss` / `ff`) của PDK `sky130A`.
  2. **`Vvdd VDD 0 1.8` & dấu âm `-1.8 * i(Vvdd)`:** Trong quy ước SPICE, dòng `i(Vvdd)` đi vào cực dương nguồn `VDD`, nên dòng điện nguồn cấp *ra* cho mạch là `-i(Vvdd)`. Do đó công suất tiêu thụ được tính bằng `PARAM='-1.8 * i_avg'` và dòng đỉnh là `PARAM='-i_min'`.
  3. **Nguồn kích `PWL(...)` vs `PULSE(...)`:**
     - Testbench hồi quy (`tb_alu4_regression.spice`) dùng **`PWL`** (Piecewise Linear) chuyển đổi mỗi `20 ns` với sườn `100 ps` (`20.0n -> 20.1n`), tạo đủ `24` vector nối tiếp nhau trong `480 ns` và lấy mẫu `.meas ... find v(...) at=19n, 39n, ..., 479n` (trước cạnh chuyển kế tiếp `1 ns` để loại glitch).
     - Testbench đường găng (`tb_alu4_delay.spice`) dùng **`PULSE(0 1.8 20n 100p 100p 20n 60n)`** trên `B0` (độ trễ `20 ns`, `tr=tf=100 ps`, độ rộng xung `20 ns`, chu kỳ `60 ns`) để đo cả cạnh lên `20 ns` (`tphl_r3`, `tplh_cout`) lẫn cạnh xuống `40 ns` (`tplh_r3`, `tphl_cout`).
  4. **Đấu nối `Xalu` & tại sao thứ tự chân Pre khác PEX?**
     - Pre-Layout (`top_alu4.spice` xuất từ Xschem): `Xalu A0..A3 B0..B3 S0..S2 Result0..Result3 Cout VDD 0 top_alu4`.
     - Post-Layout PEX (`top_alu4_pex.spice` xuất từ Magic `ext2spice lvs`): `Xalu 0 VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout S0 S1 S2 top_alu4` — bắt buộc đấu đúng thứ tự `.subckt` mà Magic trích xuất.
  5. **Tụ tải `Cload0..CloadC 10f`:** Mô phỏng tải đầu vào của tầng logic kế tiếp (`10 fF`) trên tất cả 5 chân ngõ ra theo `DECISIONS.md`.
  6. **`.tran 10p 60n` & `.meas tran`:** Bước giải transient `10 ps` (độ phân giải cao hơn nhiều so với sườn `100 ps`); `TRIG ... VAL=0.9 ... TARG ... VAL=0.9` đo trễ 50% $V_{DD}$; `TRIG ... VAL=0.18/1.62` đo `tr/tf` (10%–90%); `INTEG i(Vvdd)` tích phân tổng điện tích $Q$ để suy ra năng lượng $E = -V_{DD} \cdot Q$.
  7. **`.control ... wrdata ... quit .endc`:** Chạy mô phỏng và xuất dạng sóng cột số `.dat` để script Python vẽ đồ thị báo cáo.
- **Khi thầy mở testbench Verilog (`tb_alu4_exhaustive.v` / `tb_alu4_gls_exhaustive.v`):**
  - Quét 3 vòng `for` (`si=0..7, ai=0..15, bi=0..15` → `2048` tổ hợp), đợi `#1` (RTL) hoặc `#10` (GLS do có `-DUNIT_DELAY=#1`), ghi ra CSV và in riêng `13` trường hợp biên. Khi biên dịch GLS phải bỏ `USE_POWER_PINS` và truyền `-DFUNCTIONAL -DUNIT_DELAY=#1` để `sky130_fd_sc_hd.v` dùng mô hình chức năng sạch.

### Câu B2. Lý do chọn logic đó & cách vẽ trên từng Layer (`docs/layout_rules.md`)
- **Chọn Transmission-Gate `cell_mux2` (`4T`) cho cây `MUX 8:1` + buffer 2× `cell_inv` ở ngõ ra:** mỗi `cell_mux2` chỉ tốn 4 MOSFET thay vì ~12 MOSFET của MUX CMOS tĩnh, giúp 6× `cell_mux2` trong 1 slice chỉ tốn `24T`; 2 inverter cuối (`Xbuf1→Xbuf2`) khôi phục dòng kéo và sườn xung cho tải ngoài `10 fF`.
- **Phân tầng kim loại chuẩn Manhattan trực giao (chỉ dùng `li1` + `metal1..metal4`, KHÔNG cần `metal5`):**
  - `li1` (`locali`): nối nội bộ cực D/S/Gate bên trong leaf cell → giải phóng `metal1`.
  - `metal1` (**Ngang**): 2 ray nguồn `GND` (`Y=[0.000, 0.480]`) và `VDD` (`Y=[3.120, 3.600]`) chạy suốt chiều ngang cell (`H_cell = 3.600 µm`) để ghép sát cạnh (abutment) + đặt pad pin leaf cell.
  - `metal2` (**Ngang trong hành lang / dọc nối cell**): 3 track `Channel 1`, 7 track `Channel 2` trong `slice_alu1b` + 4 thanh nguồn dọc hai biên trái/phải.
  - `metal3` (**Ngang trong `cell_fa` / dọc qua hành lang / I/O top**): đi `Track 1..4` nội bộ `cell_fa` và 13 pin trái/phải (`A0..3`, `B0..3`, `Result0..3`, `Cout`).
  - `metal4` (**Dọc**): chạy 6 bus toàn cục `S0..S2B` thẳng từ hàng top qua cả 4 slice + bus dịch bit `A_prev`/`A_next` + cầu vượt qua `cell_fa`. Tránh được `via4`/`met5` → giảm số lớp mặt nạ, điện trở via và diện tích.

### Câu B3. DRC là gì & Chứng minh loại bỏ bớt lỗi DRC
- **Quy trình kiểm tra:** Magic 8.3.636 chạy `drc style drc(full)` + `drc euclidean on` (grid `0.005 µm`), đối chiếu từng rule trong `/foss/pdks/sky130A/libs.tech/magic/sky130A.tech`.
- **Chứng minh bằng phép tính hình học (`docs/layout_rules.md` §3.3):** chứng minh cộng từng dải tọa độ Y từ `0.000` lên `3.600 µm` đạt chuẩn `diff/tap.3`, `diff/tap.8/9/10`, `licon.7`.
- **Các lỗi DRC thực tế đã gặp và xử lý sạch về `0` ở từng task (`RR_T31..RR_T38`):**
  1. `cell_inv` (`RR_T31`): sửa **8 lỗi `li.5`** (`locali` bao `contact` ≥ `0.080 µm` 2 phía) → sửa tiếp **2 lỗi `li.3`** bằng cách nâng `locali` Pin A lên `Y=[1.225, 1.475]` cách Source `[0.200, 1.025]` đúng `0.200 ≥ 0.170 µm`.
  2. `cell_nand2` (`RR_T32`): sửa `licon.8a` (`pc_B` poly overhang ≥ `0.080 µm`), `met1.4/met1.5` (mở rộng M1 chân Y ≥ `0.060 µm`), `met1.2` (`0.175 ≥ 0.140 µm`).
  3. `cell_mux2` (`RR_T35`): cắt poly NMOS/PMOS `0.370 ≥ 0.210 µm` (`poly.2`), sửa `met1.4` (`0.030`), `via.4a/via.5a` và `met1.2` (`0.150 > 0.140 µm`).
  4. `slice_alu1b` (`RR_T37`): sửa **4 lỗi `met2.2`** tại pad `via2` trên `Xxor_b/B` & `Xxor_log/B` bằng cách dịch tâm `yc` lên `2.795`/`8.795` (`0.150 ≥ 0.140 µm`).
  5. `top_alu4` (`RR_T38`, `RR_T40`): sửa `met3.2` trên `A_next` (lấy đồng nhất từ `X=17.400 µm` trên M4), thêm pad M4 `0.500 µm` chống `met4.2`, lấp góc L đường `c4` bằng ô `0.340×0.340 µm` xóa `met3.1` → **8/8 khối đạt DRC = 0 và GDSII `top_alu4.gds` có 0 lỗi offgrid/CIF**.

### Câu B4. Công thức tính logic mạch từ nhỏ nhất đến lớn nhất
1. `cell_inv`: $Y = \overline{A}$ → **`2T`** (`1P + 1N`).
2. `cell_nand2`: $Y = \overline{AB}$ → **`4T`** (`2P + 2N`).
3. `cell_nor2`: $Y = \overline{A+B}$ → **`4T`** (`2P + 2N`).
4. `cell_mux2`: $Y = D_0\overline{S} + D_1 S$ → **`4T`** (`2P + 2N`).
5. `cell_xor2`: $n_1=\overline{AB},\ n_2=\overline{An_1},\ n_3=\overline{Bn_1},\ Y=\overline{n_2 n_3}$ → $4\times 4 =$ **`16T`** (`8P + 8N`).
6. `cell_fa`: $p=A\oplus B,\ \text{Sum}=p\oplus C_{\text{in}},\ C_{\text{out}}=\overline{\overline{AB}\cdot\overline{p C_{\text{in}}}}$ → $2\times 16 + 3\times 4 =$ **`44T`** (`22P + 22N`).
7. `slice_alu1b`: $1\text{FA}(44)+2\text{XOR2}(32)+1\text{NAND2}(4)+1\text{NOR2}(4)+5\text{INV}(10)+6\text{MUX2}(24) =$ **`118T`** (`59P + 59N`), kích thước `49.000 × 18.950 µm = 928.550 µm²`.
8. `top_alu4`: $4\times\text{slice}(472)+4\text{INV}(8)+1\text{NOR2}(4)+1\text{NAND2}(4) =$ **`488T`** (`244P + 244N`), toàn chip `53.000 × 100.950 = 5350.350 µm²` (vùng lõi `49.000 × 95.600 = 4684.400 µm²`).

### Câu B5. Datapath & Lý do lựa chọn luồng thiết kế
- **Datapath phần cứng:** Kiến trúc **Bit-Slice Ripple-Carry + cây 8:1 TG MUX**. `A, B` vào song song 5 khối tính (`FA`, `AND`, `OR`, `XOR`, `NOT`) + dây dịch `SHL`/`SHR` từ slice kề → chọn bằng cây 6× `cell_mux2` → đệm 2× `cell_inv` → `Result`. Carry `c1..c4` lan từ slice 0 lên 3 → gating `NOR(S2,S1)+NAND+INV` → `Cout`.
  - *Lý do chọn:* thiết kế mô-đun cực gọn (làm 1 `slice_alu1b` nhân 4), dùng chung `cell_fa` cho `ADD/SUB`, đi dây thẳng hàng 6 bus `S0..S2B` trên `metal4`, `SHL/SHR` không tốn cổng.
- **Luồng EDA (`Spec → Xschem → Ngspice Pre → Magic Layout → DRC/LVS → PEX & Corners → Reverse RTL/Yosys`):**
  - Luồng Full-Custom cho phép kiểm soát hoàn toàn kích thước MOSFET, chia sẻ diffusion (Euler path), tầng kim loại `M1..M4` và sign-off ký sinh thực tế; phần RTL (`T70–T73`) bổ sung sau để vét cạn `2048/2048` trạng thái và benchmark tham khảo với Yosys `sky130_fd_sc_hd`.

### Câu B6. Tại sao phải chọn thứ tự nối Euler `A-C-D-B` mà không phải `A-B-C-D`? *(Ảnh #1)*
- **Mục đích:** Tìm một đường đi qua tất cả các transistor đúng 1 lần (**Euler Path**) chung thứ tự cổng cho **cả dải PMOS và NMOS** để diffusion chạy **liên tục không bị cắt đứt**, không mất khoảng hở `diff/tap.3`, bỏ contact tại nút nội bộ → giảm diện tích & giảm điện dung ký sinh cực D/S.
- **Chứng minh trực tiếp trên cổng `AOI22` ($Y = \overline{AB + CD}$) ở ảnh #1 của thầy:**
  - Mạng NMOS: `A` (`n1–GND`), `B` (`n1–Y`), `C` (`GND–n2`), `D` (`n2–Y`).
  - Mạng PMOS: `A` (`VDD–p1`), `B` (`VDD–p1`), `C` (`p1–Y`), `D` (`p1–Y`).
  - **Nếu xếp `A – B – C – D`:** ở NMOS đi từ `GND —[A]— n1 —[B]— Y`, điểm cuối của `B` là **`Y`**, nhưng cạnh `C` nối `GND` với `n2` (không nối `Y`) → **bắt buộc đứt đoạn diffusion giữa `B` và `C`**!
  - **Nếu xếp `A – C – D – B`:**
    - NMOS: `n1 —[A]— GND —[C]— n2 —[D]— Y —[B]— n1` (**1 dải liên tục 100%**).
    - PMOS: `VDD —[A]— p1 —[C]— Y —[D]— p1 —[B]— VDD` (**1 dải liên tục 100%**).
    - Cả 4 thanh `poly` `A, C, D, B` thẳng hàng dọc trên–dưới!
- **Áp dụng ngay trong chính mạch ALU 4-bit của bạn:**
  - **`cell_nand2` (`gen_cell_nand2.tcl`):** NMOS nối tiếp `GND — [Gate B] — net1 — [Gate A] — Y` *(không cần contact ở `net1`)*; PMOS song song `VDD — [Gate B] — Y — [Gate A] — VDD` *(chung drain `Y` ở giữa, thẳng hàng `B, A`)*.
  - **`cell_nor2` (`gen_cell_nor2.tcl`):** PMOS nối tiếp `VDD — [Gate A] — net1 — [Gate B] — Y`; NMOS song song `GND — [Gate A] — Y — [Gate B] — GND`.
  - **`cell_mux2` (`gen_cell_mux2.tcl`):** `pdiff: D0 — [Gate S] — Y — [Gate SB] — D1` và `ndiff: D0 — [Gate SB] — Y — [Gate S] — D1` *(chung `Y` ở tâm, 0 đứt đoạn diffusion)*.

### Câu B7. Mô phỏng biến thiên quy trình `TT, SS, FF`
- **Bản chất vật lý:** Biến thiên sai lệch chế tạo (chủ yếu là điện áp ngưỡng $V_{\text{th}}$, độ dày oxit và độ linh động hạt tải):
  - `FF` ($|V_{\text{th}}|$ thấp): dòng $I_{\text{on}}$ mạnh nhất → **nhanh nhất**, nhưng dòng rò dưới ngưỡng $I_{\text{sub}} \propto \exp((V_{GS}-V_{\text{th}})/(nV_T))$ tăng theo hàm mũ.
  - `SS` ($|V_{\text{th}}|$ cao): dòng kéo yếu nhất → **chậm nhất (worst-case delay)**, rò tĩnh nhỏ nhất, $\text{PDP}$ lớn nhất.
- **Số liệu đo của `top_alu4` (`VDD=1.8V, 27°C, CL=10fF`, `reports/t53_comparison_metrics.csv`):**
  - Logic tại `19n/39n/59n`: đúng **100%** ở cả 6 góc.
  - `tpd_r3` Pre: `586.12 ps` (`ff`) < `822.59 ps` (`tt`) < `1260.34 ps` (`ss`).
  - `tpd_r3` Post PEX: `1263.54 ps` (`ff`) < `1755.04 ps` (`tt`) < **`2663.67 ps` (`ss`)** (tỷ lệ suy giảm PEX ổn định `2.11×–2.16×` ở cả 3 góc vì ký sinh RC chỉ phụ thuộc hình học `1174 C = 879.63 fF, 2594 R`).
  - `p_stat_avg` PEX: `9.88 nW` (`ss`) < `92.49 nW` (`tt`) < **`2387.77 nW` (`ff`)** (**tăng `241.6×` từ `ss` lên `ff`**; gần như bằng Pre `2390.25 nW` vì rò tĩnh do $V_{\text{th}}$ MOSFET chứ không do dây RC).

### Câu B8. Tối ưu hóa Nỗ lực Logic (Logical Effort) & Xác định kích thước ô *(Ảnh #2)*
- **Bộ công thức chuẩn (khớp ảnh #2):**
  - Nỗ lực 1 tầng: $d = g \cdot h + p$, với $h = \frac{C_{\text{out}}}{C_{\text{in}}}$ và $g_{\text{INV}}=1,\ g_{\text{NAND2}}=\frac{4}{3},\ g_{\text{NOR2}}=\frac{5}{3}$.
  - Trên đường găng $N$ tầng:
    $$G = \prod_{i=1}^{N} g_i, \qquad B = \prod_{i=1}^{N} b_i, \qquad H = \frac{C_L}{C_{\text{in,đầu}}}, \qquad F = G \cdot B \cdot H$$
  - Trễ cực tiểu khi mọi tầng có cùng nỗ lực tối ưu $\hat{f} = F^{1/N}$ → $D_{\min} = N F^{1/N} + \sum p_i$.
  - **Xác định kích thước từng ô từ cuối về đầu:**
    $$C_{\text{in},i} = \frac{g_i \cdot b_i}{\hat{f}} \cdot C_{\text{out},i} \implies W_i \propto C_{\text{in},i}$$
- **Giải thích trên chính ALU 4-bit của bạn:**
  1. **Tại sao chọn kích thước ô cơ sở `L = 0.15 µm`, `Wn = 0.42 µm`, `Wp = 0.84 µm`?**
     `0.42 µm` là độ rộng tối thiểu sạch contact/margin trong `sky130A`; đặt $W_p / W_n = 2:1$ để bù $\mu_n \approx 2\mu_p$, cân bằng sườn xuống/lên ($t_{\text{PHL,R3}} = 813.16\ \text{ps}$ vs $t_{\text{PLH,R3}} = 832.02\ \text{ps}$ Pre `tt`).
  2. **Giải thích nút cổ chai bằng Logical Effort (`RR_T53.md`):**
     - `B0 → c1` chiếm `25.2%–28.6%` vì đi qua `Xxor_b` (`2` tầng `NAND2`, mỗi tầng $g=4/3$, nút `n1` rẽ nhánh $b=2$ → $G \cdot B \approx (4/3)^2 \times 2 \approx 3.56$).
     - **`c3 → Result3` chiếm tới `42.2%–46.2%` (`743.32 ps` PEX `tt`, gấp `2.006×` nhánh `c3 → Cout`)** vì sau `XOR2` (`Sum3`), tín hiệu đi qua **3 tầng `cell_mux2` TG nối tiếp không khuếch đại** (trở kháng nối tiếp cộng dồn $O(k^2)$) rồi mới tới `Xbuf1 → Xbuf2` cùng size `1×` kéo $C_L = 10\ \text{fF} + C_{\text{wire}}$.
  3. **3 bước tối ưu cho thế hệ sau (nếu thầy hỏi "cải thiện sao cho nhanh hơn?"):**
     (1) Dùng công thức $C_{\text{in},i} = \frac{g_i b_i}{\hat{f}} C_{\text{out},i}$ **tăng kích thước đệm ngõ ra `Xbuf2` (`2×/4×`)** và thay cây 3-TG bằng CMOS tĩnh tái tạo dòng; (2) Thay `cell_xor2` (`4× NAND2`) + ripple-carry bằng Mirror-FA hoặc Carry-Lookahead 4-bit; (3) Mở rộng dây `metal3/4` bus dài, đặt cặp via kép tại nút găng và nới thưa 7 track `metal2` ở `Channel 2`.
