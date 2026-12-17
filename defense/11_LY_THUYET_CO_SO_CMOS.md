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
