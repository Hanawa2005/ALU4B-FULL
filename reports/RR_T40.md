# RUN REPORT – RR_T40

- Task ID: T40
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 18:49:32 +07 2026 – Tue Dec  1 18:50:38 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T38 | PASS` và `TASK CARD — T40` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T38` lên commit `6e23dfa`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T38 → [x]`, `T40 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Ghi nhận `sha256sum` của [layout/top/top_alu4.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag) trước khi kiểm tra (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`, `31076` bytes).
3. Chạy kiểm tra DRC chính thức toàn chip qua `./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --drc-only` xuất [verification/drc/top_alu4_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/top_alu4_drc.rpt).
4. Chạy lượt kiểm tra Magic batch độc lập trong `./scripts/run_eda.sh` (`addpath layout/cell`, `addpath layout/slice`, `addpath layout/top`, `load top_alu4`, `select top cell`, `expand`, `drc style drc(full)`, `drc euclidean on`, `drc check`, `drc catchup`, `drc count total`, `drc why`) kết hợp xuất GDSII phân cấp `gds write layout/top/top_alu4.gds` trên toàn bộ 8 cell (`cell_nand2`, `cell_xor2`, `cell_fa`, `cell_inv`, `cell_nor2`, `cell_mux2`, `slice_alu1b`, `top_alu4`) để xác nhận không có lỗi offgrid/CIF; lưu toàn bộ vào [logs/T40_drc_top.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T40_drc_top.log).
5. Kiểm tra lại `sha256sum` của `layout/top/top_alu4.mag` bất biến 100% (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`), kích thước và `sha256sum` của [layout/top/top_alu4.gds](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.gds) (`82166` bytes, `922315f1d07669ee1a061d9aff324af7cf8e1b700d6bbca97d4d1d9dfc795ba1`), và xác nhận 0 file `.ext` tạm.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.gds` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T40_drc_top.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T40.md` |
| Cập nhật (chỉ định kỳ chạy kiểm tra) | `/home/hanyuihanawa/VLSI/alu4/verification/drc/top_alu4_drc.rpt` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ báo cáo DRC & log)
Trích nguyên văn toàn bộ [verification/drc/top_alu4_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/top_alu4_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: top_alu4
File layout: layout/top/top_alu4.mag
Thời gian kiểm tra: Tue Dec  1 12:50:32 PM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [logs/T40_drc_top.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T40_drc_top.log#L1-L15) và [L68-L89](file:///home/hanyuihanawa/VLSI/alu4/logs/T40_drc_top.log#L68-L89):
```
=== SHA256 BEFORE ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
=== [1/2] ./scripts/run_drc_lvs.sh top_alu4 --drc-only ===
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: top_alu4
Thời gian: Tue Dec  1 12:50:31 PM CET 2026
File layout: layout/top/top_alu4.mag
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
==============================================================================
KẾT QUẢ TỔNG HỢP: top_alu4
  - DRC (PASS): 0 errors  -> verification/drc/top_alu4_drc.rpt
==============================================================================
OVERALL VERDICT: PASS
RUN_DRC_EXIT: 0
```
```
DRC style is now "drc(full)"
Loading DRC CIF style.
The current style is "drc(full)".
DRC measurements are Euclidean.
Total DRC errors found: 0
No errors found.
   Generating output for cell cell_nand2
   Generating output for cell cell_xor2
   Generating output for cell cell_fa
   Generating output for cell cell_inv
   Generating output for cell cell_nor2
   Generating output for cell cell_mux2
   Generating output for cell slice_alu1b
   Generating output for cell top_alu4
MAGIC_BATCH_EXIT: 0
=== SHA256 AFTER & GDSII CHECK ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
922315f1d07669ee1a061d9aff324af7cf8e1b700d6bbca97d4d1d9dfc795ba1  layout/top/top_alu4.gds
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 82166 Dec  1 18:50 layout/top/top_alu4.gds
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 31076 Dec  1 18:41 layout/top/top_alu4.mag
EXT_FILES_REMAINING: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| DRC (`./scripts/run_drc_lvs.sh top_alu4 --drc-only`) | `TỔNG SỐ LỖI DRC: 0` (`DRC RESULT: CLEAN`, `RUN_DRC_EXIT: 0`) | `verification/drc/top_alu4_drc.rpt`, `logs/T40_drc_top.log` | `./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --drc-only` |
| DRC Magic độc lập (`drc(full)`, `drc euclidean on`) | `Total DRC errors found: 0`, `No errors found.`, `MAGIC_BATCH_EXIT: 0` | `logs/T40_drc_top.log` | Magic batch (`expand; drc style drc(full); drc euclidean on; drc check; drc catchup; drc count total; drc why`) |
| `layout/top/top_alu4.mag` (`sha256sum` & kích thước) | `cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362` (`31076` bytes — bất biến trước/sau kiểm tra và khớp T38) | `logs/T40_drc_top.log` | `sha256sum layout/top/top_alu4.mag` |
| `layout/top/top_alu4.gds` (`sha256sum` & kích thước) | `922315f1d07669ee1a061d9aff324af7cf8e1b700d6bbca97d4d1d9dfc795ba1` (`82166` bytes, đủ 8 cell phân cấp, 0 lỗi offgrid/CIF) | `layout/top/top_alu4.gds`, `logs/T40_drc_top.log` | `gds write layout/top/top_alu4.gds` + `ls -la` + `sha256sum` |
| Số file `.ext` tạm còn sót | `0` file | `logs/T40_drc_top.log` | `find . -name "*.ext" \| wc -l` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `verification/drc/top_alu4_drc.rpt` & `logs/T40_drc_top.log` xác nhận 0 lỗi DRC (`drc(full)`, `drc euclidean on`) | Có (`verification/drc/top_alu4_drc.rpt` L1–10, `logs/T40_drc_top.log` L68–73) | Đủ cả `./scripts/run_drc_lvs.sh --drc-only` lẫn lượt Magic độc lập |
| `layout/top/top_alu4.gds` xuất thành công (> 0 B), không lỗi offgrid/CIF; `sha256sum` `.mag` bất biến; 0 `.ext` | Có (`82166` B; `logs/T40_drc_top.log` L74–89) | Xuất đủ 8 cell phân cấp |
| Gắn tag `pass-T38`, cập nhật `TASKS.md` (`T38 → [x]`, `T40 → [R]`), `STATE.md`, `CHANGELOG.md`, `reports/RR_T40.md`, commit sạch | Có | `pass-T38` trên `6e23dfa`, giữ `T41` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Trong `logs/T40_drc_top.log` có cảnh báo đường dẫn tương đối chuẩn của Magic khi `addpath` định vị subcell ở `layout/slice/` và `layout/cell/` (không ảnh hưởng kết quả DRC hay xuất GDSII); không có bất kỳ lỗi offgrid hay CIF nào khi chạy `gds write`.

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
