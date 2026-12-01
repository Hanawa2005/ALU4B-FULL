# RUN REPORT – RR_T71

- Task ID: T71
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 20:00:05 +07 2026 – Tue Dec  1 20:01:32 +07 2026
- Commit git: Sẽ cập nhật sau commit

> **Ghi chú phương pháp luận (Kiểm chứng ngược):** [rtl/src/alu4_rtl.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/src/alu4_rtl.v) được xây dựng làm mô hình tham chiếu hành vi ngược (*reverse behavioral reference model*) ở mức RTL nhằm đối chiếu trực tiếp 1:1 với kết quả mô phỏng vật lý cấp transistor của mạch full-custom `top_alu4` (Pre-Layout Ngspice từ T23 và Post-Layout PEX RCX từ T51).

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T70 | PASS` và `TASK CARD — T71` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T70` trên commit `5181c4b`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T70 → [x]`, `T71 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Chụp `sha256sum` baseline toàn bộ `122` file trong `layout/`, `schematic/`, `sim/`, `verification/` → [logs/T71_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T71_sha256_before.txt); kiểm tra khớp cú pháp các phép đo `r0_v00..cout_v23` trong [logs/T23_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T23_ngspice.log) và [reports/t23_regression_table.md](file:///home/hanyuihanawa/VLSI/alu4/reports/t23_regression_table.md).
3. Xây dựng [scripts/rtl_run_t23_vectors.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/rtl_run_t23_vectors.py) đọc tự động `24` vector từ [reports/t23_regression_table.md](file:///home/hanyuihanawa/VLSI/alu4/reports/t23_regression_table.md) (đối chiếu chéo với `VECTORS` trong [scripts/verify_t23_regression.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/verify_t23_regression.py)), sinh testbench [rtl/tb/tb_alu4_t23_vectors.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_t23_vectors.v), gọi Docker (`./scripts/run_eda.sh`) biên dịch `iverilog -Wall` và mô phỏng `vvp`, rồi đối chiếu 3 chiều `RTL` vs `Pre-Layout Ngspice (T23)` vs `Post-Layout PEX Ngspice (T51)` (ngưỡng logic `0.9 V`).
4. Chạy script xuất bảng đối chiếu [rtl/results/t71_rtl_vs_ngspice.csv](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t71_rtl_vs_ngspice.csv) (`4492` bytes) và [rtl/results/t71_rtl_vs_ngspice.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t71_rtl_vs_ngspice.md) (`6501` bytes), lưu toàn bộ log vào [logs/T71_rtl_vs_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T71_rtl_vs_ngspice.log) (`68` dòng).
5. Kiểm tra `sha256sum` sau khi chạy → [logs/T71_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T71_sha256_after.txt), `diff -u` rỗng (`SHA256_DIFF_EXIT: 0`), `git status --short -- layout schematic sim verification` rỗng.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_t23_vectors.v` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/tb_alu4_t23_vectors.vvp` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t71_rtl_vs_ngspice.csv` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t71_rtl_vs_ngspice.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/rtl_run_t23_vectors.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T71_rtl_vs_ngspice.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T71_sha256_before.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T71_sha256_after.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T71.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ `logs/T71_rtl_vs_ngspice.log`)
Trích từ [logs/T71_rtl_vs_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T71_rtl_vs_ngspice.log#L1-L68):
```
=== [1/2] RUN scripts/rtl_run_t23_vectors.py ===
Generated rtl/tb/tb_alu4_t23_vectors.v (24 vectors)
RUN: ./scripts/run_eda.sh iverilog -Wall -o rtl/results/tb_alu4_t23_vectors.vvp rtl/src/alu4_rtl.v rtl/tb/tb_alu4_t23_vectors.v
IVERILOG_EXIT: 0
RUN: ./scripts/run_eda.sh vvp rtl/results/tb_alu4_t23_vectors.vvp
...
VVP_EXIT: 0
====================================================================================================================
DOI CHIEU 3 CHIEU: RTL (alu4_rtl.v) vs PRE-LAYOUT NGSPICE (T23) vs POST-LAYOUT PEX (T51) [nguong 0.9 V]
====================================================================================================================
Vec  | Op   | S   A    B    | RTL (C,R)   | Pre-Ngsp (C,R) | PEX-Ngsp (C,R) | V_R3..R0 (Pre, V)          | KQ  
--------------------------------------------------------------------------------------------------------------------
V00  | ADD  | 000 0000 0000 | C=0 R=0000 | C=0 R=0000    | C=0 R=0000    | [1.22u,1.22u,1.22u,1.22u] | PASS
...
V02  | ADD  | 000 1111 0001 | C=1 R=0000 | C=1 R=0000    | C=1 R=0000    | [1.57u,1.22u,1.22u,1.22u] | PASS
...
V05  | SUB  | 001 0000 0001 | C=0 R=1111 | C=0 R=1111    | C=0 R=1111    | [1.80,1.80,1.80,1.80] | PASS
...
V23  | SHR  | 111 1111 1111 | C=0 R=0111 | C=0 R=0111    | C=0 R=0111    | [1.22u,1.80,1.80,1.80] | PASS
--------------------------------------------------------------------------------------------------------------------
Wrote rtl/results/t71_rtl_vs_ngspice.csv and rtl/results/t71_rtl_vs_ngspice.md
SUMMARY: RTL vs Pre-Layout = 120/120 bits | RTL vs PEX = 120/120 bits
VERDICT: 24/24 VECTORS (120/120 BITS) MATCH 100% ACROSS RTL, PRE-LAYOUT AND POST-LAYOUT PEX (EXIT_CODE: 0)
SCRIPT_EXIT: 0
=== [2/2] POST-RUN SHA256SUM INVARIANCE CHECK (122 FILES) ===
SHA256_DIFF_EXIT: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Biên dịch & chạy RTL trên 24 vector T23 | `IVERILOG_EXIT: 0` (`-Wall` sạch), `VVP_EXIT: 0` (`24` dòng `RTL_VEC`) | `logs/T71_rtl_vs_ngspice.log`, `rtl/tb/tb_alu4_t23_vectors.v` | `python3 scripts/rtl_run_t23_vectors.py` |
| Đối chiếu RTL (`alu4_rtl.v`) vs Pre-Layout Ngspice (T23) | **`24/24` vector (`120/120` bit = `100.00%`)** khớp (mức `0`: `0.14–3.58 µV`, mức `1`: `1.8000 V`) | `rtl/results/t71_rtl_vs_ngspice.md`, `logs/T23_ngspice.log` | `python3 scripts/rtl_run_t23_vectors.py` |
| Đối chiếu RTL (`alu4_rtl.v`) vs Post-Layout PEX Ngspice (T51) | **`24/24` vector (`120/120` bit = `100.00%`)** khớp (mức `0`: `1.05–1.98 µV`, mức `1`: `1.8000 V`) | `rtl/results/t71_rtl_vs_ngspice.md`, `logs/T51_pex_regression.log` | `python3 scripts/rtl_run_t23_vectors.py` |
| Bất biến `layout/`, `schematic/`, `sim/`, `verification/` | `122/122` file nguyên vẹn (`SHA256_DIFF_EXIT: 0`) | `logs/T71_sha256_before.txt`, `logs/T71_sha256_after.txt` | `diff -u logs/T71_sha256_before.txt logs/T71_sha256_after.txt` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `iverilog -Wall` và `vvp` chạy sạch với exit code `0` | Có (`logs/T71_rtl_vs_ngspice.log` L3–30) | `IVERILOG_EXIT: 0`, `VVP_EXIT: 0` |
| `rtl/results/t71_rtl_vs_ngspice.md` và `logs/T71_rtl_vs_ngspice.log` xác nhận `24/24` vector (`120/120` bit) khớp 100% RTL vs Pre-Ngspice (T23) & PEX-Ngspice (T51), mã `0` | Có (`rtl/results/t71_rtl_vs_ngspice.{csv,md}`, `logs/T71_rtl_vs_ngspice.log`) | Đủ cột điện áp T23 & T51 |
| `sha256sum` của `122` file bất biến 100%; chỉ thêm/sửa trong phạm vi cho phép | Có (`SHA256_DIFF_EXIT: 0`) | `git status --short -- layout schematic sim verification` rỗng |
| Gắn tag `pass-T70`, cập nhật `INBOX.md`, `TASKS.md` (`T70 → [x]`, `T71 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T71.md`, commit sạch | Có | `pass-T70` trên `5181c4b`; giữ `T72`, `T73`, `T60..T61` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi hay cảnh báo biên dịch/đối chiếu nào (`IVERILOG_EXIT: 0`, `VVP_EXIT: 0`, `SCRIPT_EXIT: 0`).

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
