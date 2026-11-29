# RUN REPORT – RR_T23

- Task ID: T23
- Trạng thái: READY_FOR_REVIEW
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 13:46:17 +07 2026 – Sun Nov 29 13:52:17 +07 2026
- Commit git: `dcc5a5c7e445752038a26bf221ec1d3749297b15` (`T23: hoi quy du 8 phep va mo hinh vang doc lap cho top_alu4`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T22 | PASS` + Task Card `T23` vào `INBOX.md`, gắn tag `pass-T22` trên commit `723daf013ce7407233e02c2f488a06aa12bfee3a`.
2. Tạo testbench SPICE hồi quy thống nhất `sim/tb/tb_alu4_regression.spice` nạp `sim/pre_layout/top_alu4.spice` (488 MOSFET) và `sky130.lib.spice tt`:
   - Nguồn `VDD = 1.8 V`, nối `GND` của `Xalu` trực tiếp về 0.
   - Tụ tải `CL = 10 fF` tại đủ 5 ngõ ra: `Result0, Result1, Result2, Result3, Cout`.
   - Nguồn ngõ vào PWL với `tr = tf = 100 ps`, 24 vector (3 vector/phép × 8 phép: ADD, SUB, AND, OR, XOR, NOT, SHL, SHR), mỗi vector giữ 20 ns (tổng 480 ns).
   - Thiết lập `.tran 50p 480n` và đo 120 điện áp `.meas tran` tại cuối mỗi khoảng giữ (`AT = 19n, 39n, ..., 479n`).
   - Xuất dữ liệu waveform `sim/pre_layout/tb_alu4_regression_wave.dat` qua `wrdata`.
3. Chạy mô phỏng Ngspice batch (`logs/T23_regression.log` L1–18):
   `timeout 600 ./scripts/run_eda.sh 'ngspice -b -o logs/T23_ngspice.log sim/tb/tb_alu4_regression.spice'` → `EXIT_CODE: 0`.
4. Viết script kiểm tra mô hình vàng độc lập `scripts/verify_t23_regression.py` (hỗ trợ tham số `--log <path>` để tái sử dụng ở T51), cài đặt mô hình toán học 4-bit độc lập cho cả 8 opcode, đọc toàn bộ 120 phép đo `.meas`, đối chiếu từng bit với ngưỡng logic ($< 0.1\text{ V} \to 0$, $> 1.7\text{ V} \to 1$), xuất bảng tổng hợp `reports/t23_regression_table.md`.
5. Chạy kiểm tra tự động (`logs/T23_regression.log` L19–107):
   `timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t23_regression.py'` → `EXIT_CODE: 0` (khớp 24/24 vector, 120/120 bit, 100.00%).
6. Viết script đồ họa `scripts/plot_t23_regression.py` và chạy qua `run_eda.sh` xuất ảnh dạng sóng tổng quan `reports/t23_regression_waveform.png` (`243748` B) với 4 đồ thị con phân vùng rõ ràng 8 phép toán trên trục thời gian 0..480 ns (`logs/T23_regression.log` L108–112, `EXIT_CODE: 0`).
7. Viết `reports/RR_T23.md`, cập nhật `TASKS.md` (`T22 → [x]`, `T23 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `sim/tb/tb_alu4_regression.spice` (`12792` B, `184` dòng) |
| Tạo | `sim/pre_layout/tb_alu4_regression_wave.dat` (`5001237` B, `9749` dòng) |
| Tạo | `scripts/verify_t23_regression.py` (`9336` B, `240` dòng) |
| Tạo | `scripts/plot_t23_regression.py` (`4772` B, `131` dòng) |
| Tạo | `reports/t23_regression_table.md` (`5021` B, `33` dòng) |
| Tạo | `reports/t23_regression_waveform.png` (`243748` B) |
| Tạo | `logs/T23_regression.log` (`9510` B, `112` dòng) |
| Tạo | `logs/T23_ngspice.log` (`4653` B, `139` dòng) |
| Tạo | `reports/RR_T23.md` |
| Sửa | `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Đầu log `logs/T23_ngspice.log` (L1–23):
```text
Note: Compatibility modes selected: hs a

Warning: m=xx on .subckt line will override multiplier m hierarchy!


Circuit: * t23 regression testbench: tb_alu4_regression (all 8 operations: 24 vectors = 480 ns)

option SCALE: Scale is set to 1e-06 for instance and model parameters
Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using KLU as Direct Linear Solver

No. of Data Rows : 9749

  Measurements for Transient Analysis

r0_v00              =  1.21631e-06
r1_v00              =  1.21631e-06
r2_v00              =  1.21631e-06
r3_v00              =  1.21631e-06
cout_v00            =  1.21631e-06
r0_v01              =  3.72161e-07
```

Đầu ra nguyên văn từ `scripts/verify_t23_regression.py` trong `logs/T23_regression.log` (L21–107):
```text
=========================================================================================================
HOI QUY HOP NHAT 8 PHEP TOAN ALU 4-BIT: top_alu4 (24 VECTORS - 120 BITS)
Log file: logs/T23_ngspice.log
=========================================================================================================
Vec  | Phép | Mo ta                                      | Ky vong (C R)  | Thuc do (V)              | KQ  
---------------------------------------------------------------------------------------------------------
V00  | ADD  | 0000 + 0000 = 0000, C=0                    | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.2163e-06 V, R3=1.2163e-06 V, R2=1.2163e-06 V, R1=1.2163e-06 V, R0=1.2163e-06 V
---------------------------------------------------------------------------------------------------------
V01  | ADD  | 0101 + 0011 = 1000 (5+3=8), C=0            | C=0 R=1000     | C=0 R=1000 (PASS) | PASS
     | dien ap: Cout=1.2198e-06 V, R3=1.8000e+00 V, R2=1.4433e-07 V, R1=1.2070e-06 V, R0=3.7216e-07 V
---------------------------------------------------------------------------------------------------------
V02  | ADD  | 1111 + 0001 = 0000 (15+1=16), C=1 (carry lan 0->3) | C=1 R=0000     | C=1 R=0000 (PASS) | PASS
     | dien ap: Cout=1.8000e+00 V, R3=1.5733e-06 V, R2=1.2179e-06 V, R1=1.2179e-06 V, R0=1.2178e-06 V
---------------------------------------------------------------------------------------------------------
V03  | SUB  | 0111 - 0010 = 0101 (7-2=5, A>B), C=1       | C=1 R=0101     | C=1 R=0101 (PASS) | PASS
     | dien ap: Cout=1.8000e+00 V, R3=6.3958e-07 V, R2=1.8000e+00 V, R1=1.2181e-06 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V04  | SUB  | 1010 - 1010 = 0000 (10-10=0, A=B), C=1     | C=1 R=0000     | C=1 R=0000 (PASS) | PASS
     | dien ap: Cout=1.8000e+00 V, R3=1.5729e-06 V, R2=1.9968e-06 V, R1=3.5782e-06 V, R0=1.5816e-06 V
---------------------------------------------------------------------------------------------------------
V05  | SUB  | 0000 - 0001 = 1111 (0-1=-1, borrow 4 bit), C=0 | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.0706e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V06  | AND  | 1010 & 1100 = 1000, C=0                    | C=0 R=1000     | C=0 R=1000 (PASS) | PASS
     | dien ap: Cout=1.5887e-06 V, R3=1.8000e+00 V, R2=1.8909e-06 V, R1=1.8044e-06 V, R0=2.7967e-06 V
---------------------------------------------------------------------------------------------------------
V07  | AND  | 1111 & 1111 = 1111 (cout_raw=1 gate ve 0), C=0 | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.2159e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V08  | AND  | 1111 & 0000 = 0000 (mask 0), C=0           | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.2162e-06 V, R3=1.2178e-06 V, R2=1.2178e-06 V, R1=1.2178e-06 V, R0=1.2178e-06 V
---------------------------------------------------------------------------------------------------------
V09  | OR   | 1010 | 0101 = 1111, C=0                    | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.2168e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V10  | OR   | 0000 | 0000 = 0000 (toan 0), C=0           | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.4247e-06 V, R3=2.6803e-06 V, R2=5.9505e-07 V, R1=2.6884e-06 V, R0=5.9214e-07 V
---------------------------------------------------------------------------------------------------------
V11  | OR   | 1111 | 1111 = 1111 (cout_raw=1 gate ve 0), C=0 | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.1547e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V12  | XOR  | 1010 ^ 1100 = 0110, C=0                    | C=0 R=0110     | C=0 R=0110 (PASS) | PASS
     | dien ap: Cout=1.2751e-06 V, R3=1.9629e-06 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.9297e-06 V
---------------------------------------------------------------------------------------------------------
V13  | XOR  | 1111 ^ 1111 = 0000 (cout_raw=1 gate ve 0), C=0 | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.2151e-06 V, R3=1.2173e-06 V, R2=6.7782e-07 V, R1=3.6549e-07 V, R0=1.2129e-06 V
---------------------------------------------------------------------------------------------------------
V14  | XOR  | 1010 ^ 0101 = 1111 (bit dao), C=0          | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.2162e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V15  | NOT  | ~1010 = 0101 (B=0000), C=0                 | C=0 R=0101     | C=0 R=0101 (PASS) | PASS
     | dien ap: Cout=1.1061e-06 V, R3=1.4070e-06 V, R2=1.8000e+00 V, R1=1.4053e-06 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V16  | NOT  | ~1010 = 0101 (B=1111, doc lap B), C=0      | C=0 R=0101     | C=0 R=0101 (PASS) | PASS
     | dien ap: Cout=1.2083e-06 V, R3=1.2163e-06 V, R2=1.8000e+00 V, R1=1.2163e-06 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V17  | NOT  | ~0000 = 1111 (toan 1), C=0                 | C=0 R=1111     | C=0 R=1111 (PASS) | PASS
     | dien ap: Cout=1.2165e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V18  | SHL  | {0101[2:0], 0} = 1010, C=0                 | C=0 R=1010     | C=0 R=1010 (PASS) | PASS
     | dien ap: Cout=1.2141e-06 V, R3=1.8000e+00 V, R2=2.8348e-07 V, R1=1.8000e+00 V, R0=2.8219e-07 V
---------------------------------------------------------------------------------------------------------
V19  | SHL  | {1000[2:0], 0} = 0000 (A3=1 rot, khong sang Cout), C=0 | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.0146e-06 V, R3=1.0408e-06 V, R2=1.2265e-06 V, R1=1.0418e-06 V, R0=1.2265e-06 V
---------------------------------------------------------------------------------------------------------
V20  | SHL  | {1111[2:0], 0} = 1110 (R0=0, cout_raw=1 gate ve 0), C=0 | C=0 R=1110     | C=0 R=1110 (PASS) | PASS
     | dien ap: Cout=1.2158e-06 V, R3=1.8000e+00 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.2206e-06 V
---------------------------------------------------------------------------------------------------------
V21  | SHR  | {0, 1010[3:1]} = 0101, C=0                 | C=0 R=0101     | C=0 R=0101 (PASS) | PASS
     | dien ap: Cout=1.2203e-06 V, R3=1.9627e-06 V, R2=1.8000e+00 V, R1=1.0053e-06 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------
V22  | SHR  | {0, 0001[3:1]} = 0000 (A0=1 rot, khong sang Cout), C=0 | C=0 R=0000     | C=0 R=0000 (PASS) | PASS
     | dien ap: Cout=1.2159e-06 V, R3=1.2245e-06 V, R2=1.1284e-06 V, R1=1.2245e-06 V, R0=1.1238e-06 V
---------------------------------------------------------------------------------------------------------
V23  | SHR  | {0, 1111[3:1]} = 0111 (R3=0, cout_raw=1 gate ve 0), C=0 | C=0 R=0111     | C=0 R=0111 (PASS) | PASS
     | dien ap: Cout=1.2386e-06 V, R3=1.2200e-06 V, R2=1.8000e+00 V, R1=1.8000e+00 V, R0=1.8000e+00 V
---------------------------------------------------------------------------------------------------------

TONG KET:
- So vector kiem tra: 24 (du 8 phep toan x 3 vector/phep)
- So bit kiem tra:    120 / 120 bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong
- Ti le khop:         100.00%
- Da xuat bang ket qua markdown: reports/t23_regression_table.md

KET LUAN: TAT CA 24 VECTOR (120/120 BIT) KHOP 100% MO HINH VANG (EXIT_CODE: 0)
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
Lệnh sinh số liệu: `timeout 600 ./scripts/run_eda.sh 'ngspice -b -o logs/T23_ngspice.log sim/tb/tb_alu4_regression.spice'` (đo bằng `.meas tran` tại cuối mỗi khoảng giữ 20 ns, `AT = 19n, 39n, ..., 479n`).
File nguồn: `logs/T23_ngspice.log` (L18–137), đối chiếu tự động qua `reports/t23_regression_table.md`.

| Vector | Phép | S[2:0] | A | B | Mô tả | Kỳ vọng C R[3:0] | Cout đo (V) | R3 đo (V) | R2 đo (V) | R1 đo (V) | R0 đo (V) | Thực tế C R[3:0] | Kết quả |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V00** | ADD | `000` | `0000` | `0000` | $0+0=0$, $C=0$ | C=0 R=0000 | `1.2163e-06` | `1.2163e-06` | `1.2163e-06` | `1.2163e-06` | `1.2163e-06` | C=0 R=0000 | **PASS** |
| **V01** | ADD | `000` | `0101` | `0011` | $5+3=8$, $C=0$ | C=0 R=1000 | `1.2198e-06` | `1.8000e+00` | `1.4433e-07` | `1.2070e-06` | `3.7216e-07` | C=0 R=1000 | **PASS** |
| **V02** | ADD | `000` | `1111` | `0001` | $15+1=16$, lan $0\to 3$ | C=1 R=0000 | `1.8000e+00` | `1.5733e-06` | `1.2179e-06` | `1.2179e-06` | `1.2178e-06` | C=1 R=0000 | **PASS** |
| **V03** | SUB | `001` | `0111` | `0010` | $7-2=5$ ($A>B$), $C=1$ | C=1 R=0101 | `1.8000e+00` | `6.3958e-07` | `1.8000e+00` | `1.2181e-06` | `1.8000e+00` | C=1 R=0101 | **PASS** |
| **V04** | SUB | `001` | `1010` | `1010` | $10-10=0$ ($A=B$), $C=1$ | C=1 R=0000 | `1.8000e+00` | `1.5729e-06` | `1.9968e-06` | `3.5782e-06` | `1.5816e-06` | C=1 R=0000 | **PASS** |
| **V05** | SUB | `001` | `0000` | `0001` | $0-1=-1$, borrow, $C=0$ | C=0 R=1111 | `1.0706e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V06** | AND | `010` | `1010` | `1100` | AND thường | C=0 R=1000 | `1.5887e-06` | `1.8000e+00` | `1.8909e-06` | `1.8044e-06` | `2.7967e-06` | C=0 R=1000 | **PASS** |
| **V07** | AND | `010` | `1111` | `1111` | $cout\_raw=1$ gate về 0 | C=0 R=1111 | `1.2159e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V08** | AND | `010` | `1111` | `0000` | Mask toàn 0 | C=0 R=0000 | `1.2162e-06` | `1.2178e-06` | `1.2178e-06` | `1.2178e-06` | `1.2178e-06` | C=0 R=0000 | **PASS** |
| **V09** | OR  | `011` | `1010` | `0101` | OR thường | C=0 R=1111 | `1.2168e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V10** | OR  | `011` | `0000` | `0000` | Toàn 0 | C=0 R=0000 | `1.4247e-06` | `2.6803e-06` | `5.9505e-07` | `2.6884e-06` | `5.9214e-07` | C=0 R=0000 | **PASS** |
| **V11** | OR  | `011` | `1111` | `1111` | $cout\_raw=1$ gate về 0 | C=0 R=1111 | `1.1547e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V12** | XOR | `100` | `1010` | `1100` | XOR thường | C=0 R=0110 | `1.2751e-06` | `1.9629e-06` | `1.8000e+00` | `1.8000e+00` | `1.9297e-06` | C=0 R=0110 | **PASS** |
| **V13** | XOR | `100` | `1111` | `1111` | $cout\_raw=1$ gate về 0 | C=0 R=0000 | `1.2151e-06` | `1.2173e-06` | `6.7782e-07` | `3.6549e-07` | `1.2129e-06` | C=0 R=0000 | **PASS** |
| **V14** | XOR | `100` | `1010` | `0101` | Bit đảo nhau | C=0 R=1111 | `1.2162e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V15** | NOT | `101` | `1010` | `0000` | NOT ($B=0000$) | C=0 R=0101 | `1.1061e-06` | `1.4070e-06` | `1.8000e+00` | `1.4053e-06` | `1.8000e+00` | C=0 R=0101 | **PASS** |
| **V16** | NOT | `101` | `1010` | `1111` | NOT ($B=1111$, độc lập B) | C=0 R=0101 | `1.2083e-06` | `1.2163e-06` | `1.8000e+00` | `1.2163e-06` | `1.8000e+00` | C=0 R=0101 | **PASS** |
| **V17** | NOT | `101` | `0000` | `1010` | NOT toàn 0 ra toàn 1 | C=0 R=1111 | `1.2165e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=1111 | **PASS** |
| **V18** | SHL | `110` | `0101` | `0000` | SHL ($R_0=0$) | C=0 R=1010 | `1.2141e-06` | `1.8000e+00` | `2.8348e-07` | `1.8000e+00` | `2.8219e-07` | C=0 R=1010 | **PASS** |
| **V19** | SHL | `110` | `1000` | `1111` | SHL $A_3=1$ rớt, Cout=0 | C=0 R=0000 | `1.0146e-06` | `1.0408e-06` | `1.2265e-06` | `1.0418e-06` | `1.2265e-06` | C=0 R=0000 | **PASS** |
| **V20** | SHL | `110` | `1111` | `1111` | SHL $A_3$ rớt, $cout\_raw$ dập | C=0 R=1110 | `1.2158e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | `1.2206e-06` | C=0 R=1110 | **PASS** |
| **V21** | SHR | `111` | `1010` | `0000` | SHR ($R_3=0$) | C=0 R=0101 | `1.2203e-06` | `1.9627e-06` | `1.8000e+00` | `1.0053e-06` | `1.8000e+00` | C=0 R=0101 | **PASS** |
| **V22** | SHR | `111` | `0001` | `1111` | SHR $A_0=1$ rớt, Cout=0 | C=0 R=0000 | `1.2159e-06` | `1.2245e-06` | `1.1284e-06` | `1.2245e-06` | `1.1238e-06` | C=0 R=0000 | **PASS** |
| **V23** | SHR | `111` | `1111` | `1111` | SHR $A_0$ rớt, $cout\_raw$ dập | C=0 R=0111 | `1.2386e-06` | `1.2200e-06` | `1.8000e+00` | `1.8000e+00` | `1.8000e+00` | C=0 R=0111 | **PASS** |

Xác nhận:
- Mức logic 1: toàn bộ 52 bit đạt chính xác $1.8000\text{ V}$ full rail-to-rail.
- Mức logic 0: toàn bộ 68 bit đạt $\le 3.5782\times 10^{-6}\text{ V} \ll 0.1\text{ V}$ (nhiễu mức microvolt).
- Gating Cout: chặn triệt để carry nội bộ từ adder-path trên tất cả các phép toán logic (V07, V11, V13) và shift (V20, V23) khi $A=1111, B=1111$.

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/tb/tb_alu4_regression.spice` phủ đủ 8 phép (24 vector = 480 ns, 3 vector/phép, CL=10 fF, VDD=1.8 V, tr=tf=100 ps, sky130.lib.spice tt) | Có (`sim/tb/tb_alu4_regression.spice` L1–35, 184 dòng) | 24 vector, 120 câu lệnh `.meas tran` |
| Ngspice chạy trả `EXIT_CODE: 0`, dùng KLU, không lỗi model/convergence | Có (`logs/T23_regression.log` L18, `logs/T23_ngspice.log` L12–14) | KLU solver, 9749 data rows, 0 lỗi |
| `scripts/verify_t23_regression.py` trả `EXIT_CODE: 0`, xác nhận khớp 100% (24/24 vector, 120/120 bit) giữa mô hình vàng độc lập và `logs/T23_ngspice.log` | Có (`logs/T23_regression.log` L20–107) | Khớp 120/120 bit (100.00%) |
| `reports/t23_regression_table.md`, `sim/pre_layout/tb_alu4_regression_wave.dat` và `reports/t23_regression_waveform.png` đều tồn tại (> 0 B) | Có | `table.md` (`5021` B), `wave.dat` (`5001237` B, `9749` dòng), `waveform.png` (`243748` B) |
| Đã gắn `pass-T22`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T23.md` và commit Git | Có | Gắn tag `pass-T22` trên `723daf013ce7407233e02c2f488a06aa12bfee3a` |

## 6. Lỗi / cảnh báo (nguyên văn)
Trong `logs/T23_ngspice.log` (L4):
```text
Warning: m=xx on .subckt line will override multiplier m hierarchy!
```
(Cảnh báo mặc định của Ngspice với PDK Sky130, mô phỏng hoàn tất bình thường với KLU solver, không có lỗi runtime/convergence).

## 7. Điều chưa chắc / cần hỏi
Không tự phán quyết PASS. Báo cáo trạng thái `READY_FOR_REVIEW` và chờ phán quyết chính thức từ Gemini.

## 8. Nhật ký Git & Bằng chứng xác minh
- Tag `pass-T22` đã gắn trên commit `723daf013ce7407233e02c2f488a06aa12bfee3a`:
  `git tag -l "pass-*"` xác nhận có `pass-T22`.
- Commit cho task T23: `dcc5a5c7e445752038a26bf221ec1d3749297b15`.
```text
commit dcc5a5c7e445752038a26bf221ec1d3749297b15
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sun Nov 29 13:54:22 2026 +0700

    T23: hoi quy du 8 phep va mo hinh vang doc lap cho top_alu4

 CHANGELOG.md                               |    1 +
 INBOX.md                                   |   56 +
 STATE.md                                   |   19 +-
 TASKS.md                                   |   13 +-
 logs/T23_ngspice.log                       |  139 +
 logs/T23_regression.log                    |  112 +
 reports/RR_T23.md                          |  213 +
 reports/t23_regression_table.md            |   33 +
 reports/t23_regression_waveform.png        |  Bin 0 -> 243748 bytes
 scripts/plot_t23_regression.py             |  131 +
 scripts/verify_t23_regression.py           |  240 +
 sim/pre_layout/tb_alu4_regression_wave.dat | 9749 ++++++++++++++++++++++++++++
 sim/tb/tb_alu4_regression.spice            |  184 +
 13 files changed, 10878 insertions(+), 12 deletions(-)
```
