# RUN REPORT – RR_T72

- Task ID: T72
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 20:08:21 +07 2026 – Tue Dec  1 20:12:42 +07 2026
- Commit git: Sẽ cập nhật sau commit

> **LƯU Ý PHƯƠNG PHÁP LUẬN:** Kết quả tổng hợp tự động từ [rtl/src/alu4_rtl.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/src/alu4_rtl.v) bằng Yosys 0.64 + thư viện `sky130_fd_sc_hd` trong T72 **CHỈ MANG TÍNH SO SÁNH THAM KHẢO (benchmark)**, **KHÔNG** thay thế cho thiết kế full-custom thủ công `top_alu4` (T00–T53) của đồ án.

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T71 | PASS` và `TASK CARD — T72` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T71` trên commit `bc19a7b`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T71 → [x]`, `T72 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Chụp `sha256sum` baseline toàn bộ `122` file trong `layout/`, `schematic/`, `sim/`, `verification/` → [logs/T72_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_before.txt); kiểm kê các file thư viện `sky130_fd_sc_hd` bên trong container (`./scripts/run_eda.sh`) và macro biên dịch (`-DFUNCTIONAL -DUNIT_DELAY=#1`, bỏ `USE_POWER_PINS`) vào [logs/T72_yosys_gls.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_yosys_gls.log#L1-L66).
3. Tạo script tổng hợp [rtl/synth/synth_alu4.ys](file:///home/hanyuihanawa/VLSI/alu4/rtl/synth/synth_alu4.ys) (`read_verilog`, `read_liberty -lib`, `synth -top alu4_rtl`, `dfflibmap`, `abc -liberty`, `clean`, `stat -liberty`, `write_verilog -noattr`) với thư viện `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib` (góc `tt`, `25 °C`, `1.80 V`) và chạy Yosys 0.64 trong container → xuất netlist gate-level [rtl/synth/alu4_synth_sky130.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/synth/alu4_synth_sky130.v) (`7534` B, `455` dòng; `YOSYS_EXIT: 0`).
4. Tạo testbench vét cạn [rtl/tb/tb_alu4_gls_exhaustive.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_gls_exhaustive.v) (`3707` B), biên dịch bằng `iverilog -Wall -DFUNCTIONAL -DUNIT_DELAY=#1` kèm `primitives.v` & `sky130_fd_sc_hd.v` (`GLS_IVERILOG_EXIT: 0`) thành [rtl/results/tb_alu4_gls_exhaustive.vvp](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/tb_alu4_gls_exhaustive.vvp) (`506293` B), chạy `vvp` (`GLS_VVP_EXIT: 0`) xuất [rtl/results/t72_gls_exhaustive.csv](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_gls_exhaustive.csv) (`30661` B).
5. Viết và chạy [scripts/rtl_verify_gls.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/rtl_verify_gls.py) trong container: đối chiếu `2048/2048` vector với [t70_rtl_exhaustive.csv](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t70_rtl_exhaustive.csv) và `golden_model_alu4`, đếm chính xác `26` loại cell (`66` instance), trích diện tích từng cell từ `.lib` (`401.635200` µm²) và số transistor NMOS/PMOS từng cell từ PDK `.spice` + `.cdl` (`460` MOSFET = `229N + 231P`), xuất bảng so sánh tham khảo [rtl/results/t72_synth_vs_custom.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_synth_vs_custom.md) (`7622` B; `VERIFY_GLS_EXIT: 0`).
6. Kiểm tra `sha256sum` sau khi chạy → [logs/T72_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_after.txt), `diff -u` rỗng (`SHA256_DIFF_EXIT: 0`), `git status --short -- layout schematic sim verification` rỗng.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/synth/synth_alu4.ys` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/synth/alu4_synth_sky130.v` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/tb/tb_alu4_gls_exhaustive.v` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/tb_alu4_gls_exhaustive.vvp` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t72_gls_exhaustive.csv` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/rtl/results/t72_synth_vs_custom.md` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/rtl_verify_gls.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T72_yosys_gls.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_before.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_after.txt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T72.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ `logs/T72_yosys_gls.log`)
Trích từ [logs/T72_yosys_gls.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_yosys_gls.log#L1-L944):
```
YOSYS_VER: Yosys 0.64 (git sha1 6d2c445ae, g++ 13.3.0-6ubuntu2~24.04.1 -fPIC -O3)
IVERILOG_VER: Icarus Verilog version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)
-rw-r--r-- 1 root root  1038807 Apr 16  2026 /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/cdl/sky130_fd_sc_hd.cdl
-rw-r--r-- 1 root root 12841637 Apr 16  2026 /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
-rw-r--r-- 1 root root   926412 Apr 16  2026 /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice
-rw-r--r-- 1 root root    50512 Apr 16  2026 /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/primitives.v
-rw-r--r-- 1 root root  3994943 Apr 16  2026 /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v
...
       66  401.635 cells
   Chip area for module '\alu4_rtl': 401.635200
     of which used for sequential elements: 0.000000 (0.00%)
YOSYS_EXIT: 0

=== [T72] 3. GATE-LEVEL SIMULATION (GLS) COMPILE & RUN ===
GLS_IVERILOG_EXIT: 0
=== GLS EXHAUSTIVE SWEEP HOAN TAT: 2048 vectors ghi ra rtl/results/t72_gls_exhaustive.csv ===
GLS_VVP_EXIT: 0

=== [T72] 4. VERIFY GLS & COMPARE WITH FULL-CUSTOM ===
Matched GLS vs RTL   : 2048/2048 (10240/10240 bits = 100.00%)
Matched GLS vs Golden: 2048/2048 (10240/10240 bits = 100.00%)
Synthesized netlist: rtl/synth/alu4_synth_sky130.v
Total stdcell types: 26 | Total stdcell instances: 66 | Unmapped: 0
Total cell area (.lib sum): 401.635200 um^2 | Yosys stat Chip area: 401.6352
Total stdcell transistors (from PDK .spice & .cdl): 460 MOSFET (229N + 231P)
Full-custom top_alu4 transistors (from verification/lvs/top_alu4_lay.spice): 488 MOSFET (244N + 244P)
REPORT_WRITTEN: rtl/results/t72_synth_vs_custom.md
VERDICT: 2048/2048 VECTORS (10240/10240 BITS) MATCH 100% ACROSS GLS, RTL (T70), AND GOLDEN MODEL (EXIT_CODE: 0)
VERIFY_GLS_EXIT: 0
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Tổng hợp Yosys 0.64 (`sky130_fd_sc_hd__tt_025C_1v80.lib`) | `YOSYS_EXIT: 0`; **`66` cells** (`26` loại, `0` unmapped), `Chip area = 401.635200` µm² *(pre-P&R)* | [logs/T72_yosys_gls.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_yosys_gls.log), [rtl/synth/alu4_synth_sky130.v](file:///home/hanyuihanawa/VLSI/alu4/rtl/synth/alu4_synth_sky130.v) | `./scripts/run_eda.sh yosys -s rtl/synth/synth_alu4.ys` |
| Mô phỏng Gate-Level vét cạn (`iverilog` + `vvp`) | `GLS_IVERILOG_EXIT: 0`, `GLS_VVP_EXIT: 0`; **`2048/2048` vector** (`10240/10240` bit = `100.00%`) khớp T70 RTL & `golden_model_alu4` | [rtl/results/t72_gls_exhaustive.csv](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_gls_exhaustive.csv), [logs/T72_yosys_gls.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_yosys_gls.log) | `iverilog -Wall -DFUNCTIONAL -DUNIT_DELAY=#1 ... && vvp ...` |
| Tổng số MOSFET bản Yosys (tham khảo) | **`460` MOSFET** (`229N + 231P`), khớp 26/26 cell giữa `.spice` & `.cdl` PDK *(so với `488` MOSFET `244N + 244P` của full-custom `top_alu4`)* | [rtl/results/t72_synth_vs_custom.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_synth_vs_custom.md), `sky130_fd_sc_hd.{spice,cdl}` | `./scripts/run_eda.sh python3 scripts/rtl_verify_gls.py` |
| Bất biến `layout/`, `schematic/`, `sim/`, `verification/` | `122/122` file nguyên vẹn (`SHA256_DIFF_EXIT: 0`) | [logs/T72_sha256_before.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_before.txt), [logs/T72_sha256_after.txt](file:///home/hanyuihanawa/VLSI/alu4/logs/T72_sha256_after.txt) | `diff -u logs/T72_sha256_before.txt logs/T72_sha256_after.txt` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Yosys tổng hợp thành công `alu4_rtl` sang `sky130_fd_sc_hd` (`YOSYS_EXIT: 0`), sinh `rtl/synth/alu4_synth_sky130.v` (> 0 B) không còn cell trừu tượng, đủ `stat -liberty` | Có (`logs/T72_yosys_gls.log` L68–904, `alu4_synth_sky130.v` `7534` B) | `66` cells, `26` loại, `Chip area = 401.635200` µm² |
| Mô phỏng Gate-Level (`iverilog` + `vvp`) đạt `2048/2048` vector khớp 100% với RTL T70 & mô hình vàng Python (exit code 0) | Có (`logs/T72_yosys_gls.log` L906–944, `rtl/results/t72_gls_exhaustive.csv`) | `GLS_IVERILOG_EXIT: 0`, `GLS_VVP_EXIT: 0`, `VERIFY_GLS_EXIT: 0` |
| `rtl/results/t72_synth_vs_custom.md` lập bảng so sánh tham khảo rõ ràng với `top_alu4` full-custom (`488` MOSFET, `5350.350` µm²), ghi rõ nguồn đếm & lưu ý chỉ mang tính tham khảo | Có (`rtl/results/t72_synth_vs_custom.md` `69` dòng) | Khớp 26/26 cell từ PDK `.spice`/`.cdl`/`.lib` |
| `sha256sum` của `122` file thiết kế bất biến 100%; gắn tag `pass-T71`, cập nhật `INBOX.md`, `TASKS.md` (`T71 → [x]`, `T72 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T72.md`, commit sạch | Có (`SHA256_DIFF_EXIT: 0`) | Tag `pass-T71` trên `bc19a7b`; giữ `T73`, `T60..T61` ở `[ ]` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Cảnh báo vô hại khi `iverilog` biên dịch netlist Yosys trước `sky130_fd_sc_hd.v`:
  ```
  rtl/synth/alu4_synth_sky130.v:3: warning: timescale for alu4_rtl inherited from another file.
  /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v:150804: ...: The inherited timescale is here.
  ```
- Lưu ý tham khảo: Yosys/ABC dùng 1× `lpflow_inputiso1p_1` và 4× `lpflow_isobufsrc_1` vì lệnh chuẩn `read_liberty -lib` không đặt danh sách `dont_use`; đã ghi chú rõ trong [t72_synth_vs_custom.md](file:///home/hanyuihanawa/VLSI/alu4/rtl/results/t72_synth_vs_custom.md).

## 7. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
