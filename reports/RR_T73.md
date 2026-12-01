# RUN REPORT – RR_T73

- Task ID: T73
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 20:17:25 +07 2026 – Tue Dec  1 20:19:12 +07 2026
- Commit git: Sẽ cập nhật sau commit

> **Ghi chú phương pháp luận:** T73 đóng gói toàn bộ dữ liệu định lượng đã kiểm chứng ở T70–T72 thành phần dữ liệu chuẩn hóa [rtl/results/t73_rtl_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md) sẵn sàng để T60 nhúng nguyên vẹn vào gói dữ liệu báo cáo P6, đồng thời giữ bất biến 100% toàn bộ file thiết kế và báo cáo cũ.

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T72 | PASS` và `TASK CARD — T73` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T72` trên commit `22f46e1`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T72 → [x]`, `T73 → [~]`, và cập nhật mô tả T60 nhúng `rtl/results/t73_rtl_report_data.md`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Chụp `sha256sum` baseline toàn bộ `162` file (`122` file thiết kế trong `layout/`, `schematic/`, `sim/`, `verification/` + `40` file báo cáo cũ `reports/RR_*.md`, `reports/t53_*`) → [logs/T73_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_before.txt).
3. Xây dựng script [scripts/rtl_build_report_section.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/rtl_build_report_section.py) đọc động 100% số liệu & bảng biểu từ [t70_summary.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t70_summary.md), [t71_rtl_vs_ngspice.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t71_rtl_vs_ngspice.md), [t72_synth_vs_custom.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_synth_vs_custom.md) và các log gốc `logs/T70..T72*.log` (không hardcode số đo) → xuất [rtl/results/t73_rtl_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md) (`17198` bytes, `104` dòng) và [logs/T73_rtl_package.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_rtl_package.log) (`EXIT_CODE: 0`, `BUILD_EXIT: 0`).
4. Kiểm tra `sha256sum` sau khi chạy → [logs/T73_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_after.txt), `diff -u` rỗng (`SHA256_DIFF_EXIT: 0` trên đủ `162/162` file), `git status --short -- layout schematic sim verification reports/RR_*.md reports/t53_*` rỗng.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/rtl_build_report_section.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T73_rtl_package.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_before.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_after.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T73.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ `logs/T73_rtl_package.log`)
Trích từ [logs/T73_rtl_package.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_rtl_package.log#L1-L10):
```
=== [T73] BUILD RTL REPORT SECTION ===
Tue Dec  1 20:19:12 +07 2026
==============================================================================
T73 RTL REPORT DATA PACKAGING HOAN TAT
Tool versions : Icarus Verilog version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty) | Verilator 5.046 2026-02-28 rev v5.046 | Yosys 0.64 (git sha1 6d2c445ae, g++ 13.3.0-6ubuntu2~24.04.1 -fPIC -O3)
T70 exhaustive: 2048/2048 (13 boundary PASS)
T71 3-way     : Pre=**120 / 120 bit (`24 / 24` vector = 100.00%)** | PEX=**120 / 120 bit (`24 / 24` vector = 100.00%)**
T72 Yosys+GLS : 66 cells (26 types), 401.635200 um^2 pre-P&R, 460 MOSFET (229N+231P) vs Custom 488 MOSFET
Output written: rtl/results/t73_rtl_report_data.md (17198 bytes)
EXIT_CODE: 0
BUILD_EXIT: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Gói dữ liệu RTL T70–T72 | `17198` bytes (`104` dòng), kiểm tra `10/10` exit code của T70–T72 = `0` | [rtl/results/t73_rtl_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md), [logs/T73_rtl_package.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_rtl_package.log) | `python3 scripts/rtl_build_report_section.py` |
| Tóm tắt chỉ số trích xuất | T70: `2048/2048` (`13/13` biên); T71: `24/24` (`120/120` bit) 3 chiều; T72: `66` cells / `460` MOSFET / `401.635200` µm² pre-P&R vs Custom `488` MOSFET / `5350.350` µm² | [rtl/results/t73_rtl_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md) | `python3 scripts/rtl_build_report_section.py` |
| Bất biến file thiết kế & báo cáo cũ | **`162/162` file** (`122` thiết kế + `40` báo cáo cũ) nguyên vẹn (`SHA256_DIFF_EXIT: 0`) | [logs/T73_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_before.txt), [logs/T73_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T73_sha256_after.txt) | `diff -u logs/T73_sha256_before.txt logs/T73_sha256_after.txt` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `scripts/rtl_build_report_section.py` thoát mã 0, đọc tự động T70–T72 thật và xuất `rtl/results/t73_rtl_report_data.md` đầy đủ, nhất quán 100% log gốc | Có (`logs/T73_rtl_package.log`, `rtl/results/t73_rtl_report_data.md`) | `BUILD_EXIT: 0`, không hardcode số đo |
| `t73_rtl_report_data.md` ghi rõ bản chất kiểm chứng ngược của RTL & tính chất so sánh tham khảo của Yosys T72 | Có (`rtl/results/t73_rtl_report_data.md` §1, §5, §6) | Đủ 6 mục chuẩn hóa sẵn cho T60 |
| `sha256sum` của `122` file thiết kế và các báo cáo cũ (`RR_T00..RR_T72`, `RR_T903`, `t53_*`) bất biến 100% | Có (`SHA256_DIFF_EXIT: 0` trên `162/162` file) | `logs/T73_sha256_{before,after}.txt` khớp tuyệt đối |
| Gắn tag `pass-T72`, cập nhật `INBOX.md`, `TASKS.md` (`T72 → [x]`, `T73 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T73.md`, commit sạch | Có | Tag `pass-T72` trên `22f46e1`; giữ `T60..T61` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi hay cảnh báo nào (`EXIT_CODE: 0`, `BUILD_EXIT: 0`, `SHA256_DIFF_EXIT: 0`).

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
