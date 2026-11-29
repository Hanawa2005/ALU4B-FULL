# RUN REPORT – RR_T21

- Task ID: T21
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 13:23:42 +07 2026 – Sun Nov 29 13:29:47 +07 2026
- Commit git: `e26fff1c7906d0069ce35ec504804a5097323cb3` (`T21: testbench va mo phong pre-layout AND OR XOR NOT cho top_alu4`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T20 | PASS` + Task Card `T21` vào `INBOX.md`, gắn tag `pass-T20` trên commit `da9ace4dfa968c2d2ec1fb5e962a55f3f71c3ce0`.
2. Tạo testbench SPICE `sim/tb/tb_alu4_logic.spice` nạp `sim/pre_layout/top_alu4.spice` (488 MOSFET) và `sky130.lib.spice tt`:
   - Nguồn `VDD = 1.8 V`, nối `GND` của `Xalu` trực tiếp về 0.
   - Tụ tải `CL = 10 fF` tại đủ 5 ngõ ra: `Result0, Result1, Result2, Result3, Cout`.
   - Nguồn ngõ vào PWL với `tr = tf = 100 ps`, 12 vector (3 AND + 3 OR + 3 XOR + 3 NOT), mỗi vector giữ 20 ns (tổng 240 ns).
   - Thiết lập `.tran 50p 240n` và đo 60 điện áp `.meas tran` tại cuối mỗi khoảng giữ (`AT = 19n, 39n, ..., 239n`).
   - Xuất dữ liệu waveform `sim/pre_layout/tb_alu4_logic_wave.dat` qua `wrdata`.
3. Chạy mô phỏng Ngspice batch (`logs/T21_logic.log` L1–17):
   `timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T21_ngspice.log sim/tb/tb_alu4_logic.spice'` → `EXIT_CODE: 0`.
4. Viết script kiểm tra độc lập `scripts/verify_t21_logic.py`, tính toán độc lập giá trị kỳ vọng 4-bit cho AND, OR, XOR, NOT, đọc trực tiếp `logs/T21_ngspice.log`, đối chiếu từng bit với ngưỡng logic ($< 0.1\text{ V} \to 0$, $> 1.7\text{ V} \to 1$), kiểm chứng riêng `V09 == V10` (NOT độc lập B) và `Cout = 0` trên 12/12 vector.
5. Chạy kiểm tra tự động (`logs/T21_logic.log` L18–72):
   `timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t21_logic.py'` → `EXIT_CODE: 0` (khớp 12/12 vector, 60/60 bit, 100%).
6. Viết `reports/RR_T21.md`, cập nhật `TASKS.md` (`T20 → [x]`, `T21 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `sim/tb/tb_alu4_logic.spice` |
| Tạo | `sim/pre_layout/tb_alu4_logic_wave.dat` (`2500362` B, `4874` dòng) |
| Tạo | `scripts/verify_t21_logic.py` |
| Tạo | `logs/T21_logic.log` (`72` dòng) |
| Tạo | `logs/T21_ngspice.log` (`2554` B, `79` dòng) |
| Tạo | `reports/RR_T21.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Đầu log `logs/T21_ngspice.log` (L1–22):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t21 testbench: tb_alu4_logic (and, or, xor, not: normal + edge vectors + cout gating)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 4874

  Measurements for Transient Analysis

r0_v00              =  1.21631e-06
r1_v00              =  1.21631e-06
r2_v00              =  1.21631e-06
r3_v00              =  1.80000e+00
cout_v00            =  1.21631e-06
```

Đầu ra nguyên văn từ `scripts/verify_t21_logic.py` trong `logs/T21_logic.log` (L19–72):
```text
===============================================================================================
KIEM TRA KET QUA MO PHONG PRE-LAYOUT: top_alu4 (AND, OR, XOR, NOT - 12 VECTORS)
Log file: logs/T21_ngspice.log
===============================================================================================
Vec  | Mo ta                          | Ky vong (C R3..0)  | Thuc do (V)                    | KQ  
-----------------------------------------------------------------------------------------------
V00  | AND 1010 & 1100                | C=0 R=1000         | C=0 R=1000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2163e-06 V, R3= 1.8000e+00 V, R2= 1.2163e-06 V, R1= 1.2163e-06 V, R0= 1.2163e-06 V
-----------------------------------------------------------------------------------------------
V01  | AND 1111 & 1111 (cout_raw=1)   | C=0 R=1111         | C=0 R=1111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2157e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V02  | AND 1111 & 0000 (mask 0)       | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2162e-06 V, R3= 1.2178e-06 V, R2= 1.2178e-06 V, R1= 1.2178e-06 V, R0= 1.2178e-06 V
-----------------------------------------------------------------------------------------------
V03  | OR  1010 | 0101 (xen ke)       | C=0 R=1111         | C=0 R=1111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2171e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V04  | OR  0000 | 0000 (toan 0)       | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.4367e-06 V, R3= 2.6795e-06 V, R2= 5.9433e-07 V, R1= 2.7089e-06 V, R0= 5.9142e-07 V
-----------------------------------------------------------------------------------------------
V05  | OR  1111 | 1111 (cout_raw=1)   | C=0 R=1111         | C=0 R=1111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.1546e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V06  | XOR 1010 ^ 1100 (thuong)       | C=0 R=0110         | C=0 R=0110 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2746e-06 V, R3= 1.9629e-06 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.9297e-06 V
-----------------------------------------------------------------------------------------------
V07  | XOR 1111 ^ 1111 (cout_raw=1)   | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2151e-06 V, R3= 1.2173e-06 V, R2= 6.7782e-07 V, R1= 3.6549e-07 V, R0= 1.2129e-06 V
-----------------------------------------------------------------------------------------------
V08  | XOR 1010 ^ 0101 (doi nhau)     | C=0 R=1111         | C=0 R=1111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2162e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V09  | NOT ~1010 (B=0000)             | C=0 R=0101         | C=0 R=0101 (PASS) | PASS
     | dien ap do duoc: Cout= 1.1042e-06 V, R3= 1.4070e-06 V, R2= 1.8000e+00 V, R1= 1.4053e-06 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V10  | NOT ~1010 (B=1111)             | C=0 R=0101         | C=0 R=0101 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2087e-06 V, R3= 1.2163e-06 V, R2= 1.8000e+00 V, R1= 1.2163e-06 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V11  | NOT ~0000 (B=1010)             | C=0 R=1111         | C=0 R=1111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2165e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------

TONG KET:
- So vector kiem tra: 12
- So bit kiem tra:    60 / 60 bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong
- Ti le khop:         100.00%
- Kiem chung NOT doc lap B (V09 == V10): PASS
  V09 (~1010, B=0000) -> R=0101, C=0
  V10 (~1010, B=1111) -> R=0101, C=0
- Kiem chung Cout = 0 tren ca 12 vector: PASS

KET LUAN: TAT CA 12 VECTOR (60/60 BIT) KHOP 100% KY VONG TOAN HOC (EXIT_CODE: 0)
EXIT_CODE: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
*(Lệnh sinh số liệu: `ngspice -b -o logs/T21_ngspice.log sim/tb/tb_alu4_logic.spice` và `python3 scripts/verify_t21_logic.py`)*

| Vector | Phép | Toán hạng `A, B` | Thời điểm đo | Kỳ vọng `Cout R[3:0]` | Điện áp `v(Cout)` | Điện áp `v(R3)` | Điện áp `v(R2)` | Điện áp `v(R1)` | Điện áp `v(R0)` | Logic đo được | File nguồn (.meas) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `V00` | AND | `1010 & 1100` | 19 ns | `C=0 R=1000` | `1.2163e-06` V | `1.8000e+00` V | `1.2163e-06` V | `1.2163e-06` V | `1.2163e-06` V | `C=0 R=1000` | `logs/T21_ngspice.log` L18–22 |
| `V01` | AND | `1111 & 1111` | 39 ns | `C=0 R=1111` | `1.2157e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `C=0 R=1111` | `logs/T21_ngspice.log` L23–27 |
| `V02` | AND | `1111 & 0000` | 59 ns | `C=0 R=0000` | `1.2162e-06` V | `1.2178e-06` V | `1.2178e-06` V | `1.2178e-06` V | `1.2178e-06` V | `C=0 R=0000` | `logs/T21_ngspice.log` L28–32 |
| `V03` | OR  | `1010 \| 0101` | 79 ns | `C=0 R=1111` | `1.2171e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `C=0 R=1111` | `logs/T21_ngspice.log` L33–37 |
| `V04` | OR  | `0000 \| 0000` | 99 ns | `C=0 R=0000` | `1.4367e-06` V | `2.6795e-06` V | `5.9433e-07` V | `2.7089e-06` V | `5.9142e-07` V | `C=0 R=0000` | `logs/T21_ngspice.log` L38–42 |
| `V05` | OR  | `1111 \| 1111` | 119 ns | `C=0 R=1111` | `1.1546e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `C=0 R=1111` | `logs/T21_ngspice.log` L43–47 |
| `V06` | XOR | `1010 ^ 1100` | 139 ns | `C=0 R=0110` | `1.2746e-06` V | `1.9629e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.9297e-06` V | `C=0 R=0110` | `logs/T21_ngspice.log` L48–52 |
| `V07` | XOR | `1111 ^ 1111` | 159 ns | `C=0 R=0000` | `1.2151e-06` V | `1.2173e-06` V | `6.7782e-07` V | `3.6549e-07` V | `1.2129e-06` V | `C=0 R=0000` | `logs/T21_ngspice.log` L53–57 |
| `V08` | XOR | `1010 ^ 0101` | 179 ns | `C=0 R=1111` | `1.2162e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `C=0 R=1111` | `logs/T21_ngspice.log` L58–62 |
| `V09` | NOT | `~1010 (B=0000)` | 199 ns | `C=0 R=0101` | `1.1042e-06` V | `1.4070e-06` V | `1.8000e+00` V | `1.4053e-06` V | `1.8000e+00` V | `C=0 R=0101` | `logs/T21_ngspice.log` L63–67 |
| `V10` | NOT | `~1010 (B=1111)` | 219 ns | `C=0 R=0101` | `1.2087e-06` V | `1.2163e-06` V | `1.8000e+00` V | `1.2163e-06` V | `1.8000e+00` V | `C=0 R=0101` | `logs/T21_ngspice.log` L68–72 |
| `V11` | NOT | `~0000 (B=1010)` | 239 ns | `C=0 R=1111` | `1.2165e-06` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `1.8000e+00` V | `C=0 R=1111` | `logs/T21_ngspice.log` L73–77 |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/tb/tb_alu4_logic.spice` gọi trực tiếp `sim/pre_layout/top_alu4.spice`, `sky130.lib.spice tt`, đủ `CL = 10 fF` trên 5 ngõ ra, `VDD = 1.8 V`, `tr = tf = 100 ps`, giữ 20 ns/vector, phủ đủ 12 vector cho AND, OR, XOR, NOT | Có (`sim/tb/tb_alu4_logic.spice` L1–31) | 3 AND + 3 OR + 3 XOR + 3 NOT, tổng 240 ns |
| Ngspice chạy trả `EXIT_CODE: 0`, dùng KLU, không lỗi model/convergence | Có (`logs/T21_logic.log` L1–17, `logs/T21_ngspice.log` L11–13) | `Using KLU as Direct Linear Solver`, `No. of Data Rows : 4874` |
| `scripts/verify_t21_logic.py` trả `EXIT_CODE: 0`, xác nhận khớp 100% (12/12 vector, 60/60 bit), chứng minh NOT không phụ thuộc B (V09, V10) và Cout < 0.1 V trên toàn bộ 12/12 vector (kể cả khi A=1111, B=1111) | Có (`logs/T21_logic.log` L18–72) | Khớp 60/60 bit (100.00%); V09==V10 PASS; Cout < 0.1 V PASS |
| `sim/pre_layout/tb_alu4_logic_wave.dat > 0` B; đã gắn `pass-T20`, cập nhật `TASKS.md` (`T20 → [x]`, `T21 → [R]`), `STATE.md`, `CHANGELOG.md`, `reports/RR_T21.md` và commit Git sạch | Có (`sim/pre_layout/tb_alu4_logic_wave.dat`, `reports/RR_T21.md`) | `2500362` B, `4874` dòng; commit ghi ở mục 8 |

## 6. Lỗi / cảnh báo (nguyên văn)
- Cảnh báo chuẩn SKY130 trong `logs/T21_ngspice.log` (L4):
  ```text
  Warning: m=xx on .subckt line will override multiplier m hierarchy!
  ```
- Không có lỗi mô hình, không có cảnh báo hội tụ hay timestep nào khác.

## 7. Điều chưa chắc / cần hỏi
- (Không có điểm chặn. Sẵn sàng tiếp tục Task `T22`: testbench kiểm chứng các phép dịch SHL và SHR trên `top_alu4`.)
- (Không tự phán quyết PASS. Phán quyết do Gemini.)

## 8. Git log xác nhận
```text
commit e26fff1c7906d0069ce35ec504804a5097323cb3
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 13:29:47 2026 +0700

    T21: testbench va mo phong pre-layout AND OR XOR NOT cho top_alu4

 CHANGELOG.md                          |    3 +
 INBOX.md                              |   49 +
 STATE.md                              |   20 +-
 TASKS.md                              |   13 +-
 logs/T20_arith.log                    |   19 +
 logs/T21_logic.log                    |   72 +
 logs/T21_ngspice.log                  |   79 +
 reports/RR_T20.md                     |   27 +-
 reports/RR_T21.md                     |  153 ++
 scripts/verify_t21_logic.py           |  185 ++
 sim/pre_layout/tb_alu4_logic_wave.dat | 4874 +++++++++++++++++++++++++++++++++
 sim/tb/tb_alu4_logic.spice            |  112 +
 12 files changed, 5590 insertions(+), 16 deletions(-)
```
