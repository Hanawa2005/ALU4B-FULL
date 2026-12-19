# SỔ TAY LÝ THUYẾT CƠ SỞ CMOS & BẢN CHẤT HOẠT ĐỘNG (ÔN NHANH BẢO VỆ)

> Tài liệu tổng hợp toàn bộ phần nền tảng về **nguyên tắc làm việc của CMOS (`sky130A`, `VDD = 1.8 V`)**, **giải thích trực tiếp hình dạng Waveform**, **BJT vs CMOS**, **van nước ON/OFF**, **dòng rò `µV`**, và **điều khiển đầu vào `PWL/PULSE`** — gắn trực tiếp với đồ án **ALU 4-bit Full-Custom**.

---

## PHẦN A — TÓM TẮT CỐT LÕI (TRÌNH BÀY TRỰC TIẾP TRƯỚC GIẢNG VIÊN)

### A1. Lý thuyết & Nguyên tắc làm việc của mạch CMOS (`SKY130`, `VDD = 1.8 V`)

#### (a) Cấu trúc 2 nửa đối lập (*Complementary MOS*)
Mọi cổng CMOS tĩnh gồm 2 mạng transistor mắc ngược vai trò nhau:
- **Nửa trên — PMOS (nối `VDD = 1.8 V`):** **BẬT (ON)** khi `G = 0 V`, làm nhiệm vụ kéo ngõ ra lên mức **`1` (`1.8 V`)**. Làm rộng gấp đôi (`Wp = 0.84 µm` vs `Wn = 0.42 µm`) để bù độ linh động $\mu_n \approx 2\mu_p$, giúp kéo lên và kéo xuống nhanh cân bằng nhau.
- **Nửa dưới — NMOS (nối `GND = 0 V`):** **BẬT (ON)** khi `G = 1.8 V`, làm nhiệm vụ kéo ngõ ra xuống mức **`0` (`0 V`)**.
- **Quy tắc đối ngẫu:** nửa dưới NMOS nối tiếp (`AND`) ↔ nửa trên PMOS song song; nửa dưới song song (`OR`) ↔ nửa trên nối tiếp.

#### (b) 4 nguyên tắc vật lý cốt lõi
1. **Truyền thông tin bằng ĐIỆN ÁP (`1.8 V = 1`, `0 V = 0`), không bằng dòng điện liên tục:** chân `G` cách điện bằng lớp oxit nên không có dòng đi qua `G`; khối phía sau chỉ cần cảm nhận mức áp `1.8 V` hoặc `0 V` trên dây dẫn.
2. **Luôn có 1 nửa BẬT và 1 nửa TẮT ở trạng thái ổn định:** nửa đang BẬT ghim chặt ngõ ra ở `1.8 V` hoặc `0 V`, nửa đang TẮT chặn đường ngắn mạch `VDD → GND` → dòng tĩnh gần bằng `0` (chỉ còn dòng rò dưới ngưỡng cỡ `nA` không mong muốn).
3. **Cấm để hở đầu vào (*floating*):** đầu vào luôn phải nối chủ động tới `0 V` hoặc `1.8 V` (bởi cổng CMOS tầng trước, thanh ghi + `Clock`, hoặc nguồn `PWL/PULSE`). Nếu để hở lơ lửng quanh `~0.9 V`, cả PMOS và NMOS cùng dẫn gây ngắn mạch liên tục và ra logic rác.
4. **Chuyển trạng thái = Nạp / Xả tụ tải:** dây nối + chân `G` của khối kế tiếp tạo thành tụ tải `C_load`. Muốn đổi ngõ ra `0 → 1`, PMOS phải bơm dòng từ `VDD` nạp tụ lên `1.8 V`; muốn đổi `1 → 0`, NMOS phải xả tụ xuống `GND` về `0 V`.

---

### A2. Vì sao hoạt động của CMOS hiện lên đúng như hình trên sơ đồ Waveform?

Sơ đồ Waveform (Ngspice) thực chất là đồ thị ghi lại điện áp `V(t)` và dòng/công suất `P(t)` theo thời gian của quá trình nạp/xả tụ trên:

| Hình ảnh nhìn thấy trên Waveform | Bản chất vật lý bên trong mạch CMOS |
|---|---|
| **Đoạn phẳng ngang trên đỉnh (`1.8000 V`)** | Tụ đã nạp đầy 100%, PMOS đang nối thông giữ áp `1.8 V`, NMOS khóa → giữ mức `1` liên tục, dòng `≈ 0`. Độ dài đoạn này phụ thuộc thời gian giữ đầu vào. |
| **Đoạn phẳng ngang dưới đáy (`~1–3.6 µV ≈ 0 V`)** | Tụ đã xả cạn, NMOS đang nối thông giữ áp về `GND`, PMOS khóa → giữ mức `0` liên tục. Còn dư vài `µV` là do dòng rò nhỏ của PMOS chảy qua $R_{\text{on}}$ của NMOS. |
| **Cạnh lên nghiêng (`tr`: `10% → 90% VDD`)** | PMOS đang **nạp tụ tải** qua điện trở kênh dẫn $R_{\text{on},p}$ (`0 V → 1.8 V`) — tụ không thể nạp tức thì trong `0 ps` nên cạnh phải có độ nghiêng. |
| **Cạnh xuống nghiêng (`tf`: `90% → 10% VDD`)** | NMOS đang **xả tụ tải** qua điện trở kênh dẫn $R_{\text{on},n}$ (`1.8 V → 0 V`). |
| **Khoảng lệch ngang giữa sóng vào và sóng ra (`tpd` tại mốc `0.9 V`)** | **Trễ lan truyền (*Propagation Delay*)** — tổng thời gian nạp/xả nối tiếp qua từng tầng cổng từ đầu vào (`B0`) đến ngõ ra (`Result3`). Khi thêm `1174` tụ + `2594` trở ký sinh (Post-Layout), nạp/xả lâu hơn nên sóng ra bị dịch sang phải rõ rệt (`822.6 ps → 1755.0 ps`). |
| **Các mũi nhọn dựng lên trên đồ thị công suất `P(t)`** | Xảy ra đúng lúc có cạnh chuyển mạch: dòng từ `VDD` vọt lên để nạp các tụ (cộng chút dòng ngắn mạch thoáng qua lúc lướt qua `0.9 V`), nạp xong lại tụt bẹp xuống mức tĩnh `~92 nW`. |

> **Câu chốt 1 dòng (tổng kết toàn bộ nguyên lý):**
> Mạch CMOS điều khiển bằng **điện áp (`0 V / 1.8 V`)** để đóng–mở luân phiên PMOS/NMOS nhằm **nạp hoặc xả tụ ngõ ra**; đồ thị Waveform chính là hình ảnh trực tiếp của quá trình **giữ áp tĩnh** (đoạn ngang, dòng `≈ 0`) xen kẽ với các nhịp **nạp/xả tụ khi chuyển trạng thái** (cạnh lên/xuống `tr/tf`, độ lệch `tpd`, và các mũi nhọn công suất động).

---

### A3. Bảng tổng hợp 3 thông số thời gian `tr`, `tf`, `tpd` *(lưu ý ký hiệu đúng là `tpd` — Propagation Delay, không phải `tdp`)*

| Thông số | Tên đầy đủ | Ý nghĩa | Cách đo trên Waveform (`VDD = 1.8 V`) | Bản chất vật lý |
|---|---|---|---|---|
| **`tr`** | *Rise Time* (Thời gian lên) | Thời gian cạnh lên của sóng ngõ ra (cạnh dốc hay thoải) | Từ `10% → 90% VDD` (`0.18 V → 1.62 V`) trên sóng ra | Thời gian **PMOS nạp tụ tải** lên mức `1` |
| **`tf`** | *Fall Time* (Thời gian xuống) | Thời gian cạnh xuống của sóng ngõ ra | Từ `90% → 10% VDD` (`1.62 V → 0.18 V`) trên sóng ra | Thời gian **NMOS xả tụ tải** xuống mức `0` |
| **`tpd`** | *Propagation Delay* (Trễ lan truyền) | Khoảng thời gian sóng ra xuất hiện chậm hơn sóng vào | Đo từ `50% VDD` (`0.9 V`) của **VÀO** đến `50% VDD` (`0.9 V`) của **RA**: $t_{\text{pd}} = \dfrac{t_{\text{pHL}} + t_{\text{pLH}}}{2}$ | Tổng thời gian tín hiệu chui xuyên qua toàn bộ các tầng mạch từ vào đến ra |

- **Quy luật thay đổi cần nhớ:**
  - Tụ tải / ký sinh dây càng lớn (`Pre → Post PEX`: `1174 C + 2594 R`) hoặc transistor yếu hơn (góc `FF → TT → SS`) ⇒ **cả `tr`, `tf`, `tpd` đều tăng**.
  - Tốc độ hoạt động tối đa (tổ hợp lý thuyết) phụ thuộc trực tiếp vào `tpd`: $f_{\max} \approx \dfrac{1}{t_{\text{pd}}}$ (`tpd` càng nhỏ → mạch chạy càng nhanh).
- **Số liệu đo thật trên ALU 4-bit (`Result3`, `VDD = 1.8 V`, `CL = 10 fF`, nguồn `reports/t53_comparison_metrics.csv`):**
  - **Pre-Layout (`tt`):** `tpd_r3 = 822.59 ps` (`tphl = 813.16 ps`, `tplh = 832.02 ps`) · `tf_r3 = 101.39 ps`, `tr_r3 = 144.91 ps`.
  - **Post-Layout PEX (`tt`):** `tpd_r3 = 1755.04 ps` (`~2.13×`) · `tf_r3 = 135.10 ps`, `tr_r3 = 204.47 ps`.
  - **Post-Layout PEX qua 3 góc (`ff / tt / ss`):** `1263.54 ps` (`ff`) < `1755.04 ps` (`tt`) < `2663.67 ps` (`ss`).
- **Mẹo nhớ 5 giây (ví dụ xe chạy qua hầm):**
  - **`tpd`** = thời gian xe chạy xuyên từ **cửa vào sang cửa ra** của hầm (độ lệch từ VÀO sang RA).
  - **`tr` / `tf`** = thời gian xe **tăng tốc / phanh dừng** ngay tại cửa ra (độ nghiêng của riêng cạnh lên / cạnh xuống).

---

### A4. Cấu tạo & tác dụng 4 chân MOSFET (`G`, `S`, `D`, `B`) trên Schematic & Layout Magic (`sky130A`)

