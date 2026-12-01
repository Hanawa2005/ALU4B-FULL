# RUN REPORT – RR_T70

- Task ID: T70
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 19:53:06 +07 2026 – Tue Dec  1 19:55:10 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T53 | PASS`, thông báo bổ sung giai đoạn RTL (`T70..T73` sau `T53`, trước `T60`) và `TASK CARD — T70` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md); gắn tag Git `pass-T53` lên commit `a4c57a8`; cập nhật [AGENTS.md](file:///home/hanyuihanawa/VLSI/alu4/AGENTS.md) §6 bổ sung thư mục `rtl/`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T53 → [x]`, `T70 → [~]`, `T71..T73` `[ ]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Tạo cấu trúc thư mục `rtl/src`, `rtl/tb`, `rtl/results`, `rtl/synth`.
3. Chụp danh sách `sha256sum` trước khi chạy của toàn bộ `122` file trong `layout/`, `schematic/`, `sim/`, `verification/` → [logs/T70_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T70_sha256_before.txt).
4. Kiểm tra phiên bản thật của `iverilog`, `vvp`, `verilator`, `yosys` trong container `./scripts/run_eda.sh` và ghi vào [logs/T70_rtl_exhaustive.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T70_rtl_exhaustive.log).
5. Đọc header `.subckt top_alu4` từ [verification/lvs/top_alu4_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_sch.spice#L2-L3) và [sim/pre_layout/top_alu4.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/pre_layout/top_alu4.spice#L2-L3) (`A0..A3`, `B0..B3`, `S0..S2`, `Result0..Result3`, `Cout`, bỏ qua `VDD`/`GND`), xây dựng mô hình tham chiếu hành vi ngược [rtl/src/alu4_rtl.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/src/alu4_rtl.v) theo đúng đặc tả [DECISIONS.md](file:///home/hanyuihanawa/VLSI/alu4/DECISIONS.md) (5-bit unsigned expansion cho `ADD`/`SUB` và gate `Cout = 0` cho 6 phép còn lại).
6. Viết testbench quét vét cạn `2048` tổ hợp (`8 × 16 × 16`) [rtl/tb/tb_alu4_exhaustive.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_exhaustive.v), biên dịch `iverilog -Wall` và chạy `vvp` trong Docker (`IVERILOG_EXIT: 0`, `VVP_EXIT: 0`) xuất [rtl/results/t70_rtl_exhaustive.csv](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t70_rtl_exhaustive.csv) (`2049` dòng, `30661` bytes) cùng kết quả in riêng `13` trường hợp biên.
7. Viết [scripts/rtl_verify_exhaustive.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/rtl_verify_exhaustive.py) nhập trực tiếp `golden_model_alu4` từ [scripts/verify_t23_regression.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/verify_t23_regression.py), đối chiếu `2048/2048` tổ hợp (`10240/10240` bit = `100.00%`, `VERIFY_PY_EXIT: 0`) và xuất [rtl/results/t70_summary.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t70_summary.md).
8. Chụp lại `sha256sum` 4 thư mục thiết kế → [logs/T70_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T70_sha256_after.txt) và đối chiếu `diff -u` cho kết quả rỗng (`SHA256_DIFF_EXIT: 0`).

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/src/alu4_rtl.v` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_exhaustive.v` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/tb_alu4_exhaustive.vvp` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t70_rtl_exhaustive.csv` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t70_summary.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/rtl_verify_exhaustive.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T70_rtl_exhaustive.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T70_sha256_before.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T70_sha256_after.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T70.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/AGENTS.md` (§6 bổ sung `rtl/`) |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ `logs/T70_rtl_exhaustive.log`)
Trích từ [logs/T70_rtl_exhaustive.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T70_rtl_exhaustive.log#L1-L90):
```
=== [1/4] BASELINE SHA256SUM (layout/, schematic/, sim/, verification/) ===
TOTAL_PROTECTED_FILES: 122
=== [2/4] RTL EDA TOOL VERSIONS IN CONTAINER ===
--- iverilog -V ---
Icarus Verilog version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)
...
--- vvp -V ---
Icarus Verilog runtime version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)
...
--- verilator --version ---
Verilator 5.046 2026-02-28 rev v5.046
--- yosys -V ---
Yosys 0.64 (git sha1 6d2c445ae, g++ 13.3.0-6ubuntu2~24.04.1 -fPIC -O3)
=== [3/4] COMPILE & RUN ICARUS VERILOG ===
IVERILOG_EXIT: 0
=== EXHAUSTIVE SWEEP HOAN TAT: 2048 vectors ghi ra rtl/results/t70_rtl_exhaustive.csv ===
=== KIEM TRA RIENG CAC TRUONG HOP BIEN ===
CORNER | ADD 0+0            | S=000 A=0000( 0) B=0000( 0) -> Cout=0 Result=0000( 0)
CORNER | ADD 15+1           | S=000 A=1111(15) B=0001( 1) -> Cout=1 Result=0000( 0)
CORNER | ADD 15+15          | S=000 A=1111(15) B=1111(15) -> Cout=1 Result=1110(14)
CORNER | SUB 0-0            | S=001 A=0000( 0) B=0000( 0) -> Cout=1 Result=0000( 0)
CORNER | SUB 0-1            | S=001 A=0000( 0) B=0001( 1) -> Cout=0 Result=1111(15)
CORNER | SUB 5-5            | S=001 A=0101( 5) B=0101( 5) -> Cout=1 Result=0000( 0)
CORNER | SUB 15-0           | S=001 A=1111(15) B=0000( 0) -> Cout=1 Result=1111(15)
CORNER | NOT 10 (B=0)       | S=101 A=1010(10) B=0000( 0) -> Cout=0 Result=0101( 5)
CORNER | NOT 10 (B=15)      | S=101 A=1010(10) B=1111(15) -> Cout=0 Result=0101( 5)
CORNER | SHL 8              | S=110 A=1000( 8) B=1111(15) -> Cout=0 Result=0000( 0)
CORNER | SHL 15             | S=110 A=1111(15) B=1111(15) -> Cout=0 Result=1110(14)
CORNER | SHR 1              | S=111 A=0001( 1) B=1111(15) -> Cout=0 Result=0000( 0)
CORNER | SHR 15             | S=111 A=1111(15) B=1111(15) -> Cout=0 Result=0111( 7)
rtl/tb/tb_alu4_exhaustive.v:110: $finish called at 2061000 (1ps)
VVP_EXIT: 0
=== [4/4] PYTHON EXHAUSTIVE GOLDEN VERIFICATION ===
...
VERDICT: 2048/2048 VECTORS (10240/10240 BITS) MATCH 100% (EXIT_CODE: 0)
VERIFY_PY_EXIT: 0
=== POST-RUN SHA256SUM INVARIANCE CHECK ===
SHA256_DIFF_EXIT: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Phiên bản `iverilog` / `vvp` trong container | `Icarus Verilog 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)` | `logs/T70_rtl_exhaustive.log` | `./scripts/run_eda.sh bash -c 'iverilog -V; vvp -V'` |
| Phiên bản `verilator` / `yosys` | `Verilator 5.046` / `Yosys 0.64 (git sha1 6d2c445ae)` | `logs/T70_rtl_exhaustive.log` | `./scripts/run_eda.sh bash -c 'verilator --version; yosys -V'` |
| Biên dịch & chạy mô phỏng RTL | `IVERILOG_EXIT: 0` (`-Wall` không cảnh báo/lỗi), `VVP_EXIT: 0` | `logs/T70_rtl_exhaustive.log`, `rtl/results/t70_rtl_exhaustive.csv` | `iverilog -Wall ... && vvp ...` |
| Kiểm chứng vét cạn đối chiếu Python | **`2048/2048` tổ hợp (`10240/10240` bit = `100.00%`)**, `ADD` (`120` `Cout=1`), `SUB` (`136` `Cout=1`), `6` phép khác (`0` `Cout=1`), `13/13` biên PASS | `rtl/results/t70_summary.md`, `logs/T70_rtl_exhaustive.log` | `python3 scripts/rtl_verify_exhaustive.py` |
| Bất biến `layout/`, `schematic/`, `sim/`, `verification/` | `122` file bất biến 100%, `diff -u` rỗng (`SHA256_DIFF_EXIT: 0`) | `logs/T70_sha256_before.txt`, `logs/T70_sha256_after.txt` | `diff -u logs/T70_sha256_before.txt logs/T70_sha256_after.txt` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `logs/T70_rtl_exhaustive.log` ghi rõ phiên bản `iverilog`/`vvp`/`verilator`/`yosys`; `iverilog -Wall` không lỗi, mã `0` | Có (`logs/T70_rtl_exhaustive.log` L3–37) | `IVERILOG_EXIT: 0`, `VVP_EXIT: 0` |
| `scripts/rtl_verify_exhaustive.py` xác nhận `2048/2048` vector khớp 100% mô hình vàng `verify_t23_regression.py` (`exit 0`) + bảng trường hợp biên | Có (`rtl/results/t70_summary.md`, `logs/T70_rtl_exhaustive.log` L56–87) | `VERIFY_PY_EXIT: 0`, đủ 13 trường hợp biên |
| `sha256sum` toàn bộ `layout/`, `schematic/`, `sim/`, `verification/` bất biến 100%; file mới chỉ ở `rtl/`, `scripts/rtl_*`, `logs/`, `reports/` | Có (`SHA256_DIFF_EXIT: 0`, `122/122` file nguyên vẹn) | `git status --short -- layout schematic sim verification` rỗng |
| Gắn tag `pass-T53`, cập nhật `AGENTS.md §6`, `INBOX.md`, `TASKS.md` (`T53 → [x]`, `T70 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T70.md`, commit sạch | Có | `pass-T53` trên `a4c57a8`; giữ `T71..T73`, `T60..T61` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi hay cảnh báo biên dịch/mô phỏng nào (`iverilog -Wall` hoàn toàn sạch; dòng `Unable to get version from ...` là xuất mặc định bình thường của `iverilog -V` khi không có cờ nội bộ phụ).

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
