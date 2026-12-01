# RUN REPORT – RR_T60

- Task ID: T60
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 20:22:12 +07 2026 – Tue Dec  1 20:26:09 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T73 | PASS` và `TASK CARD — T60` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T73` trên commit `2a790ad`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T73 → [x]`, `T60 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Chụp `sha256sum` baseline toàn bộ `163` file (`122` file thiết kế trong `layout/`, `schematic/`, `sim/`, `verification/` + `41` file báo cáo cũ `reports/RR_*.md`, `reports/t53_*`) → [logs/T60_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T60_sha256_before.txt).
3. Xây dựng [scripts/build_t60_data_package.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/build_t60_data_package.py) tái sử dụng `scripts/plot_common.py` và `scripts/verify_t23_regression.py` để:
   - Kiểm tra tồn tại, dung lượng `> 0 B`, header PNG `IHDR` hợp lệ và độ phân giải pixel thực tế của đủ `13/13` ảnh báo cáo (`7` ảnh [t903](file:///home/hanyuihanawa/VLSI/alu4/reports/t903), [t38_top_alu4_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t38_top_alu4_layout.png), [t24_critical_path_waveform.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t24_critical_path_waveform.png), [t25_power_waveform.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t25_power_waveform.png), [t51_pex_critical_path_waveform.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t51_pex_critical_path_waveform.png), [t53_delay_pdp_corners.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_delay_pdp_corners.png), [t53_carry_stage_breakdown.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_carry_stage_breakdown.png)).
   - Trích xuất tự động & kiểm tra khớp chéo cả `7` nhóm dữ liệu từ nguồn gốc: Môi trường/Công cụ (`STATE.md`, `T00`, `T70`), Đặc tả (`DECISIONS.md`), 8 khối thiết kế & GDSII (`plot_common` + `.mag`/`_lay.spice`/`_drc.rpt`/`_lvs.rpt` + `top_alu4.gds`), Hồi quy Pre/Post (`T23`, `T51`), Công suất Pre-Layout (`T25`), PEX RCX & Ma trận 6 góc + phân rã carry (`T50`, `t53_comparison_metrics.csv`), và Phần RTL kiểm chứng ngược + Yosys tham khảo từ [t73_rtl_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t73_rtl_report_data.md) (đã chuẩn hóa URL `IIC-OSIC-TOOLS` thành `https://github.com/iic-jku/iic-osic-tools`).
4. Chạy `./scripts/run_eda.sh python3 scripts/build_t60_data_package.py` xuất [reports/t60_report_data.md](file:///home/hanyuihanawa/VLSI/alu4/reports/t60_report_data.md) (`31422` bytes, `239` dòng) và lưu toàn bộ log kiểm định tại [logs/T60_package_check.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T60_package_check.log) (`EXIT_CODE: 0`, `BUILD_T60_EXIT: 0`).
5. Kiểm tra `sha256sum` sau khi chạy → [logs/T60_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T60_sha256_after.txt), `diff -u` rỗng (`SHA256_DIFF_EXIT: 0` trên đủ `163/163` file), `git status --short -- layout schematic sim verification reports/RR_*.md reports/t53_*` rỗng.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/build_t60_data_package.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t60_report_data.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T60_package_check.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T60_sha256_before.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T60_sha256_after.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T60.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ `logs/T60_package_check.log`)
Trích từ [logs/T60_package_check.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T60_package_check.log#L1-L22):
```
=== [T60] BUILD REPORT DATA PACKAGE ===
Tue Dec  1 20:25:30 +07 2026
IMAGE_OK | reports/t903/cell_inv_layout.png               |   314850 B | 2158x1781 px
IMAGE_OK | reports/t903/cell_nand2_layout.png             |   386970 B | 2792x1781 px
IMAGE_OK | reports/t903/cell_nor2_layout.png              |   384044 B | 2792x1781 px
IMAGE_OK | reports/t903/cell_xor2_layout.png              |   442898 B | 3504x1762 px
IMAGE_OK | reports/t903/cell_mux2_layout.png              |   469998 B | 3187x1869 px
IMAGE_OK | reports/t903/cell_fa_layout.png                |   514410 B | 5180x1440 px
IMAGE_OK | reports/t903/slice_alu1b_layout.png            |   698906 B | 4027x2023 px
IMAGE_OK | reports/t38_top_alu4_layout.png                |  1476815 B | 2810x4146 px
IMAGE_OK | reports/t24_critical_path_waveform.png         |   511816 B | 2800x2200 px
IMAGE_OK | reports/t25_power_waveform.png                 |   428384 B | 3000x2000 px
IMAGE_OK | reports/t51_pex_critical_path_waveform.png     |   447263 B | 2787x1870 px
IMAGE_OK | reports/t53_delay_pdp_corners.png              |   334743 B | 2952x1994 px
IMAGE_OK | reports/t53_carry_stage_breakdown.png          |   322401 B | 3042x1356 px
CUSTOM_TOP_OK | 53.000x100.950=5350.350 um^2 (core 49.000x95.600=4684.400 um^2) | 488T (244P+244N) | GDS=82166 B
REGRESSION_OK | Pre=24/24 (120/120 bits) | PEX=24/24 (120/120 bits)
POWER_T25_OK | p_avg_crit=19.3451 uW | p_avg_reg=26.1112 uW | e_total_reg=12.5208 pJ
PEX_T50_T53_OK | C=1174 (879.633 fF), R=2594 (avg 532.06 ohm) | 6 cases loaded
==============================================================================
T60_PACKAGE_COMPLETE: reports/t60_report_data.md (31422 bytes)
EXIT_CODE: 0
BUILD_T60_EXIT: 0
```

## 4. Số liệu kiểm định tổng hợp (mỗi dòng có file nguồn + lệnh sinh ra)
| Hạng mục | Kết quả kiểm định | File nguồn | Lệnh |
|---|---|---|---|
| Kiểm tra `13/13` ảnh báo cáo | `13/13` tồn tại, `> 0 B` (`314850`–`1476815` B), PNG IHDR hợp lệ (`2158×1781` đến `5180×1440`) | `logs/T60_package_check.log`, `reports/t60_report_data.md` §8 | `./scripts/run_eda.sh python3 scripts/build_t60_data_package.py` |
| Tổng hợp `7` nhóm dữ liệu + Tài liệu tham chiếu | `reports/t60_report_data.md` (`31422` B, `239` dòng), khớp 100% nguồn `T00..T53` + `T70..T73` (đã sửa URL `iic-jku/iic-osic-tools`) | `reports/t60_report_data.md`, `logs/T60_package_check.log` | `./scripts/run_eda.sh python3 scripts/build_t60_data_package.py` |
| Bất biến file thiết kế & báo cáo cũ | **`163/163` file** (`122` thiết kế + `41` báo cáo cũ) bất biến 100% (`SHA256_DIFF_EXIT: 0`) | `logs/T60_sha256_before.txt`, `logs/T60_sha256_after.txt` | `diff -u logs/T60_sha256_before.txt logs/T60_sha256_after.txt` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `scripts/build_t60_data_package.py` thoát mã 0, xác minh `13/13` ảnh báo cáo (`> 0 B`, kèm pixel) & khớp 100% nguồn gốc | Có (`logs/T60_package_check.log`, `BUILD_T60_EXIT: 0`) | Zero hardcode số đo |
| `reports/t60_report_data.md` đủ cả `7` nhóm dữ liệu (gồm RTL kiểm chứng ngược & Yosys tham khảo) + danh mục `13` ảnh + tài liệu tham chiếu URL chuẩn | Có (`reports/t60_report_data.md` §1–§9) | URL `https://github.com/iic-jku/iic-osic-tools` đã chuẩn hóa |
| `sha256sum` của `122` file thiết kế bất biến 100%; không sửa báo cáo cũ | Có (`SHA256_DIFF_EXIT: 0` trên `163/163` file) | Bao gồm đủ `RR_T00..RR_T73`, `RR_T903`, `t53_*` |
| Gắn tag `pass-T73`, cập nhật `INBOX.md`, `TASKS.md` (`T73 → [x]`, `T60 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T60.md`, commit sạch | Có | Tag `pass-T73` trên `2a790ad`; giữ `T61` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi hay cảnh báo nào trong lần chạy cuối (`EXIT_CODE: 0`, `BUILD_T60_EXIT: 0`, `SHA256_DIFF_EXIT: 0`).

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