Mỗi con MOSFET (cả PMOS và NMOS) trong mạch CMOS đều có đúng **4 chân**: **`G, S, D, B`**:

| Chân | Tên tiếng Anh / Việt | Tác dụng chính | Trên sơ đồ `cell_inv` & Layout Magic (`sky130A`) |
|---|---|---|---|
| **`G`** | *Gate* (Cực Cổng) | Cần gạt điều khiển bằng điện áp: đặt điện áp để bật (**ON**) hay tắt (**OFF**) kênh dẫn giữa `D` và `S`. Cách điện bằng lớp oxit nên không có dòng chạy qua `G`. | Nối vào tín hiệu điều khiển/đầu vào (`A, B, S...`). Trên layout là **thanh `poly` màu đỏ**. |
| **`S`** | *Source* (Cực Nguồn) | Nơi xuất phát hạt tải (electron ở NMOS, lỗ trống ở PMOS). | • **PMOS:** thường nối lên `VDD` (`1.8 V`).<br>• **NMOS:** thường nối xuống `GND` (`0 V`).<br>Trên layout là một bên dải `pdiff` / `ndiff`. |
| **`D`** | *Drain* (Cực Máng) | Nơi thu hạt tải — dòng điện đi giữa `D` và `S` khi transistor ON để nạp/xả điện áp cho nút kế tiếp. | Thường nối chung vào ngõ ra (`Y`) hoặc nút nội bộ. Trên layout là bên còn lại của dải `pdiff` / `ndiff`. |
| **`B`** | *Body / Bulk* (Cực Nền/Đế) | Ghim áp nền silicon để: **(1)** khóa diode ký sinh (phân cực ngược), **(2)** chống chập cháy *Latch-up*, **(3)** ổn định điện áp ngưỡng $V_{\text{th}}$. | • **PMOS:** luôn nối lên `VDD` (trên layout là khối **`ntap`** trong `nwell`).<br>• **NMOS:** luôn nối xuống `GND` (trên layout là khối **`ptap`** trên nền `p-sub`). |

- **Quy tắc điều khiển nhanh giữa `G` và `S–D`:**
  - **NMOS** (`Wn = 0.42 µm`, `L = 0.15 µm`): `G = 1` (`1.8 V`) → **ON** (nối thông `D ↔ S` kéo xuống `GND`) · `G = 0` → **OFF**.
  - **PMOS** (`Wp = 0.84 µm`, `L = 0.15 µm`, có dấu tròn đảo ở `G`): `G = 0` (`0 V`) → **ON** (nối thông `S ↔ D` kéo lên `VDD`) · `G = 1` → **OFF**.
- **Lưu ý hình học:** Trong MOSFET cấu tạo đối xứng nên trên layout, `S` và `D` hoàn toàn giống nhau — vai trò `S` hay `D` chỉ xác định theo đầu nào có điện áp cao/thấp hơn (**ở PMOS đầu áp cao hơn là `S`, ở NMOS đầu áp thấp hơn là `S`**).

---

### A5. Góc quy trình `FF`, `TT`, `SS` (*Process Corners*)

**`FF`, `TT`, `SS`** là **3 góc quy trình** dùng để kiểm tra xem chip có còn chạy đúng không khi nhà máy đúc ra các con transistor hơi **nhanh hơn** hoặc **chậm hơn** lý thuyết do sai số chế tạo (biến thiên điện áp ngưỡng $V_{\text{th}}$, chiều dài kênh $L$, độ dày oxit $t_{\text{ox}}$, nồng độ pha tạp).

#### 1. Giải mã tên gọi *(chữ thứ 1 = NMOS, chữ thứ 2 = PMOS)*
- **`FF` (*Fast – Fast*):** cả NMOS và PMOS đều **nhanh nhất**.
- **`TT` (*Typical – Typical*):** cả NMOS và PMOS ở mức **trung bình / chuẩn** (mặc định).
- **`SS` (*Slow – Slow*):** cả NMOS và PMOS đều **chậm nhất**.
*(Mở rộng nếu thầy hỏi: còn có 2 góc lệch chéo `FS` = NMOS nhanh / PMOS chậm và `SF` = NMOS chậm / PMOS nhanh; đồ án khảo sát 3 góc chính `FF / TT / SS` để bao trọn biên tốc độ `SS` và biên dòng rò `FF`.)*

#### 2. Bản chất vật lý & So sánh trực tiếp 3 góc (đo thật trên `top_alu4` Post-Layout PEX, `1.8 V, 27 °C, CL = 10 fF`)

| Góc | Sai lệch vật lý cốt lõi | Trễ `tpd_r3` (PEX) | Rò tĩnh `p_stat_avg` (PEX) | `PDP` (PEX) | Ý nghĩa kiểm chứng |
|---|---|---:|---:|---:|---|
| **`FF`** | $|V_{\text{th}}|$ **thấp**, $L$ hơi ngắn, $t_{\text{ox}}$ mỏng → dòng kéo $I_{\text{on}}$ **mạnh nhất** | **`1263.54 ps`** *(nhanh nhất)* | **`2387.77 nW`** *(lớn nhất, gấp **`241.6×`** `SS`)* | `47.58 fJ` | **Biên xấu nhất về công suất rò tĩnh** (vì $I_{\text{sub}} \propto \exp\big(\frac{V_{GS}-V_{\text{th}}}{n V_T}\big)$ tăng hàm mũ khi $V_{\text{th}}$ giảm) |
| **`TT`** | Thông số danh định chuẩn nhà máy | **`1755.04 ps`** | **`92.49 nW`** | `61.80 fJ` | Mốc tham chiếu tiêu chuẩn |
| **`SS`** | $|V_{\text{th}}|$ **cao**, $L$ hơi dài, $t_{\text{ox}}$ dày → dòng kéo $I_{\text{on}}$ **yếu nhất** | **`2663.67 ps`** *(chậm nhất, gấp **`2.11×`** `FF`)* | **`9.88 nW`** *(nhỏ nhất)* | **`94.15 fJ`** | **Biên xấu nhất về tốc độ (*worst-case timing*)** — quyết định tần số tối đa an toàn (`~375.4 MHz` tổ hợp) |

- **Đối chiếu Pre-Layout (`tpd_r3`):** `586.12 ps` (`ff`) < `822.59 ps` (`tt`) < `1260.34 ps` (`ss`). Tỷ lệ suy giảm do ký sinh PEX ổn định ở `2.11× – 2.16×` trên cả 3 góc (vì điện dung/điện trở dây `1174 C + 2594 R` phụ thuộc hình học, không phụ thuộc góc transistor).
- **Cách chạy trong Ngspice:** Chỉ cần đổi đúng 1 chữ ở dòng `.lib`:
  ```spice
  .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice ff   * hoặc tt / ss
  ```

> **Mẹo nhớ 5 giây:** **`FF`** = chạy **nhanh nhất** nhưng **rò điện lớn nhất** (`2388 nW`); **`SS`** = chạy **chậm nhất** (`2.66 ns`, quyết định tốc độ chốt của chip) nhưng **rò điện nhỏ nhất** (`9.88 nW`); **`TT`** = nằm giữa làm chuẩn.

---

### A6. Biên dịch Bảng chân trị, So sánh Lý thuyết vs Mạch thật & Lý do chọn Logic / Layer

#### 1. Biên dịch Bảng chân trị (*Truth Table → Phương trình Boolean → Mạch CMOS*) — 4 bước chuẩn VLSI
1. **Bước 1 — Lập bảng chân trị:** liệt kê tổ hợp ngõ vào → ngõ ra mong muốn.
2. **Bước 2 — Chuyển sang biểu thức Boolean (SOP — tổng các tích):** gom các dòng có ngõ ra `= 1`, rút gọn đại số hoặc bìa Karnaugh.
3. **Bước 3 — Đổi sang cổng CMOS thuận lợi (`INV`, `NAND`, `NOR`):** áp dụng định lý De Morgan ($\overline{A \cdot B} = \overline{A} + \overline{B}$ và $X + Y = \overline{\overline{X} \cdot \overline{Y}}$) vì cổng CMOS tĩnh luôn có dấu đảo tự nhiên ở đầu ra (`NAND2` chỉ tốn `4T`, còn `AND2` tốn `6T`).
4. **Bước 4 — Ánh xạ sang transistor (nếu dựng leaf cell):** nửa dưới NMOS làm điều kiện kéo về `0` (nối tiếp = `AND`, song song = `OR`), nửa trên PMOS mắc ngược lại (đối ngẫu).

- **Ví dụ thực tế ngay trên `cell_fa` (cô Trang rất hay hỏi):**
  - `Sum = 1` ở 4 dòng có số bit `1` lẻ (`001, 010, 100, 111`) ⇒ $\text{Sum} = A \oplus B \oplus C_{\text{in}} = (A \oplus B) \oplus C_{\text{in}}$.
  - `Cout = 1` ở 4 dòng có từ 2 bit `1` trở lên (`011, 101, 110, 111`) ⇒
    $$C_{\text{out}} = AB + (A \oplus B) C_{\text{in}} \overset{\text{De Morgan}}{=} \overline{\overline{AB} \cdot \overline{(A \oplus B) C_{\text{in}}}}$$
  - **Biên dịch ra mạch thật (`cell_fa`):** thay vì dùng `AND + OR`, sau khi đổi De Morgan chỉ cần đúng **`2 × cell_xor2 + 3 × cell_nand2 = 44T`** — gọn và tái sử dụng đúng 2 khối đã có.

#### 2. So sánh Bảng chân trị (Lý thuyết) vs Làm mạch transistor thực tế (`top_alu4`)
Bảng chân trị là mô tả toán học lý tưởng (tức thì, không diện tích, không vật lý). Mạch transistor thực tế phải giải quyết **5 bài toán**: *(1) tái sử dụng phần cứng, (2) khóa tín hiệu chạy ngầm, (3) đệm dòng/khôi phục biên độ, (4) sai lệch áp thực (`1–3.6 µV`), (5) trễ `tpd` và công suất nạp/xả tụ*.

