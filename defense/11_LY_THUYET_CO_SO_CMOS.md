# SỔ TAY LÝ THUYẾT CƠ SỞ CMOS & BẢN CHẤT HOẠT ĐỘNG (ÔN NHANH BẢO VỆ)

> Tài liệu tổng hợp toàn bộ phần giải đáp nền tảng về **BJT vs CMOS**, **ON/OFF của PMOS–NMOS**, **nguyên lý truyền tin bằng điện áp**, **nạp/xả tụ trên waveform**, **dòng rò `µV`**, và **cách điều khiển đầu vào `PWL/PULSE`** — gắn trực tiếp với đồ án **ALU 4-bit Full-Custom (`sky130A`, `VDD = 1.8 V`)**.

---

## 1. Cổng `AND` 2 tầng (`NAND → NOT = AND`) & Khác biệt giữa BJT và CMOS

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

## 2. Hiểu `cell_inv` (`Mp` / `Mn`) bằng quy tắc **ON / OFF** & **2 cái van nước**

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

## 3. Nguyên tắc cốt lõi: CMOS truyền tin bằng **ĐIỆN ÁP**, cấm **chân hở (*Floating*)**

1. **Giữ tín hiệu liên tục không cần dòng chảy liên tục:**
   - **Điện áp (`V`)** giống như **áp suất nước**; **dòng điện (`I`)** giống như **nước chảy**.
   - Khi đầu vào đứng yên (ví dụ `A = 0, B = 0` liên tục), nhánh **ON vẫn đang nối thông sẵn** với `VDD` (hoặc `GND`), giữ chặt áp suất `1.8 V` (hoặc `0 V`) cho khối sau đọc liên tục dù dòng chảy `I ≈ 0`.
   - *Liên hệ ALU 4-bit:* vì là mạch tổ hợp nên hễ có nguồn `VDD`, khối `cell_fa` bên trong luôn tự cộng ngầm `A + B` → đó là lý do tầng `top_alu4` phải lắp **mạch gating `Cout`** (`NOR2 + NAND2 + INV`) để khóa `Cout = 0` ở 6 phép `AND..SHR`.
2. **Cấm tuyệt đối để hở đầu vào (*Floating Input*):**
   - Chân `G` cách điện nên nếu thả hở sẽ hút nhiễu trôi vào vùng giữa `~0.9 V` → cả `Mp` và `Mn` **cùng dẫn liên tục**, gây ngắn mạch `VDD → GND`, nóng mạch và ngõ ra sai logic.
   - Do đó trong mọi testbench, 100% chân vào (`A, B, S`) luôn phải nối rõ `0 V` hoặc `1.8 V` (kể cả `B` trong phép `NOT`).

---

## 4. Mức điện áp chuẩn CMOS `1.8 V` (`sky130A`) — Tránh nhầm `0.8 V` của TTL `5 V`

| Đại lượng | Hệ **CMOS `1.8 V` (`sky130A` — đồ án của bạn)** | Lưu ý tránh nhầm |
|---|---|---|
| **Mức logic `1`** | **`1.8 V`** *(đo thực tế: `1.8000 V`)* | Tiêu chí kiểm tra trong đồ án: `> 1.7 V` |
| **Mức logic `0`** | **`0 V`** *(đo thực tế: `0.14 – 3.58 µV`)* | **KHÔNG nói mức `0` là `0.8 V`!** (`0.8 V` là của họ **TTL `5 V`**; ở hệ `1.8 V`, `0.8 V` đã vượt \(V_{\text{th},n} \approx 0.45\text{–}0.6\ \text{V}\) và nằm sát vùng cấm `0.9 V`!) |
| **Mốc `0.9 V` (`50% VDD`)** | **Chỉ là mốc giữa để đo trễ `tpd`** | Không phải mức `0`, cũng không phải mức `1` |

---

## 5. Sườn chuyển `100 ps` vs Thời gian giữ `20 ns` & Bản chất Waveform nạp/xả tụ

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

## 6. Tại sao log mức `0` ra `1.2–3.6 µV` (chứ không bằng đúng `0.0 V`) & Vai trò thật của Dòng rò

- Trong bảng đo thật (`reports/t23_regression_table.md`), các mức `0` có giá trị **`0.14 – 3.58 µV`** (`1.2e-6 V` nhỏ hơn `1.8 V` gần 1 triệu lần → làm tròn là mức `0`).
- **Nguyên nhân vật lý:** Con **PMOS đang TẮT (OFF)** vẫn rỉ một **dòng rò dưới ngưỡng siêu nhỏ** (*subthreshold leakage* \(I_{\text{rò}}\), cỡ vài `nA`) từ `VDD` chảy qua điện trở dẫn \(R_{\text{on}}\) của **NMOS đang BẬT (ON)** xuống `GND`:
  $$V_{\text{mức 0}} = I_{\text{rò}} \cdot R_{\text{on}} \approx 1\text{–}3.6\ \mu\text{V}$$
- **Phân biệt chuẩn (tránh nói nhầm):**
  - **Con đang BẬT (ON)** mới là thứ giữ chặt điện áp `0 V / 1.8 V` giúp mạch hoạt động liên tục.
  - **Dòng rò (*leakage*)** là **nhược điểm không mong muốn** của con đang **TẮT (OFF)** (giống vòi nước khóa chặt nhưng gioăng vẫn rỉ giọt nhỏ — nếu lý tưởng `I_rò = 0` thì chip càng tiết kiệm điện hơn).

---

## 7. 4 Phương pháp điều khiển điện áp đầu vào CMOS liên tục

Mọi cách điều khiển đều phải thỏa 2 luật: **(1) luôn lái chủ động `0 V` hoặc `1.8 V` (không để hở)** và **(2) thời gian giữ mỗi trạng thái lớn hơn trễ đường găng (`T_giữ > 2.664 ns` ở PEX `ss`, tương ứng tối đa ~`375 MHz`)**.

| Môi trường | Cách điều khiển điện áp `0 V ↔ 1.8 V` | Ví dụ thực tế |
|---|---|---|
| **1. Trong chip thật (CPU)** | **CMOS lái CMOS** hoặc **Thanh ghi (`Register / Flip-Flop`) + xung `Clock`** | Thanh ghi đầu vào bơm liên tục `(A, B, S)` theo mỗi nhịp `Clock` (`T_clk > tpd`). |
| **2. Giao tiếp từ ngoài vào chip** | **Vi điều khiển / FPGA (GPIO)** + `I/O Buffer` / `Level Shifter` về `1.8 V` | Đưa dữ liệu từ mạch ngoài vào chân chip. |
| **3. Thử nghiệm tay trên board** | **Công tắc gạt 2 chiều** (`VDD / GND`) hoặc **nút nhấn + điện trở kéo (`pull-down/up 10 kΩ`)** | Đổi `11 → 10 → 01` mà chân không bao giờ bị thả hở. |
| **4. Mô phỏng Ngspice (đồ án)** | Nguồn áp **`DC`**, **`PULSE`**, và **`PWL`** *(Piecewise Linear — bảng hẹn giờ cặp `thời_điểm điện_áp`)* | Ví dụ đổi `(A, B)` theo thứ tự `11 → 10 → 01`:<br>`VinA A 0 PWL(0n 1.8 40n 1.8 40.1n 0 60n 0)`<br>`VinB B 0 PWL(0n 1.8 20n 1.8 20.1n 0 40n 0 40.1n 1.8 60n 1.8)` |
