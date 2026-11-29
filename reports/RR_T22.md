# RUN REPORT – RR_T22

- Task ID: T22
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 13:34:10 +07 2026 – Sun Nov 29 13:41:11 +07 2026
- Commit git: `723daf013ce7407233e02c2f488a06aa12bfee3a` (`T22: testbench va mo phong pre-layout SHL SHR cho top_alu4`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T21 | PASS` + Task Card `T22` vào `INBOX.md`, gắn tag `pass-T21` trên commit `e26fff1c7906d0069ce35ec504804a5097323cb3`.
2. Tạo testbench SPICE `sim/tb/tb_alu4_shift.spice` nạp `sim/pre_layout/top_alu4.spice` (488 MOSFET) và `sky130.lib.spice tt`:
   - Nguồn `VDD = 1.8 V`, nối `GND` của `Xalu` trực tiếp về 0.
   - Tụ tải `CL = 10 fF` tại đủ 5 ngõ ra: `Result0, Result1, Result2, Result3, Cout`.
   - Nguồn ngõ vào PWL với `tr = tf = 100 ps`, 10 vector (5 SHL + 5 SHR), mỗi vector giữ 20 ns (tổng 200 ns).
   - Thiết lập `.tran 50p 200n` và đo 50 điện áp `.meas tran` tại cuối mỗi khoảng giữ (`AT = 19n, 39n, ..., 199n`).
   - Xuất dữ liệu waveform `sim/pre_layout/tb_alu4_shift_wave.dat` qua `wrdata`.
3. Chạy mô phỏng Ngspice batch (`logs/T22_shift.log` L1–18):
   `timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T22_ngspice.log sim/tb/tb_alu4_shift.spice'` → `EXIT_CODE: 0`.
4. Viết script kiểm tra độc lập `scripts/verify_t22_shift.py`, tính toán độc lập giá trị kỳ vọng 4-bit cho SHL (`(A << 1) & 0xF`) và SHR (`(A >> 1) & 0xF`), đọc trực tiếp `logs/T22_ngspice.log`, đối chiếu từng bit với ngưỡng logic ($< 0.1\text{ V} \to 0$, $> 1.7\text{ V} \to 1$), kiểm chứng riêng bit mới điền 0 ($R_0=0$ mọi SHL, $R_3=0$ mọi SHR) và $C_{out} = 0$ trên toàn bộ 10 vector.
5. Chạy kiểm tra tự động (`logs/T22_shift.log` L19–67):
   `timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t22_shift.py'` → `EXIT_CODE: 0` (khớp 10/10 vector, 50/50 bit, 100.00%).
6. Viết `reports/RR_T22.md`, cập nhật `TASKS.md` (`T21 → [x]`, `T22 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `sim/tb/tb_alu4_shift.spice` (`5783` B, `100` dòng) |
| Tạo | `sim/pre_layout/tb_alu4_shift_wave.dat` (`2083806` B, `4062` dòng) |
| Tạo | `scripts/verify_t22_shift.py` (`6939` B, `184` dòng) |
| Tạo | `logs/T22_shift.log` (`4838` B, `67` dòng) |
| Tạo | `logs/T22_ngspice.log` (`2204` B, `69` dòng) |
| Tạo | `reports/RR_T22.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Đầu log `logs/T22_ngspice.log` (L1–23):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t22 testbench: tb_alu4_shift (shl, shr: bit shifted out, edge zero-fill, cout gating)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 4062

  Measurements for Transient Analysis

r0_v00              =  1.21631e-06
r1_v00              =  1.80000e+00
r2_v00              =  1.21631e-06
r3_v00              =  1.21631e-06
cout_v00            =  1.21631e-06
```

Đầu ra nguyên văn từ `scripts/verify_t22_shift.py` trong `logs/T22_shift.log` (L21–67):
```text
===============================================================================================
KIEM TRA KET QUA MO PHONG PRE-LAYOUT: top_alu4 (SHL, SHR - 10 VECTORS)
Log file: logs/T22_ngspice.log
===============================================================================================
Vec  | Mo ta                              | Ky vong (C R3..0)  | Thuc do (V)                    | KQ  
-----------------------------------------------------------------------------------------------
V00  | SHL 0001 (B=0000, thuong)          | C=0 R=0010         | C=0 R=0010 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2163e-06 V, R3= 1.2163e-06 V, R2= 1.2163e-06 V, R1= 1.8000e+00 V, R0= 1.2163e-06 V
-----------------------------------------------------------------------------------------------
V01  | SHL 0101 (B=1111, xen ke)          | C=0 R=1010         | C=0 R=1010 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2133e-06 V, R3= 1.8000e+00 V, R2= 1.2167e-06 V, R1= 1.8000e+00 V, R0= 1.2168e-06 V
-----------------------------------------------------------------------------------------------
V02  | SHL 1000 (B=1111, A3 rot)          | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.3506e-06 V, R3= 8.9806e-07 V, R2= 1.2312e-06 V, R1= 8.9964e-07 V, R0= 1.2318e-06 V
-----------------------------------------------------------------------------------------------
V03  | SHL 1111 (B=1111, A3 rot, R0=0)    | C=0 R=1110         | C=0 R=1110 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2158e-06 V, R3= 1.8000e+00 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.2206e-06 V
-----------------------------------------------------------------------------------------------
V04  | SHL 0000 (B=1010, toan 0)          | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2386e-06 V, R3= 6.0590e-07 V, R2= 6.0348e-07 V, R1= 6.0691e-07 V, R0= 1.2435e-06 V
-----------------------------------------------------------------------------------------------
V05  | SHR 1000 (B=0000, thuong)          | C=0 R=0100         | C=0 R=0100 (PASS) | PASS
     | dien ap do duoc: Cout= 1.4258e-06 V, R3= 1.2128e-06 V, R2= 1.8000e+00 V, R1= 1.2135e-06 V, R0= 1.2139e-06 V
-----------------------------------------------------------------------------------------------
V06  | SHR 1010 (B=1111, xen ke)          | C=0 R=0101         | C=0 R=0101 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2097e-06 V, R3= 1.2181e-06 V, R2= 1.8000e+00 V, R1= 1.2188e-06 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V07  | SHR 0001 (B=1111, A0 rot)          | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2185e-06 V, R3= 1.2222e-06 V, R2= 1.2325e-06 V, R1= 1.2222e-06 V, R0= 1.2292e-06 V
-----------------------------------------------------------------------------------------------
V08  | SHR 1111 (B=1111, A0 rot, R3=0)    | C=0 R=0111         | C=0 R=0111 (PASS) | PASS
     | dien ap do duoc: Cout= 1.2423e-06 V, R3= 1.2199e-06 V, R2= 1.8000e+00 V, R1= 1.8000e+00 V, R0= 1.8000e+00 V
-----------------------------------------------------------------------------------------------
V09  | SHR 0000 (B=0101, toan 0)          | C=0 R=0000         | C=0 R=0000 (PASS) | PASS
     | dien ap do duoc: Cout= 1.3606e-06 V, R3= 1.2262e-06 V, R2= 1.2898e-06 V, R1= 1.2857e-06 V, R0= 1.2889e-06 V
-----------------------------------------------------------------------------------------------

TONG KET:
- So vector kiem tra: 10
- So bit kiem tra:    50 / 50 bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong
- Ti le khop:         100.00%
- Kiem chung R0 = 0 tren moi phep SHL (V00..V04): PASS (max R0 = 1.2435e-06 V < 0.1 V)
- Kiem chung R3 = 0 tren moi phep SHR (V05..V09): PASS (max R3 = 1.2262e-06 V < 0.1 V)
- Kiem chung Cout = 0 tren ca 10 vector: PASS (max Cout = 1.4258e-06 V < 0.1 V)

KET LUAN: TAT CA 10 VECTOR (50/50 BIT) KHOP 100% KY VONG TOAN HOC (EXIT_CODE: 0)
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
Lệnh sinh số liệu: `timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T22_ngspice.log sim/tb/tb_alu4_shift.spice'` (đo bằng `.meas tran` tại cuối mỗi khoảng giữ 20 ns, `AT = 19n, 39n, ..., 199n`).
File nguồn: `logs/T22_ngspice.log` (L18–67).

| Vector | S2 S1 S0 | A | B | Phép & Mô tả | Kỳ vọng C R[3:0] | Cout đo được (V) | R3 đo được (V) | R2 đo được (V) | R1 đo được (V) | R0 đo được (V) | Thực tế C R[3:0] | Kết quả |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V00** | 1 1 0 | `0001` | `0000` | SHL thường | C=0 R=0010 | `1.2163e-06` | `1.2163e-06` | `1.2163e-06` | `1.8000e+00` | `1.2163e-06` | C=0 R=0010 | **PASS** |
| **V01** | 1 1 0 | `0101` | `1111` | SHL xen kẽ (B=1111) | C=0 R=1010 | `1.2133e-06` | `1.8000e+00` | `1.2167e-06` | `1.8000e+00` | `1.2168e-06` | C=0 R=1010 | **PASS** |
| **V02** | 1 1 0 | `1000` | `1111` | SHL A3=1 rớt (B=1111) | C=0 R=0000 | `1.3506e-06` | `8.9806e-07` | `1.2312e-06` | `8.9964e-07` | `1.2318e-06` | C=0 R=0000 | **PASS** |
| **V03** | 1 1 0 | `1111` | `1111` | SHL A3 rớt, R0=0, cout_raw gate | C=0 R=1110 | `1.2158e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.2206e-06` | C=0 R=1110 | **PASS** |
| **V04** | 1 1 0 | `0000` | `1010` | SHL toàn 0 (B=1010) | C=0 R=0000 | `1.2386e-06` | `6.0590e-07` | `6.0348e-07` | `6.0691e-07` | `1.2435e-06` | C=0 R=0000 | **PASS** |
| **V05** | 1 1 1 | `1000` | `0000` | SHR thường | C=0 R=0100 | `1.4258e-06` | `1.2128e-06` | `1.8000e+00` | `1.2135e-06` | `1.2139e-06` | C=0 R=0100 | **PASS** |
| **V06** | 1 1 1 | `1010` | `1111` | SHR xen kẽ (B=1111) | C=0 R=0101 | `1.2097e-06` | `1.2181e-06` | `1.8000e+00` | `1.2188e-06` | `1.8000e+00` | C=0 R=0101 | **PASS** |
| **V07** | 1 1 1 | `0001` | `1111` | SHR A0=1 rớt (B=1111) | C=0 R=0000 | `1.2185e-06` | `1.2222e-06` | `1.2325e-06` | `1.2222e-06` | `1.2292e-06` | C=0 R=0000 | **PASS** |
| **V08** | 1 1 1 | `1111` | `1111` | SHR A0 rớt, R3=0, cout_raw gate | C=0 R=0111 | `1.2423e-06` | `1.2199e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=0111 | **PASS** |
| **V09** | 1 1 1 | `0000` | `0101` | SHR toàn 0 (B=0101) | C=0 R=0000 | `1.3606e-06` | `1.2262e-06` | `1.2898e-06` | `1.2857e-06` | `1.2889e-06` | C=0 R=0000 | **PASS** |

Xác nhận kiểm tra chuyên biệt theo yêu cầu của Task Card T22:
- Bit mới điền 0 khi SHL: $R_0 < 0.1\text{ V}$ trên cả 5 vector V00..V04 (max $R_0 = 1.2435\times 10^{-6}\text{ V}$).
- Bit mới điền 0 khi SHR: $R_3 < 0.1\text{ V}$ trên cả 5 vector V05..V09 (max $R_3 = 1.2262\times 10^{-6}\text{ V}$).
- Bit bị dịch ra ngoài không rò rỉ vào Cout:
  - V02 (SHL $A_3=1$ rớt ra ngoài): $C_{out} = 1.3506\times 10^{-6}\text{ V} < 0.1\text{ V}$.
  - V07 (SHR $A_0=1$ rớt ra ngoài): $C_{out} = 1.2185\times 10^{-6}\text{ V} < 0.1\text{ V}$.
- Khối gating Cout chặn triệt để tín hiệu cộng carry nội bộ khi $S_2=1$:
  - V03 (SHL $A=1111, B=1111 \to cout\_raw=1$): $C_{out} = 1.2158\times 10^{-6}\text{ V} < 0.1\text{ V}$.
  - V08 (SHR $A=1111, B=1111 \to cout\_raw=1$): $C_{out} = 1.2423\times 10^{-6}\text{ V} < 0.1\text{ V}$.
- Mức điện áp logic: Logic 1 đạt đúng $1.8000\text{ V}$ full rail-to-rail; Logic 0 đều $\le 1.4258\times 10^{-6}\text{ V} \ll 0.1\text{ V}$.

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/tb/tb_alu4_shift.spice` gọi `sim/pre_layout/top_alu4.spice`, `sky130.lib.spice tt`, đủ `CL=10 fF`, `VDD=1.8 V`, `tr=tf=100 ps`, giữ 20 ns/vector, phủ đủ 10 vector SHL/SHR | Có (`sim/tb/tb_alu4_shift.spice` L1–31) | 10 vector: 5 SHL + 5 SHR = 200 ns, 50 câu lệnh `.meas tran` |
| Ngspice chạy trả `EXIT_CODE: 0`, dùng KLU, không lỗi model/convergence | Có (`logs/T22_shift.log` L18, `logs/T22_ngspice.log` L12–14) | KLU solver, 4062 data rows, 0 lỗi |
| `scripts/verify_t22_shift.py` trả `EXIT_CODE: 0`, xác nhận khớp 100% (10/10 vector, 50/50 bit) | Có (`logs/T22_shift.log` L20–67) | Khớp 50/50 bit (100.00%) theo ngưỡng $< 0.1\text{ V} \to 0$, $> 1.7\text{ V} \to 1$ |
| Chứng minh $R_0 < 0.1\text{ V}$ ở mọi SHL và $R_3 < 0.1\text{ V}$ ở mọi SHR | Có (`logs/T22_shift.log` L62–63) | SHL max $R_0 = 1.2435\times 10^{-6}\text{ V}$; SHR max $R_3 = 1.2262\times 10^{-6}\text{ V}$ |
| Chứng minh $C_{out} < 0.1\text{ V}$ trên toàn bộ 10/10 vector | Có (`logs/T22_shift.log` L64) | Max $C_{out} = 1.4258\times 10^{-6}\text{ V}$ |
| `sim/pre_layout/tb_alu4_shift_wave.dat` > 0 B | Có (`sim/pre_layout/tb_alu4_shift_wave.dat`) | Kích thước `2083806` B (`4062` dòng) |
| Đã gắn `pass-T21`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T22.md` và commit Git | Có | Gắn tag `pass-T21` trên `e26fff1c7906d0069ce35ec504804a5097323cb3` |

## 6. Lỗi / cảnh báo (nguyên văn)
Trong `logs/T22_ngspice.log` (L4):
```text
Warning: m=xx on .subckt line will override multiplier m hierarchy!
```
(Cảnh báo mặc định của Ngspice với PDK Sky130, mô phỏng hoàn tất bình thường với KLU solver, không có lỗi runtime/convergence).

## 7. Điều chưa chắc / cần hỏi
Không tự phán quyết PASS. Báo cáo trạng thái `READY_FOR_REVIEW` và chờ phán quyết chính thức từ Gemini.

## 8. Nhật ký Git & Bằng chứng xác minh
- Tag `pass-T21` đã gắn trên commit `e26fff1c7906d0069ce35ec504804a5097323cb3`:
  `git tag -l "pass-*"` xác nhận có `pass-T21`.
- Commit cho task T22: `723daf013ce7407233e02c2f488a06aa12bfee3a`.
```text
commit 723daf013ce7407233e02c2f488a06aa12bfee3a
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 13:43:14 2026 +0700

    T22: testbench va mo phong pre-layout SHL SHR cho top_alu4

 CHANGELOG.md                          |    2 +
 INBOX.md                              |   56 +
 STATE.md                              |   19 +-
 TASKS.md                              |   11 +-
 logs/T21_logic.log                    |   19 +
 logs/T22_ngspice.log                  |   69 +
 logs/T22_shift.log                    |   67 +
 reports/RR_T21.md                     |   27 +-
 reports/RR_T22.md                     |  162 ++
 scripts/verify_t22_shift.py           |  184 ++
 sim/pre_layout/tb_alu4_shift_wave.dat | 4062 +++++++++++++++++++++++++++++++++
 sim/tb/tb_alu4_shift.spice            |  100 +
 12 files changed, 4764 insertions(+), 14 deletions(-)
```