| Hạng mục | Trên Bảng chân trị (Lý thuyết) | Khi làm Mạch transistor thực tế (`top_alu4`) |
|---|---|---|
| **Phép `ADD (000)` & `SUB (001)`** | Viết thành 2 dòng riêng biệt (`A + B` và `A - B`). | Dùng chung đúng **1 bộ cộng `cell_fa`** nhờ biến đổi $A - B = A + \overline{B} + 1$: chỉ thêm `Xxor_b = B ⊕ S0` và nối `S0 → Cin0` → tiết kiệm gần nửa phần cứng số học. |
| **Phép dịch `SHL (110)`, `SHR (111)`** | Viết là 2 phép toán dịch bit. | Tốn **`0` transistor** — chỉ nối chéo dây `A_prev / A_next` từ slice kề (2 đầu biên nối `GND`) đưa thẳng vào `Xmux_11`. |
| **Cờ `Cout = 0` ở 6 phép `AND..SHR`** | Chỉ ghi gọn 1 chữ `Cout = 0`. | Trong mạch thật, `cell_fa` vẫn chạy ngầm nên `c4` vẫn lên `1` khi `A = 1111, B = 1111`. Bắt buộc lắp thêm **mạch gating `Cout`** (`NOR2 + NAND2 + INV = 10T`) ở `top_alu4` để khóa `Cout = 0`. |
| **Chọn 1 trong 8 kết quả** | Chỉ mô tả bằng lệnh chọn `S[2:0]`. | Dùng cây **`6 × cell_mux2` TG (`24T`)** (tiết kiệm 1 MUX vì `ADD/SUB` dùng chung dây `Sum`) + bắt buộc thêm **`2 × cell_inv` đệm ngõ ra** khôi phục dòng kéo tải `CL = 10 fF`. |
| **Mức logic & thời gian** | `0 / 1` lý tưởng, ra kết quả tức thì. | Đo thực tế Ngspice: mức `1 = 1.8000 V`, mức `0 = 0.14–3.58 µV`, cần thời gian lan truyền `tpd_r3 = 822.6 ps` (Pre) / `1755.0 ps` (PEX `tt`). |

#### 3. Lý do chọn cấu trúc Logic (4 quyết định thiết kế)
1. **Dùng `NAND2` làm gạch xây cho `XOR2` (`4× NAND2 = 16T`) và `FA` (`2× XOR2 + 3× NAND2 = 44T`):** trong CMOS, `NAND2` nhanh hơn `NOR2` vì `NAND2` mắc nối tiếp 2 NMOS linh động cao ($\mu_n \approx 2\mu_p$), còn `NOR2` mắc nối tiếp 2 PMOS chậm. Tái sử dụng `NAND2` giảm tối đa số leaf cell cần vẽ tay & kiểm DRC/LVS.
2. **Dùng Transmission-Gate `cell_mux2` (`4T`) cho cây MUX 8:1:** 1 MUX2 CMOS tĩnh tốn `~12T`, còn TG chỉ tốn **`4T`** (6 con chỉ `24T` thay vì `~72T`), lại truyền đủ biên độ `0 V ↔ 1.8 V` không sụt áp $V_{\text{th}}$.
3. **Đặt `2 × cell_inv` đệm ở ngõ ra mỗi slice:** bù nhược điểm 3 tầng TG nối tiếp không khuếch đại dòng và tăng trở kháng $R_{\text{on}}$; 2 inverter cuối giữ nguyên cực tính và tái tạo sườn xung mạnh kéo tải `10 fF`.
4. **Dùng chung `3 × cell_inv` tạo `S0B, S1B, S2B` ở tầng top:** thay vì đặt 3 inverter trong từng slice (`4 × 3 = 12` inverter), đặt chung ở tầng top chỉ tốn `3` inverter (`6T`), tiết kiệm **`18T`** và diện tích.

#### 4. Lý do vẽ trên từng Layer (`sky130A`: `diff → poly → li1 → M1 → M2 → M3 → M4`)
- **4 nguyên tắc phân tầng Layer:**
  1. Tầng càng thấp (`poly`, `li1`) → điện trở suất càng cao → chỉ nối cự ly siêu ngắn bên trong cell.
  2. Tầng kim loại càng cao (`M1 → M4`) → càng thoáng, ít vướng linh kiện bên dưới → dùng cho dây dài, bus toàn cục & I/O.
  3. **Định tuyến trực giao (*Manhattan routing*):** 2 tầng kim loại kề nhau đi vuông góc (ngang ↔ dọc) để bắt chéo không chập, chỉ đục via khi đổi hướng.
  4. **Dùng số tầng tối thiểu đủ sạch:** dừng ở `M4` (không leo lên `M5`) để giảm số lớp mặt nạ và giảm điện trở `via4`.

| Layer | Hướng ưu tiên | Nhiệm vụ cụ thể trong ALU 4-bit | Lý do chọn đúng layer này |
|---|---|---|---|
| **`poly + diff`** | `poly` dọc, `diff` ngang | Tạo thân MOSFET (`L = 0.15 µm`, `Wn = 0.42`, `Wp = 0.84 µm`) | Bắt buộc theo vật lý transistor; `poly` điện trở cao nên không đi dây dài, chỉ làm cực Gate. |
| **`li1` (`locali`)** | Tự do (ngắn nội bộ) | Nối cực `D/S/G` bên trong từng leaf cell (`inv`, `nand2`, `nor2`, `mux2`) | Lớp đặc trưng của `sky130A`: gom hết dây nhỏ nội bộ xuống `li1` để giải phóng hoàn toàn `M1` cho ray nguồn và pin. |
| **`metal1`** | **Ngang** | 2 ray nguồn `GND` (`Y = 0..0.48 µm`) và `VDD` (`Y = 3.12..3.60 µm`) chạy suốt chiều ngang `H = 3.6 µm` + pad pin cell | Khi xếp các leaf cell sát cạnh (*abutment*), 2 ray `VDD/GND` trên `M1` tự động nối thông thành 1 dải liên tục. |
| **`metal2`** | Ngang hành lang / Dọc nối cell | Đi dây nội bộ giữa 16 subcell trong `slice_alu1b` (`Channel 1`: 3 track, `Channel 2`: 7 track) + thanh nguồn dọc hai biên | Nằm ngay trên `M1`, pitch mịn, phù hợp mật độ dây dày trong 1 bit-slice. |
| **`metal3`** | Ngang trong `cell_fa` & Pin I/O top | Đi `Track 1..4` trong `cell_fa` (vuông góc dây dọc `M2`) + đưa 13 pin ngoài (`A0..3`, `B0..3`, `Result0..3`, `Cout`) ra hai biên trái/phải | Tránh kẹt đường với `M2` ở vùng đông dây (`cell_fa`) và đưa I/O ra biên thoáng sạch DRC. |
| **`metal4`** | **Dọc** | Chạy thẳng đứng 6 bus chọn `S0..S2B` từ hàng top xuyên suốt cả 4 slice + bus dịch bit `A_prev/A_next` | Dây dài đi qua toàn chip (`~100 µm`) cần tầng cao thoáng không vướng `M1–M3`. Dừng ở `M4` tránh được `via4/met5`, gọn `53.0 × 100.95 µm`. |

---

### A7. Đường Euler (*Euler Path*), DRC & LVS trên ALU 4-bit

#### 1. Đường Euler (*Euler Path*) là gì & Ghép liền Diffusion
- **Định nghĩa 2 tầng dễ nhớ nhất:**
  - **Nghĩa gốc trong Toán học ("vẽ 1 nét không nhấc bút"):** Đường Euler là đường đi trên đồ thị đi qua **mỗi cạnh đúng 1 lần, không lặp lại và không nhấc bút** *(từ bài toán 7 cây cầu của Leonhard Euler)*.
  - **Nghĩa trong thiết kế Layout CMOS (VLSI):** Biến mạch thành đồ thị với **nút điện (`VDD, GND, Y, net1...`) = đỉnh** và **mỗi transistor (`A, B, C, D...`) = cạnh nối `S ↔ D`**. Khi đó, **Đường Euler chung (*Common Euler Path*)** là thứ tự sắp xếp các thanh `poly` giống nhau ở trên và dưới sao cho đi qua hết mọi transistor (mỗi con đúng 1 lần) mà **không phải "nhấc bút" (không cắt đứt dải `diffusion`) trên cả `pdiff` (PMOS) lẫn `ndiff` (NMOS)**.
  - **Câu chốt 1 dòng:** *"Đường Euler trong layout CMOS là thứ tự sắp xếp các thanh cổng `poly` giống nhau cho cả PMOS và NMOS sao cho mọi transistor kế tiếp nhau đều chia sẻ chung cực Source/Drain — giúp vẽ cả dải `pdiff` và `ndiff` liền một nét không bị cắt đứt, nhờ đó giảm diện tích và tụ ký sinh."*

- **Thuật ngữ trên Layout Magic:**
  - **Vùng khuếch tán (`diffusion`: `pdiff` trên / `ndiff` dưới):** dải silicon pha tạp làm chân Source (`S`) và Drain (`D`) của các transistor.
  - **Thanh cổng (`poly`):** thanh màu đỏ chạy thẳng đứng từ trên xuống dưới, cắt qua `pdiff` và `ndiff` để tạo ra từng con PMOS/NMOS.
  - **Chia sẻ cực `S/D` (*Diffusion Sharing*):** hai transistor đứng cạnh nhau chỉ nằm chung trên **1 dải diffusion liên tục** khi chúng **có chung ít nhất 1 nút nối (`GND`, `VDD`, `Y`, hoặc nút nội bộ `net1`)**. Nếu không chung nút nào → bắt buộc **cắt đứt** dải diffusion → tốn thêm khe hở DRC (`diff/tap.3`), tốn diện tích ngang, tốn thêm contact/dây và tăng điện dung ký sinh cực `S/D`.

- **Áp dụng trực tiếp ngay trên 3 leaf cell thật của dự án (`scripts/gen_cell_*.tcl`):**
  1. **`cell_nand2` (`W = 3.000 µm`, thứ tự thanh poly `B` trái – `A` phải):**
     ```text
     PMOS (pdiff liền X=1.00..2.30µm):  VDD ──[Gate B]── Y (chung 1 contact) ──[Gate A]── VDD
                                                │                                  │
     Poly (2 thanh thẳng đứng):                 B                                  A
                                                │                                  │
     NMOS (ndiff liền X=1.00..2.30µm):  GND ──[Gate B]── net1 (0 cần contact!) ──[Gate A]── Y
     ```
     → Cả `pdiff` lẫn `ndiff` đều là **1 dải liền duy nhất**; riêng nút nội bộ `net1` nằm giữa `B` và `A` ở NMOS tự nối thẳng bằng silicon, **không cần đục lỗ contact** → cực nhỏ và giảm tụ ký sinh.
  2. **`cell_nor2` (`W = 3.000 µm`, thứ tự thanh poly `A` trái – `B` phải):**
     ```text
     PMOS (pdiff liền):  VDD ──[Gate A]── net1 (0 cần contact!) ──[Gate B]── Y
     NMOS (ndiff liền):  GND ──[Gate A]── Y (chung 1 contact)  ──[Gate B]── GND
     ```
  3. **`cell_mux2` (`W = 4.900 µm`, 2 công tắc TG ghép chung ngõ ra `Y` ở tâm):**
     ```text
     PMOS (pdiff liền X=0.98..4.57µm):  D0 ──[Gate S ]── Y (chung ở giữa) ──[Gate SB]── D1
     NMOS (ndiff liền X=0.98..4.57µm):  D0 ──[Gate SB]── Y (chung ở giữa) ──[Gate S ]── D1
     ```
     → Cả 2 dải `pdiff` và `ndiff` chạy liền 100%, **0 vết cắt diffusion**.

- **Chứng minh thêm trên ví dụ `AOI22` ($Y = \overline{AB + CD}$) trong ảnh mẫu của thầy (nếu thầy hỏi):**
  - Xếp **`A – B – C – D` (BỊ ĐỨT):**
    ```text
    NMOS:  GND ──[A]── n1 ──[B]── Y   ✂ (ĐỨT!)   GND ──[C]── n2 ──[D]── Y
    ```
    *(Sau `B` là nút `Y`, nhưng `C` nối `GND–n2` không dính tới `Y` ⇒ bắt buộc cắt diffusion giữa `B` và `C`!)*
  - Đổi sang **`A – C – D – B` (LIỀN MẠCH 100%):**
    ```text
    PMOS:  VDD ──[A]── p1 ──[C]── Y ──[D]── p1 ──[B]── VDD   (liền 1 dải!)
                  │          │          │          │
    Poly:         A          C          D          B         (4 thanh thẳng dọc!)
                  │          │          │          │
    NMOS:   n1 ──[A]── GND ─[C]── n2 ─[D]── Y ──[B]── n1     (liền 1 dải!)
    ```

#### 2. DRC (*Design Rule Check*) & Chứng minh loại bỏ lỗi DRC trên ALU 4-bit
- **3 nhóm luật DRC cốt lõi (`sky130A`, `drc(full)`, `drc euclidean on`, lưới `0.005 µm`):**
  1. **Min Width (độ rộng tối thiểu):** dây quá mảnh dễ bị đứt khi quang khắc/ăn mòn.
  2. **Min Spacing (khoảng cách tối thiểu):** 2 dây cùng lớp quá sát dễ bị dính chập cầu.
  3. **Min Enclosure / Overhang (viền bao quanh contact/via):** tránh hở tiếp điểm khi mặt nạ lệch nhẹ lúc chế tạo.
- **3 ví dụ lỗi DRC thật đã gặp và sửa về `0` trong dự án:**
  - `cell_inv` (`RR_T31`): sửa **8 lỗi `li.5`** (`locali` bao `contact` chưa đủ `≥ 0.080 µm`) và **2 lỗi `li.3`** (nâng `locali` Pin A cách Source `0.200 ≥ 0.170 µm`) → `0` lỗi.
  - `slice_alu1b` (`RR_T37`): sửa **4 lỗi `met2.2`** (`spacing M2 < 0.140 µm`) tại pad `via2` của `Xxor_b/B` & `Xxor_log/B` bằng cách dịch tâm pad lên `yc = 2.795 / 8.795 µm` đạt `0.150 ≥ 0.140 µm` → `0` lỗi.
  - `top_alu4` (`RR_T38`, `RR_T40`): lấp góc L đường `c4` bằng ô `0.340 × 0.340 µm` xóa `met3.1`, thêm pad `M4` chống `met4.2` → **8/8 khối sạch `0` lỗi**, xuất GDSII `top_alu4.gds` (`82166 B`) sạch `0` lỗi offgrid/CIF.
- **Cách chứng minh sống trên Magic GUI (`-d X11`):** vẽ thử 1 ô `met1` sát dây kế bên → ô `✓ DRC` lập tức chuyển đỏ + hiện vạch trắng → gõ `drc why` đọc luật vi phạm → nhấn `u` (Undo) quay lại `0 errors` *(không bấm Save)*.

#### 3. LVS (*Layout vs. Schematic*) — Khóa khớp mạch 5 cấp phân cấp
- **Quy trình 2 bước:** (1) **Magic** đọc `.mag` và trích xuất netlist thật `*_lay.spice` (gồm đúng hình học `W/L` và nút nối thực tế); (2) **Netgen** đối chiếu đồ thị mạch `*_lay.spice` vs `*_sch.spice` theo luật `sky130A_setup.tcl`.
- **Kết quả Sign-off (`T41`):** **`Circuits match uniquely.`** trên đủ **5 cấp phân cấp (8 khối)**, khớp đúng **488 MOSFET (`244P + 244N`)**, đủ **18 pins** (`A0..3`, `B0..3`, `S0..2`, `Result0..3`, `Cout`, `VDD`, `GND`), **`0` property error**.

---

### A8. Đường găng (*Critical Path*), Ký sinh Post-Layout PEX & Công suất / PDP

#### 1. Đường găng (*Critical Path*) & Lý do chọn vector `ADD: 1111 + 0000 → 0001`
- **Định nghĩa:** Đường găng là **con đường đi dài nhất (chậm nhất)** từ một ngõ vào tới một ngõ ra trong mạch. Tốc độ tối đa của toàn chip bị khóa bởi chính đường này ($f_{\max} \approx 1 / t_{\text{pd,max}}$).
- **Vì sao đường găng nằm ở phép `ADD` với `A = 1111`, kích `B0: 0 → 1`?**
  - Các phép `AND / OR / XOR / NOT / SHL / SHR` chỉ tính độc lập trong 1 bit-slice.
  - Riêng `ADD / SUB` dùng kiến trúc **Ripple-Carry**: bit nhớ phải truyền nối tiếp từ bit thấp lên bit cao. Khi giữ `A = 1111` và đổi `B: 0000 → 0001`, mọi tầng đều ở trạng thái truyền nhớ ($A_i = 1$), ép tín hiệu chạy xuyên qua cả 4 slice:
    ```text
    B0 ──► Xxor_b0 ──► FA0 ──► c1 ──► FA1 ──► c2 ──► FA2 ──► c3 ──► FA3(Sum) ──► 3×MUX2(TG) ──► 2×INV ──► Result3
    ```
  - **Chứng minh chuỗi lan truyền đơn điệu chặt** (đo thực tế tại mốc `0.9 V` ở Post-Layout `tt`, `T51_pex_critical_path.log`):
    `t_b0 (20.05 ns) < t_c1 (20.53 ns) < t_c2 (20.77 ns) < t_c3 (21.02 ns) < t_cout (21.39 ns) < t_r3 (21.77 ns)`.

#### 2. Phân rã 4 chặng đường găng — 2 nút cổ chai (`tt`, cạnh lên `B0`)

| Chặng đường găng | Pre-Layout `tt` (ps) | Tỷ trọng Pre | Post-Layout PEX `tt` (ps) | Tỷ trọng PEX | Lý do vật lý / cấu trúc mạch |
|---|---:|---:|---:|---:|---|
| **`B0 → c1` (Cổ chai #2)** | `210.12` | `25.8%` | `478.00` | `27.8%` | Chậm gần gấp đôi `c1 → c2` vì `B0` phải đi thêm qua `Xxor_b` (`B0 ⊕ S0`) + tầng `XOR` đầu của `FA0` rồi mới sinh `c1`. |
| **`c1 → c2`** | `115.64` | `14.2%` | `246.45` | `14.4%` | Chỉ đi qua nhánh `Cin → Cout` của `FA1` (`2` tầng `NAND2`). |
| **`c2 → c3`** | `116.45` | `14.3%` | `248.99` | `14.5%` | Tương tự `c1 → c2`, rất đều nhau (chứng tỏ 4 slice đối xứng). |
| **`c3 → Result3` (Cổ chai #1)** | **`370.95`** | **`45.6%`** | **`743.32`** | **`43.3%`** | **Chiếm gần nửa tổng trễ!** Đi qua `FA3 Sum (XOR2)` → `3` tầng `mux2` TG nối tiếp không khuếch đại → `2× INV` đệm `1×` kéo tải `CL = 10 fF`. |
| **Tổng (`tphl_r3`)** | **`813.16`** | **`100%`** | **`1716.76`** | **`100%`** | *(Nhánh `c3 → Cout` chỉ mất `370.58 ps` ở PEX `tt`, nhanh gấp đôi `c3 → Result3` vì không đi qua cây `3-MUX` TG!)* |

#### 3. Ảnh hưởng của Ký sinh Post-Layout PEX (`1174 C + 2594 R`) & Công suất / PDP
- **3 công thức công suất cốt lõi trong CMOS:**
  - **Công suất động (*Dynamic Power* — chiếm áp đảo khi mạch chạy):**
    $$P_{\text{dyn}} = \alpha \cdot C_{\text{tot}} \cdot V_{DD}^2 \cdot f$$
  - **Công suất tĩnh (*Static / Leakage Power* — khi mạch đứng yên):**
    $$P_{\text{stat}} = V_{DD} \cdot I_{\text{leak}}$$
  - **Tích Công suất – Trễ (*Power-Delay Product — PDP*, đơn vị `fJ`):**
    $$\text{PDP} = P_{\text{avg}} \cdot t_{\text{pd}}$$
    *(Năng lượng tiêu thụ trung bình cho mỗi phép tính / lần chuyển mạch — `PDP` càng nhỏ thì mạch vừa nhanh vừa tiết kiệm điện.)*

- **Bảng đối chiếu Pre-Layout vs Post-Layout PEX (`tt`, `1.8 V`, `27 °C`, `CL = 10 fF`, nguồn `reports/t53_comparison_metrics.csv`):**

| Chỉ số | Pre-Layout (`tt`) | Post-Layout PEX (`tt`) | Tỷ lệ Post / Pre |
|---|---:|---:|---|
| **`tpd_r3`** (trễ đường găng) | `822.59 ps` | `1755.04 ps` | **`2.13×`** (chậm hơn) |
| **`tpd_cout`** | `668.05 ps` | `1370.93 ps` | **`2.05×`** |
| **`p_stat_avg`** (rò tĩnh) | `95.40 nW` | `92.49 nW` | **`~0.97×`** (gần như không đổi) |
| **`p_avg_crit`** (công suất TB) | `19.35 µW` | `35.21 µW` | **`1.82×`** (tốn điện hơn) |
| **`p_peak_crit`** (công suất đỉnh) | `933.11 µW` | `734.63 µW` | **`0.79×`** (**GIẢM ~21%!**) |
| **`pdp_crit`** (`P_avg × tpd_r3`) | `15.91 fJ` | `61.80 fJ` | **`3.88×`** |

- **3 câu hỏi "ăn điểm tuyệt đối" giải thích bảng trên:**
  1. **Vì sao `tpd` tăng `2.13×` và `p_avg` tăng `1.82×` sau PEX?** Layout thật thêm **`1174` tụ ký sinh (`879.63 fF`) + `2594` điện trở dây `R`**: tụ lớn làm năng lượng nạp/xả $C_{\text{tot}} V_{DD}^2$ tăng (`1.82×`), tổ hợp $R \times C$ tăng làm trễ tăng (`2.13×`) ⇒ $\text{PDP} = P \times t_{\text{pd}}$ tăng khoảng $1.82 \times 2.13 \approx 3.88\times$.
  2. **Vì sao `p_stat_avg` gần như KHÔNG đổi (`95.4 nW` vs `92.5 nW`)?** Ở trạng thái tĩnh (điện áp đứng yên), tụ dây hở mạch DC không tiêu thụ dòng; công suất tĩnh chỉ do dòng rò $V_{\text{th}}$ của bản thân 488 MOSFET.
  3. **Vì sao `p_peak_crit` (công suất đỉnh) sau PEX lại GIẢM `~21%` (`933 → 735 µW`)?** Vì điện trở dây ký sinh `R` cản dòng đỉnh tức thời, đồng thời trễ dây làm các tầng cổng chuyển mạch **trải lệch nhau theo thời gian** thay vì dồn bật cùng một tích tắc như Pre-Layout lý tưởng!

---

### A9. Tối ưu hóa Nỗ lực Logic (*Logical Effort*) & Xác định kích thước ô

#### 1. Hiểu bản chất *Logical Effort* trong 20 giây
Giả sử có một chuỗi $N$ cổng nối tiếp phải kéo một tụ tải lớn $C_L$ ở ngõ ra:
- Nếu vẽ **tất cả đều nhỏ (`1×`)** → cổng cuối quá yếu, kéo $C_L$ rất lâu (**chậm!**).
- Nếu vẽ **tất cả đều to (`10×`)** → tụ ngõ vào của cổng sau quá to đè ngược lên cổng trước (**vừa chậm, vừa tốn diện tích & tốn điện!**).

⇒ **Logical Effort** là phương pháp toán học tính kích thước tối ưu **tăng dần hợp lý** cho từng tầng sao cho **tổng trễ từ đầu đến cuối nhỏ nhất** — giống chạy tiếp sức, **chia đều gánh nặng nỗ lực cho mọi tầng** thì tổng thời gian chạy ngắn nhất.

#### 2. 4 chữ cái cốt lõi (`g`, `h`, `b`, `p`)

| Ký hiệu | Tên gọi | Công thức / Giá trị cần thuộc | Ý nghĩa dễ nhớ |
|---|---|---|---|
| **`g`** | *Logical Effort* (Nỗ lực logic) | `INV: 1` · `NAND2: 4/3` · `NOR2: 5/3` | Độ "nặng nhọc" do cấu trúc cổng so với `INV` có cùng sức kéo (`NAND2 = 4/3` nhẹ hơn `NOR2 = 5/3` vì `NAND2` mắc nối tiếp NMOS nhanh, còn `NOR2` mắc nối tiếp PMOS chậm). |
| **`h`** | *Electrical Effort* (Nỗ lực điện) | $h = \dfrac{C_{\text{out}}}{C_{\text{in}}}$ | Tỷ số giữa tụ tải phải kéo và tụ ngõ vào của chính cổng đó. |
| **`b`** | *Branching Effort* (Nỗ lực rẽ nhánh) | $b = \dfrac{C_{\text{on-path}} + C_{\text{off-path}}}{C_{\text{on-path}}}$ | Dây đi thẳng sang 1 cổng thì `b = 1`; rẽ đôi sang 2 cổng giống nhau thì `b = 2`. |
| **`p`** | *Parasitic Delay* (Trễ ký sinh nội tại) | `INV: 1` · `NAND2 / NOR2: 2` | Trễ do tự bản thân cực D/S của cổng đó gây ra (kể cả khi chưa gắn tải ngoài). |

- **Trễ chuẩn hóa của 1 tầng cổng:** $d = g \cdot h + p$.

#### 3. 3 bước tính tối ưu kích thước cho đường găng $N$ tầng
1. **Bước 1 — Tính Tổng nỗ lực đường đi $F$:**
   $$G = \prod_{i=1}^{N} g_i, \qquad B = \prod_{i=1}^{N} b_i, \qquad H = \frac{C_L}{C_{\text{in,đầu}}}, \qquad F = G \cdot B \cdot H$$
2. **Bước 2 — Chia đều nỗ lực tối ưu $\hat{f}$ cho từng tầng:**
   $$\hat{f} = F^{1/N} \implies D_{\min} = N \cdot F^{1/N} + \sum_{i=1}^{N} p_i$$
3. **Bước 3 — Tính ngược kích thước từng ô từ tầng cuối ($i = N$) về đầu:**
   $$C_{\text{in},i} = \frac{g_i \cdot b_i}{\hat{f}} \cdot C_{\text{out},i} \implies W_i \propto C_{\text{in},i}$$
   *(Trong đó tầng cuối $C_{\text{out},N} = C_L$, còn các tầng trước $C_{\text{out},i} = C_{\text{in},i+1}$.)*

- **Ví dụ bấm nhanh trên bảng** *(áp dụng lên 2 tầng cuối `Xnand_cout → Xinv_cout → CL = 10 fF`, giả sử minh họa $C_{\text{in,đầu}} = 2\ \text{fF}$)*:
  - Tầng 1 (`NAND2`): $g_1 = 4/3,\ b_1 = 1$ · Tầng 2 (`INV`): $g_2 = 1,\ b_2 = 1$.
  - $G = \frac{4}{3} \times 1 = \frac{4}{3}$, $B = 1$, $H = \frac{10}{2} = 5 \implies F = \frac{4}{3} \times 1 \times 5 = 6.67$.
  - $N = 2$ tầng $\implies \hat{f} = \sqrt{6.67} \approx 2.58$.
  - Tính ngược tầng 2 (`Xinv_cout`): $C_{\text{in},2} = \frac{1 \times 1}{2.58} \times 10 \approx 3.88\ \text{fF}$ *(tức nên làm gấp ~`1.9×` cổng cơ sở thay vì giữ `1×`; kiểm tra lại tầng 1: $C_{\text{in},1} = \frac{(4/3)\times 1}{2.58} \times 3.88 \approx 2.00\ \text{fF}$, khớp chính xác!)*.

#### 4. Cách trả lời trung thực & ăn điểm cao khi gắn vào ALU 4-bit của bạn
*(Tuyệt đối không nói dối là đã tối ưu sizing Logical Effort cho cả `488T`, vì thầy nhìn netlist thấy toàn `0.42/0.84` sẽ bắt bẻ ngay!)*

1. **Lý do chọn kích thước ô cơ sở đồng nhất `1×` (`L = 0.15 µm`, `Wn = 0.42 µm`, `Wp = 0.84 µm`):**
   - `0.42 µm` đủ rộng sạch contact/margin trong `sky130A`; tỷ lệ $W_p / W_n = 2:1$ để bù $\mu_n \approx 2\mu_p$, giúp cân bằng sườn xuống/lên (`tphl_r3 = 813.16 ps` vs `tplh_r3 = 832.02 ps` ở Pre `tt`).
   - Giữ đồng nhất `1×` giúp chuẩn hóa toàn bộ leaf cell chung chiều cao `H = 3.600 µm`, ghép khít nhanh và sạch DRC/LVS 5 cấp.
2. **Dùng chính *Logical Effort* lý giải 2 nút cổ chai đã đo được (`RR_T53.md`):**
   - **Cổ chai #1 (`c3 → Result3`, `43–46%`):** tín hiệu đi qua `3` tầng `mux2` TG nối tiếp không khuếch đại dòng, rồi đến `Xbuf1 → Xbuf2` đang giữ cùng size `1×` phải gánh tải $C_L = 10\ \text{fF} + C_{\text{wire}}$ → nỗ lực điện $h$ ở tầng cuối rất cao!
   - **Cổ chai #2 (`B0 → c1`, `26–28%`):** đi qua `Xxor_b` (`4× NAND2`), nơi nút nội bộ `n1` rẽ nhánh $b = 2$ và đi qua `2` tầng `NAND2` ($g = 4/3$) → $G \cdot B \approx (4/3)^2 \times 2 \approx 3.56$.
3. **Đề xuất tối ưu cho thế hệ 2 bằng công thức *Logical Effort*:**
   - Áp dụng $C_{\text{in},i} = \frac{g_i b_i}{\hat{f}} C_{\text{out},i}$ để **tăng kích thước đệm cuối `Xbuf2` lên `2×–4×`** và chèn đệm tái tạo giữa cây MUX (hoặc đổi sang MUX CMOS tĩnh).
   - Thay `cell_xor2` (`4× NAND2`) + Ripple-Carry bằng **Mirror-FA** hoặc **Carry-Lookahead 4-bit** để rút ngắn trực tiếp số tầng $N$ trên đường găng.

---

## PHẦN B — GIẢI ĐÁP CHI TIẾT & CÁC ĐIỂM HAY NHẦM

### 1. Cổng `AND` 2 tầng (`NAND → NOT = AND`) & Khác biệt giữa BJT và CMOS

- **Tư duy ghép 2 tầng:**
  - Tầng 1 (`NAND`): \(N = \overline{A \cdot B}\)
  - Tầng 2 (`NOT`): \(C = \overline{N} = \overline{\overline{A \cdot B}} = A \cdot B\)
- **Bảng đường đi mạch BJT (`R1, Q1, Q2` + `R2, Q3`):**

| `A` | `B` | `Q1` | `Q2` | Nút trung gian `N` (`NAND`) | `Q3` | Ngõ ra `C` (`AND`) |
|---|---|---|---|---|---|---|
| `0` | `0` | OFF | OFF | **`1`** | ON | **`0`** |
| `0` | `1` | OFF | ON | **`1`** | ON | **`0`** |
| `1` | `0` | ON | OFF | **`1`** | ON | **`0`** |
| `1` | `1` | ON | ON | **`0`** | OFF | **`1`** |

- **So sánh với ALU 4-bit CMOS (`sky130A`) của bạn:**
  - Mạch BJT + điện trở `R1, R2` luôn hao dòng tĩnh chạy qua điện trở để giữ mức logic.
  - Mạch **CMOS** thay `R1, R2` bằng **PMOS kéo lên** và thay `Q1, Q2, Q3` bằng **NMOS kéo xuống** (`cell_nand2` + `cell_inv` = `6` MOSFET) → không cần điện trở, công suất tĩnh siêu nhỏ (toàn chip `488T` chỉ **`92.5 nW`** ở `tt`).

---

### 2. Hiểu `cell_inv` (`Mp` / `Mn`) bằng quy tắc **ON / OFF** & **2 cái van nước**

> **Tránh dùng chữ "mở"** (dễ nhầm giữa *mở công tắc = ngắt* và *mở transistor = dẫn*). Luôn dùng **ON (DẪN)** và **OFF (NGẮT/KHÓA)**.

```text
         [ Bồn nước đầy: VDD = 1.8 V ]
                       │
                 [ Van trên: Mp ]   <── ON khi A = 0 V
                       │
                       ├──────────►  [ Cái xô ở giữa: Ngõ ra Y ]
                       │             (tụ dây + chân G khối phía sau)
                 [ Van dưới: Mn ]   <── ON khi A = 1.8 V
                       │
            [ Cống thoát: GND = 0 V ]
```

- **Chân `G` (Gate) của MOSFET có lớp oxit cách điện** → **KHÔNG có dòng chạy xuyên qua chân `G`**. Điện áp ở chân `A` chỉ đóng vai trò **cần gạt tạo điện trường** điều khiển `Mp` và `Mn` đóng/ngắt đường nối `S ↔ D`.

| Đầu vào `A` | `Mp` (trên, nối `VDD`) | `Mn` (dưới, nối `GND`) | Dòng điện lúc chuyển mạch | Ngõ ra `Y` |
|---|---|---|---|---|
| **`A = 0 V` (`0`)** | **ON (Dẫn)** | **OFF (Khóa, 0 dòng)** | `VDD → Mp → Y` (**nạp tụ** lên `1.8 V`) | **`1` (`1.8 V`)** |
| **`A = 1.8 V` (`1`)** | **OFF (Khóa, 0 dòng)** | **ON (Dẫn)** | `Y → Mn → GND` (**xả tụ** xuống `0 V`) | **`0` (`0 V`)** |

- **Nối sang khối tiếp theo:** Dây `Y` của cổng trước nối thẳng vào chân `G` của khối sau. Khi `Mp` nạp dây `Y` lên `1.8 V`, khối sau lập tức nhận được mức áp `1` và tự bật/tắt; nạp đầy xong thì dòng tự dừng.

---

### 3. Nguyên tắc cốt lõi: CMOS truyền tin bằng **ĐIỆN ÁP**, cấm **chân hở (*Floating*)**

1. **Giữ tín hiệu liên tục không cần dòng chảy liên tục:**
   - **Điện áp (`V`)** giống như **áp suất nước**; **dòng điện (`I`)** giống như **nước chảy**.
   - Khi đầu vào đứng yên (ví dụ `A = 0, B = 0` liên tục), nhánh **ON vẫn đang nối thông sẵn** với `VDD` (hoặc `GND`), giữ chặt áp suất `1.8 V` (hoặc `0 V`) cho khối sau đọc liên tục dù dòng chảy `I ≈ 0`.
   - *Liên hệ ALU 4-bit:* vì là mạch tổ hợp nên hễ có nguồn `VDD`, khối `cell_fa` bên trong luôn tự cộng ngầm `A + B` → đó là lý do tầng `top_alu4` phải lắp **mạch gating `Cout`** (`NOR2 + NAND2 + INV`) để khóa `Cout = 0` ở 6 phép `AND..SHR`.
2. **Cấm tuyệt đối để hở đầu vào (*Floating Input*):**
   - Chân `G` cách điện nên nếu thả hở sẽ hút nhiễu trôi vào vùng giữa `~0.9 V` → cả `Mp` và `Mn` **cùng dẫn liên tục**, gây ngắn mạch `VDD → GND`, nóng mạch và ngõ ra sai logic.
   - Do đó trong mọi testbench, 100% chân vào (`A, B, S`) luôn phải nối rõ `0 V` hoặc `1.8 V` (kể cả `B` trong phép `NOT`).

---

### 4. Mức điện áp chuẩn CMOS `1.8 V` (`sky130A`) — Tránh nhầm `0.8 V` của TTL `5 V`

| Đại lượng | Hệ **CMOS `1.8 V` (`sky130A` — đồ án của bạn)** | Lưu ý tránh nhầm |
|---|---|---|
| **Mức logic `1`** | **`1.8 V`** *(đo thực tế: `1.8000 V`)* | Tiêu chí kiểm tra trong đồ án: `> 1.7 V` |
| **Mức logic `0`** | **`0 V`** *(đo thực tế: `0.14 – 3.58 µV`)* | **KHÔNG nói mức `0` là `0.8 V`!** (`0.8 V` là của họ **TTL `5 V`**; ở hệ `1.8 V`, `0.8 V` đã vượt \(V_{\text{th},n} \approx 0.45\text{–}0.6\ \text{V}\) và nằm sát vùng cấm `0.9 V`!) |
| **Mốc `0.9 V` (`50% VDD`)** | **Chỉ là mốc giữa để đo trễ `tpd`** | Không phải mức `0`, cũng không phải mức `1` |

---

### 5. Sườn chuyển `100 ps` vs Thời gian giữ `20 ns` & Bản chất Waveform nạp/xả tụ

```text
1.8 V ──────────────┐                        ┌──────────────
  (mức 1: giữ 20 ns)│                        │
  tụ ĐÃ nạp đầy     │◄─ tf = 100 ps          │◄─ tr = 100 ps
                    │   (cạnh xuống:         │   (cạnh lên:
                    │    NMOS ĐANG xả tụ)    │    PMOS ĐANG nạp tụ)
  0 V               └────────────────────────┘
                     (mức 0: tụ ĐÃ xả cạn, nằm yên 20 ns!)
```

- **Tại sao lướt qua `0.9 V` lúc đổi trạng thái không sao?** Vì sườn chuyển rất dốc (`tr = tf = 100 ps = 0.1 ns`), chỉ lướt qua `0.9 V` trong tích tắc (chỉ sinh một xung dòng ngắn mạch rất nhỏ) rồi lập tức khóa chặt ở `0 V` hoặc `1.8 V` suốt `20 ns` (gấp **200 lần** thời gian chuyển).
- **Ví dụ chuỗi `A = 1010 → 0000 → 10101010` qua `cell_inv`:**
  - Đoạn `1010` & `10101010`: `Mp` nạp tụ (`VDD → Y`) và `Mn` xả tụ (`Y → GND`) xen kẽ liên tục → tạo dòng từng xung ngắn, tốn **công suất động** (\(P_{\text{dyn}} \propto C_L V_{DD}^2 f\)).
  - Đoạn `0000` giữ yên: `Mp` vẫn nối thông giữ chặt `Y = 1.8 V`, `Mn` khóa chặt → dòng dừng về `≈ 0`, gần như không tốn điện.
- **Nhìn lên 2 loại đồ thị waveform Ngspice:**
  - **Đồ thị điện áp `V(t)`** ([09_t24_critical_path_waveform.png](08_ANH_TRINH_CHIEU/09_t24_critical_path_waveform.png)): cạnh lên (`tr`) là quá trình **PMOS nạp tụ**, cạnh xuống (`tf`) là **NMOS xả tụ**. Tụ càng lớn (như thêm `1174` tụ ký sinh PEX) thì nạp/xả càng lâu → trễ `tpd` tăng (`822.6 ps → 1755.0 ps`).
  - **Đồ thị công suất `P(t) = -VDD · i(Vvdd)`** ([10_t25_power_waveform.png](08_ANH_TRINH_CHIEU/10_t25_power_waveform.png)): mỗi **mũi nhọn** xuất hiện đúng lúc chuyển trạng thái (xung dòng nạp tụ); đoạn phẳng sát `0` giữa các mũi nhọn là trạng thái tĩnh.

---

### 6. Tại sao log mức `0` ra `1.2–3.6 µV` (chứ không bằng đúng `0.0 V`) & Vai trò thật của Dòng rò

- Trong bảng đo thật (`reports/t23_regression_table.md`), các mức `0` có giá trị **`0.14 – 3.58 µV`** (`1.2e-6 V` nhỏ hơn `1.8 V` gần 1 triệu lần → làm tròn là mức `0`).
- **Nguyên nhân vật lý:** Con **PMOS đang TẮT (OFF)** vẫn rỉ một **dòng rò dưới ngưỡng siêu nhỏ** (*subthreshold leakage* \(I_{\text{rò}}\), cỡ vài `nA`) từ `VDD` chảy qua điện trở dẫn \(R_{\text{on}}\) của **NMOS đang BẬT (ON)** xuống `GND`:
  $$V_{\text{mức 0}} = I_{\text{rò}} \cdot R_{\text{on}} \approx 1\text{–}3.6\ \mu\text{V}$$
- **Phân biệt chuẩn (tránh nói nhầm):**
  - **Con đang BẬT (ON)** mới là thứ giữ chặt điện áp `0 V / 1.8 V` giúp mạch hoạt động liên tục.
  - **Dòng rò (*leakage*)** là **nhược điểm không mong muốn** của con đang **TẮT (OFF)** (giống vòi nước khóa chặt nhưng gioăng vẫn rỉ giọt nhỏ — nếu lý tưởng `I_rò = 0` thì chip càng tiết kiệm điện hơn).

---

### 7. 4 Phương pháp điều khiển điện áp đầu vào CMOS liên tục

Mọi cách điều khiển đều phải thỏa 2 luật: **(1) luôn lái chủ động `0 V` hoặc `1.8 V` (không để hở)** và **(2) thời gian giữ mỗi trạng thái lớn hơn trễ đường găng (`T_giữ > 2.664 ns` ở PEX `ss`, tương ứng tối đa ~`375 MHz`)**.

| Môi trường | Cách điều khiển điện áp `0 V ↔ 1.8 V` | Ví dụ thực tế |
|---|---|---|
| **1. Trong chip thật (CPU)** | **CMOS lái CMOS** hoặc **Thanh ghi (`Register / Flip-Flop`) + xung `Clock`** | Thanh ghi đầu vào bơm liên tục `(A, B, S)` theo mỗi nhịp `Clock` (`T_clk > tpd`). |
| **2. Giao tiếp từ ngoài vào chip** | **Vi điều khiển / FPGA (GPIO)** + `I/O Buffer` / `Level Shifter` về `1.8 V` | Đưa dữ liệu từ mạch ngoài vào chân chip. |
| **3. Thử nghiệm tay trên board** | **Công tắc gạt 2 chiều** (`VDD / GND`) hoặc **nút nhấn + điện trở kéo (`pull-down/up 10 kΩ`)** | Đổi `11 → 10 → 01` mà chân không bao giờ bị thả hở. |
| **4. Mô phỏng Ngspice (đồ án)** | Nguồn áp **`DC`**, **`PULSE`**, và **`PWL`** *(Piecewise Linear — bảng hẹn giờ cặp `thời_điểm điện_áp`)* | Ví dụ đổi `(A, B)` theo thứ tự `11 → 10 → 01`:<br>`VinA A 0 PWL(0n 1.8 40n 1.8 40.1n 0 60n 0)`<br>`VinB B 0 PWL(0n 1.8 20n 1.8 20.1n 0 40n 0 40.1n 1.8 60n 1.8)` |

---

## PHẦN C — GIẢI THÍCH TỪNG THUẬT NGỮ THEO QUY TRÌNH 7 BƯỚC (CHO NGƯỜI MỚI)

### 0. Nền tảng trước khi bắt đầu
- **VLSI (Very Large Scale Integration) / Full-Custom:** Thiết kế vi mạch tích hợp quy mô lớn. **Full-Custom** nghĩa là bạn tự tay thiết kế từ từng linh kiện nhỏ nhất (transistor) chứ không để phần mềm tự động ghép sẵn — tốn công hơn nhưng hiểu sâu và kiểm soát tối đa.
- **PDK (`sky130A` – Process Design Kit):** "Bộ luật và thư viện linh kiện" do nhà máy đúc chip (SkyWater, công nghệ 130 nm) cung cấp. Nó chứa thông số điện của transistor (`nfet_01v8`, `pfet_01v8`) và quy tắc khoảng cách tối thiểu khi vẽ mạch vật lý.
- **Docker (`iic-osic-tools`):** "Chiếc hộp môi trường" đóng gói sẵn tất cả phần mềm thiết kế chip (`Xschem`, `Ngspice`, `Magic`, `Netgen`) và `PDK`. Nhờ nó, dự án chạy giống hệt nhau trên mọi máy tính.

### Bước 1 & 2: Vẽ sơ đồ nguyên lý & tạo khối (`Xschem`)
- **MOSFET (NMOS / PMOS):** Công tắc điện tử siêu nhỏ bằng silicon — là "viên gạch" cơ bản nhất cấu tạo nên mọi mạch số.
- **Transistor-level Schematic (`.sch`):** Bản vẽ sơ đồ mạch điện cho thấy từng con NMOS, PMOS được nối với nhau thế nào để tạo thành cổng logic (`INV`, `NAND`, `XOR`, `Full Adder`...) rồi ghép thành ALU 4-bit.
- **Symbol (`.sym` – Ký hiệu khối):** "Chiếc hộp đại diện" gom cả một sơ đồ phức tạp bên trong thành 1 hình gọn có các chân vào/ra (**Pin**). Giống như đóng gói một cụm LEGO để mang đi lắp lặp lại nhiều lần (thiết kế phân cấp: `cell` → `bit-slice` → `top_alu4`).
- **Netlist (`.spice`):** Bản dịch từ sơ đồ hình vẽ sang dạng văn bản (liệt kê linh kiện nào nối với dây nào) để phần mềm mô phỏng đọc được.

### Bước 3 & 4: Thiết kế bàn thử & kiểm tra chức năng (`Ngspice`, `Python`)
- **Testbench (`tb_*.spice`):** "Bàn thí nghiệm ảo". Tại đây bạn gắn mạch ALU vào nguồn điện (`VDD = 1.8 V`), cấp các chuỗi tín hiệu đầu vào thử nghiệm (**test vector**), và gắn tụ tải (`CL = 10 fF`) ở đầu ra để giả lập mạch khác nối sau nó.
- **Simulation / Transient Response (`.tran` – Mô phỏng quá độ):** Cho mạch chạy theo dòng thời gian (tính bằng nano-giây) để xem khi đầu vào bật/tắt `0 ↔ 1`, điện áp đầu ra biến thiên thế nào.
- **Verify Functionality (Kiểm chứng chức năng):** Đối chiếu đầu ra mô phỏng của mạch với kết quả đúng theo toán học (**Golden Model**) để chắc chắn cả 8 phép toán (`ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`) hoạt động đúng 100%.
- **RTL / Icarus Verilog / Yosys *(phần mở rộng kiểm chứng ngược)*:** Viết lại hành vi ALU bằng code phần cứng (Verilog) để máy chạy quét nhanh toàn bộ 2048 tổ hợp đầu vào và đối chiếu ngược lại với mạch transistor.

### Bước 5: Thiết kế mặt bằng vật lý (`Magic`, `Tcl`)
- **Layout (`.mag`):** Bản vẽ mặt bằng hình học thật của con chip (kích thước tính bằng micromet `µm`). Thay vì vẽ ký hiệu dây nối trừu tượng, bạn vẽ các hình chữ nhật xếp chồng theo nhiều lớp vật liệu thật: vùng bán dẫn, cực cổng Poly, các tầng dây kim loại (`M1`–`M4`) và các trụ nối giữa các tầng (**Via**).
- **Tcl script (`gen_*.tcl`):** Đoạn mã tự động hóa lệnh vẽ trong Magic, giúp dựng lại bản vẽ layout chính xác từng micromet mà không cần kéo chuột thủ công mỗi lần sửa.
- **GDSII (`.gds`):** Định dạng file tiêu chuẩn công nghiệp cuối cùng của bản vẽ layout — đây là file dùng để gửi sang nhà máy sản xuất chip (tape-out).

### Bước 6: Kiểm tra hợp lệ vật lý & đối khớp mạch (`Magic`, `Netgen`)
- **DRC (Design Rule Check – Kiểm tra luật thiết kế):** Quét bản vẽ layout xem có vi phạm giới hạn chế tạo của nhà máy không (ví dụ: dây mảnh quá dễ đứt, hai dây sát nhau quá dễ chập mạch). Yêu cầu bắt buộc: **0 lỗi**.
- **LVS (Layout vs. Schematic – So khớp Layout với Sơ đồ):** Phần mềm (`Magic`) đọc ngược bản vẽ layout để suy ra một netlist mới, rồi `Netgen` đem so sánh với netlist sơ đồ gốc ở Bước 1. Mục đích: bảo đảm vẽ layout không thiếu transistor, không nối nhầm dây hay thiếu chân. Đạt khi báo **`Circuits match uniquely`**.

### Bước 7: Phân tích dạng sóng, hiệu năng & độ trễ (`Ngspice`, `Magic PEX`, `Python/Matplotlib`)
- **Waveform (Dạng sóng):** Đồ thị vẽ điện áp (hoặc dòng điện) theo thời gian, giúp quan sát trực quan tín hiệu chuyển mức sạch hay bị méo/trễ.
- **Propagation Delay (`tpd`, `tphl`, `tplh` – Trễ lan truyền):** Thời gian tính từ lúc đầu vào đổi mức (đi qua ngưỡng 50% `VDD = 0.9 V`) cho tới khi đầu ra đổi theo.
  - `tphl`: trễ khi đầu ra chuyển từ mức cao xuống thấp (`1 → 0`).
  - `tplh`: trễ khi đầu ra chuyển từ mức thấp lên cao (`0 → 1`).
  - `tpd`: trễ trung bình = `(tphl + tplh) / 2`. Trễ càng nhỏ, chip chạy càng nhanh.
- **Rise / Fall time (`tr`, `tf`):** Thời gian để cạnh xung tăng từ 10% lên 90% `VDD` (hoặc giảm từ 90% xuống 10% `VDD`) — cho biết xung "dốc" hay "bị tù".
- **Critical Path (Đường găng):** Đường truyền tín hiệu dài nhất / chậm nhất trong mạch (với ALU 4-bit là đường bit nhớ `carry` lan lần lượt từ bit 0 → bit 1 → bit 2 → bit 3). Đường này quyết định tốc độ tối đa của cả ALU.
- **Power & PDP:**
  - **Static Power (`p_stat`):** Công suất rò khi mạch đứng yên không chuyển trạng thái.
  - **Average Power (`p_avg`):** Công suất tiêu thụ trung bình khi mạch hoạt động.
  - **PDP (Power–Delay Product):** `Công suất × Độ trễ` (đơn vị năng lượng, fJ) — cho biết tốn bao nhiêu năng lượng cho một phép chuyển mạch; càng nhỏ càng tốt.
- **Pre-Layout vs. Post-Layout PEX (Parasitic Extraction – Trích xuất ký sinh):**
  - **Pre-Layout:** Mô phỏng khi chỉ có sơ đồ lý tưởng (coi dây nối hoàn hảo, không cản trở dòng điện).
  - **Post-Layout PEX:** Sau khi có layout thật, `Magic` tính thêm **điện trở (`R`) và điện dung (`C`) ký sinh** tự sinh ra từ độ dài dây kim loại và khoảng cách giữa các lớp dây, rồi mô phỏng lại. Kết quả PEX chậm hơn nhưng phản ánh gần nhất hiệu năng chip thật.
- **Process Corners (`tt`, `ff`, `ss` – Góc quy trình sản xuất):** Khi đúc chip hàng loạt, thông số transistor luôn dao động nhẹ quanh giá trị chuẩn:
  - **`tt` (Typical–Typical):** Điều kiện tiêu chuẩn.
  - **`ff` (Fast–Fast):** Transistor chạy nhanh nhất (nhưng dòng rò điện tĩnh lớn nhất).
  - **`ss` (Slow–Slow):** Transistor chạy chậm nhất (dùng để kiểm tra tốc độ ở kịch bản xấu nhất).

---

## PHẦN D — LÝ THUYẾT QUY TRÌNH RTL-TO-GDSII & SO SÁNH VỚI LUỒNG FULL-CUSTOM CỦA DỰ ÁN

Trong thiết kế vi mạch (VLSI), có **2 luồng chính** để đi tới file cuối cùng là **GDSII (`.gds`)**:
- **Luồng RTL-to-GDSII (Semi-Custom / Standard-Cell ASIC Flow):** Thiết kế từ code hành vi (Verilog), dùng công cụ tự động tổng hợp thành cổng chuẩn có sẵn và tự động đặt khối – đi dây (P&R). Phù hợp chip số lớn (CPU, SoC hàng triệu–tỷ transistor).
- **Luồng Full-Custom (Transistor-to-GDSII — luồng chính của dự án):** Thiết kế thủ công từ từng transistor (`W/L`), tự ghép phân cấp, mô phỏng dạng sóng điện áp thật bằng SPICE và tự vẽ layout. Phù hợp để nắm bản chất vật lý CMOS, tối ưu từng nút mạch, hoặc thiết kế các khối cơ bản (standard cell, SRAM, analog).

### 1. Lý thuyết quy trình chuẩn RTL-to-GDSII (10 bước)

Quy trình RTL-to-GDSII chia làm 2 nửa rõ rệt: **Front-End (Logic)** và **Back-End (Vật lý / P&R)**.

#### A. Front-End (Thiết kế & xác minh logic)
1. **Spec & Architecture:** Chốt đặc tả (chức năng, giao diện chân, tốc độ mục tiêu, công suất).
2. **RTL Design (Verilog / SystemVerilog):** Mô tả hoạt động của mạch ở mức truyền thanh ghi (*Register Transfer Level*), chưa quan tâm đến transistor hay hình học.
3. **RTL Functional Simulation:** Chạy testbench logic (`0/1`) bằng trình mô phỏng số (`Icarus Verilog`, `Verilator`, `VCS`) để kiểm chứng 100% đúng bảng chân trị.
4. **Logic Synthesis & GLS (Gate-Level Simulation):** Công cụ tổng hợp (`Yosys`, `Design Compiler`) kết hợp thư viện Standard Cell (`.lib`, ví dụ `sky130_fd_sc_hd`) để dịch code RTL thành **Gate-Level Netlist** (danh sách các cổng có sẵn như `nand2_1`, `a21oi_1`, `xnor2_1`...), rồi mô phỏng lại (GLS) để chắc chắn không lệch logic.

#### B. Back-End / Physical Design (Place & Route → Sign-off)
5. **Floorplanning & PDN:** Xác định kích thước khung chip, đặt vị trí chân I/O và dựng lưới cấp nguồn `VDD`/`GND`.
6. **Placement:** Phần mềm tự động sắp xếp toàn bộ Standard Cell thành hàng và chèn các ô phụ trợ (`welltap`, `decap`, `filler`).
7. **CTS (Clock Tree Synthesis):** Xây dựng cây phân phối xung nhịp đều tới mọi Flip-Flop *(mạch tổ hợp thuần không có clock như ALU này thì không cần bước này)*.
8. **Routing:** Tự động đi dây kim loại (`M1–M5`) nối tất cả các cổng lại với nhau (Global Routing → Detailed Routing).
9. **Parasitic Extraction (SPEF) & STA (Static Timing Analysis):** Trích xuất điện trở/điện dung ký sinh ra file `.spef`, dùng công cụ phân tích thời gian tĩnh (`OpenSTA`, `PrimeTime`) kiểm tra đường găng, slack, setup/hold ở các góc `tt/ss/ff` mà không cần chạy SPICE từng xung.
10. **Physical Sign-off (DRC / LVS / Antenna) & GDSII Tape-out:** Kiểm sạch DRC/LVS (`Magic`/`KLayout`/`Netgen`) và xuất file `.gds` gửi nhà máy đúc chip.

### 2. So sánh từng giai đoạn: RTL-to-GDSII vs. Dự án ALU 4-bit

| Giai đoạn | Luồng RTL-to-GDSII (Chuẩn ASIC số) | Luồng chính trong dự án (Full-Custom `T00–T61`) | Phần mở rộng RTL trong dự án (`T70–T73`) |
|---|---|---|---|
| **1. Đặc tả** | Spec kiến trúc, timing, area | Chốt spec 8 phép toán, `SKY130A`, `VDD = 1.8 V`, `CL = 10 fF` ([DECISIONS.md](../DECISIONS.md)) | Dùng chung đúng spec 8 phép toán |
| **2. Mô tả thiết kế** | Viết code **RTL Verilog** | Tự thiết kế **Transistor-level Schematic & Symbol** 5 cấp (`cell` → `slice` → `top`, `488` MOSFET) bằng **Xschem** | Viết [alu4_rtl.v](../rtl/src/alu4_rtl.v) để kiểm chứng ngược |
| **3. Mô phỏng chức năng** | Mô phỏng logic `0/1` trên RTL (nhanh, quét hàng nghìn–triệu vector) | Mô phỏng **SPICE quá độ** trên **Ngspice-46** (điện áp thực `0 V / 1.8 V`, hồi quy `24` vector / `120` bit = `100%`) | Chạy **Icarus Verilog** vét cạn **2048/2048** tổ hợp, đối chiếu 3 chiều với Ngspice |
| **4. Tổng hợp logic** | **Yosys / ABC** tự động ánh xạ RTL sang thư viện Standard Cell `.lib` | **Không dùng tổng hợp tự động** — tự tối ưu mạch bằng tay ở mức transistor (định cỡ `Wn/Wp/L`, cây MUX transmission-gate, chia sẻ bộ cộng `ADD/SUB`) | Chạy **Yosys 0.64** (`sky130_fd_sc_hd`) + GLS `2048/2048` chỉ để **làm mốc so sánh (benchmark)** |
| **5. Thiết kế vật lý (Layout / P&R)** | Tự động **Floorplan → Place → CTS → Route** (OpenLane / OpenROAD) | Tự thiết kế layout từng cell (`H = 3.6 µm`), ghép `4× slice_alu1b` + khối điều khiển và đi dây `M1–M4` bằng **Magic + Tcl** | *(Không chạy P&R ở nhánh RTL)* |
| **6. Kiểm tra DRC & LVS** | Chạy cuối luồng P&R (Magic / KLayout / Netgen) | Chạy **bottom-up** sạch từng khối con (`8/8` khối `DRC = 0`, `LVS match uniquely` 5 cấp) bằng **Magic + Netgen** | *(Chỉ mới dừng ở mức logic GLS)* |
| **7. Ký sinh & Timing / Power** | Trích xuất `.spef` → phân tích tĩnh **STA** (`OpenSTA`) theo thư viện `.lib` | Trích xuất **PEX R+C thật** bằng **Magic** (`1174 C + 2594 R`) → chạy mô phỏng **SPICE động** trên **Ngspice** cho `tpd`, `tr/tf`, `Power`, `PDP` qua 3 góc `ff/tt/ss` | *(Chưa có P&R nên chưa có PEX/STA)* |
| **8. Đầu ra cuối** | File `.gds` sinh từ P&R | File [top_alu4.gds](../layout/top/top_alu4.gds) (`82166 B`, `5350.350 µm²`) sạch DRC/LVS | Netlist cổng [alu4_synth_sky130.v](../rtl/synth/alu4_synth_sky130.v) |

### 3. Đối chiếu số liệu thật trong dự án ([t72_synth_vs_custom.md](../rtl/results/t72_synth_vs_custom.md))

| Tiêu chí | Nhánh RTL + Yosys (`sky130_fd_sc_hd`, tham khảo) | Thiết kế chính Full-Custom (`top_alu4`) | Giải thích ngắn gọn |
|---|---|---|---|
| **Số khối / cell** | `66` standard cells (`26` loại) | `10` khối top (`4× slice_alu1b` + 6 cổng điều khiển; trải phẳng `64` cell cơ bản) | Yosys tận dụng cổng phức hợp có sẵn (`a21oi`, `maj3`, `xnor2`) |
| **Tổng MOSFET** | **`460` MOSFET** (`229N + 231P`) | **`488` MOSFET** (`244N + 244P`) | Bản Yosys ít hơn ~`5.7%` vì tối ưu phẳng trực tiếp bảng chân trị; bản Full-Custom ưu tiên kiến trúc **bit-slice đều đặn, dễ ghép & dễ kiểm chứng** |
| **Diện tích** | `401.635 µm²` *(chỉ là tổng diện tích lõi cell pre-P&R)* | `5350.350 µm²` tổng chip (`4684.400 µm²` vùng lõi, đã có dây `M1–M4`, nguồn, pin) | **Không so 1:1** vì số của Yosys chưa tính dây nối, tap/decap/filler và mật độ P&R |
| **Độ tin cậy vật lý** | Chỉ mới xác minh logic (GLS) | Đủ toàn bộ chuỗi sign-off: **DRC=0, LVS 5 cấp, PEX R+C, 3 corner `ff/tt/ss`, GDSII** | Chỉ bản Full-Custom có dữ liệu chip hoàn chỉnh |

### 4. Tóm tắt ưu – nhược điểm (rất hay gặp khi giảng viên hỏi vấn đáp)
- **RTL-to-GDSII:**
  - *Ưu:* Rất nhanh, mở rộng dễ lên mạch hàng triệu cổng, tối ưu logic tự động tốt, kiểm tra timing nhanh bằng STA.
  - *Nhược:* Phụ thuộc thư viện Standard Cell có sẵn, khó can thiệp sâu vào kích thước từng transistor hay cấu trúc đặc biệt (như transmission-gate).
- **Full-Custom (luồng chính dự án):**
  - *Ưu:* Kiểm soát 100% từ kích thước từng transistor, đường đi dây, lớp kim loại đến dạng sóng điện áp/dòng điện thật ở mức picosecond (`Ngspice`).
  - *Nhược:* Tốn nhiều công sức thiết kế và layout, không phù hợp để vẽ tay cho chip hàng triệu cổng.
- **Điểm cộng của đồ án:** Chọn **Full-Custom** làm trục chính (đúng tinh thần môn *VLSI Design*), đồng thời làm thêm nhánh **RTL + Yosys (`T70–T73`)** để **kiểm chứng ngược độc lập 2048/2048 tổ hợp** và có số liệu thực tế so sánh hai phương pháp thiết kế.
