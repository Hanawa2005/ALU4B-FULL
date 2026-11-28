# CHANGELOG.md – LỊCH SỬ (append-only; mỗi dòng: giờ | Task | việc | file chính | kết quả)

---
Sat Nov 28 19:52:12 +07 2026 | T901 | Liệt kê 9 file :Zone.Identifier (chờ xác nhận xoá); tạo reports/ & docs/; chuyển 3 file .md; sửa tham chiếu docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md | INBOX.md, TASKS.md, STATE.md, reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md | Đang chờ xác nhận xoá :Zone.Identifier

Sat Nov 28 19:54:56 +07 2026 | T901 | Xoá đúng 9 file :Zone.Identifier theo xác nhận; find còn 0; kiểm tra ls -R (chưa git commit) | TASKS.md, STATE.md, CHANGELOG.md | T901 hoàn thành theo xác nhận của người dùng

Sat Nov 28 19:54:56 +07 2026 | T901 | Xoá đúng 9 file :Zone.Identifier theo xác nhận; find còn 0; kiểm tra ls -R (chưa git commit) | TASKS.md, STATE.md, CHANGELOG.md | T901 hoàn thành theo xác nhận của người dùng

Sat Nov 28 20:11:40 +07 2026 | T00 | Kiểm tra môi trường: 4 công cụ THIẾU trên host WSL (EXIT_CODE 127), phát hiện trong Docker hpretl/iic-osic-tools:latest; sky130A & 4 file cốt lõi & 3 corner tt/ss/ff ĐẠT tại ~/.ciel/.../sky130A; dừng theo Điều kiện dừng khi thiếu | logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, STATE.md, TASKS.md | Cần quyết định (bị chặn [!] — chờ người dùng)

Sat Nov 28 20:17:16 +07 2026 | T00 | Ghi nhận quyết định Hướng 1 (Docker hpretl/iic-osic-tools); giữ T00 ở [!] chờ Task Card T00 bản mới; không cài đặt/sudo/docker pull|rm|update; chưa tạo 9 thư mục và chưa git init | INBOX.md, STATE.md, TASKS.md, CHANGELOG.md | Đang chờ Task Card T00 bản mới

Sat Nov 28 20:22:36 +07 2026 | T00 | Khóa image hpretl/iic-osic-tools@sha256:2a37a0e0...; tạo scripts/run_eda.sh; xác minh 4 công cụ, magic qua xvfb-run, sky130A (4 file + tt/ff/ss), WSLg, 9 thư mục + 14 .gitkeep, git init; dừng trước commit do thiếu user.name/user.email | scripts/run_eda.sh, logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, STATE.md, TASKS.md | Cần quyết định / READY_FOR_REVIEW phần kiểm tra (T00 → [R], thêm T02)

Sat Nov 28 20:30:53 +07 2026 | T00 | Đặt git config user.name/user.email mức repo; stage 27 file & commit acf8072 ("T00: kiểm tra môi trường"); cập nhật RR_T00.md, STATE.md, TASKS.md (chưa làm T02) | reports/RR_T00.md, STATE.md, TASKS.md, CHANGELOG.md, logs/T00_env_check.log | READY_FOR_REVIEW (chờ phán quyết Gemini)

Sat Nov 28 20:45:49 +07 2026 | T00 | Ghi nhận phán quyết VERDICT | T00 | PASS từ Gemini; gắn tag pass-T00 trên commit acf8072; đồng bộ reports/env_check.md §5; tiếp nhận Task Card T01 | INBOX.md, TASKS.md, STATE.md, CHANGELOG.md, reports/env_check.md | T00 PASS (pass-T00); bắt đầu T01

Sat Nov 28 21:28:43 +07 2026 | T01 | Hoàn thành smoke test headless Xschem→Ngspice→Magic(-dnull)→Netgen với sky130A (vout_low=1.21631e-6 V, vout_high=1.8 V, tphl=79.3875 ps, tplh=92.2853 ps, DRC=3 tapless, LVS match uniquely) | schematic/cell/smoke_inv.sch, sim/tb/smoke_xschem.spice, sim/tb/smoke_inv_tb.spice, verification/lvs/smoke_magic_ext.spice, verification/lvs/smoke_lvs.out, logs/T01_smoke.log, logs/T01_ngspice.log, reports/RR_T01.md, scripts/run_eda.sh | READY_FOR_REVIEW (T01 → [R])

Sat Nov 28 21:29:55 +07 2026 | T01 | Commit d6786e5 ("T01: smoke test luong Xschem-Ngspice-Magic-Netgen", 16 files) và ghi git log -n 1 --stat vào reports/RR_T01.md | reports/RR_T01.md, STATE.md, CHANGELOG.md, logs/T01_smoke.log | READY_FOR_REVIEW (chờ phán quyết Gemini)

Sat Nov 28 22:05:28 +07 2026 | T01 | Ghi nhận VERDICT | T01 | PASS từ Gemini; gắn tag pass-T01 trên commit d6786e5; chốt magic -dnull -noconsole cho batch; tiếp nhận Task Card T02 | INBOX.md, TASKS.md, STATE.md, CHANGELOG.md | T01 PASS (pass-T01); bắt đầu T02

Sat Nov 28 22:24:32 +07 2026 | T02 | Kiểm chứng GUI xschem và magic (-d XR) qua WSLg thành công; sửa scripts/run_eda.sh (--gui bỏ XDG_RUNTIME_DIR host); lưu ảnh xác nhận t02_xschem_gui.png & t02_magic_gui.jpg; cập nhật STATE.md, TASKS.md, RR_T02.md | scripts/run_eda.sh, logs/T02_gui_check.log, reports/RR_T02.md, reports/t02_xschem_gui.png, reports/t02_magic_gui.jpg, STATE.md, TASKS.md | READY_FOR_REVIEW (T02 → [R])

Sat Nov 28 22:25:48 +07 2026 | T02 | Commit 74c6549 ("T02: kiem chung GUI xschem va magic tren WSL2", 11 files) và ghi git log -n 1 --stat vào reports/RR_T02.md | reports/RR_T02.md, STATE.md, CHANGELOG.md, logs/T02_gui_check.log | READY_FOR_REVIEW (chờ phán quyết Gemini)

Sat Nov 28 22:36:48 +07 2026 | T02 | Ghi nhận VERDICT | T02 | PASS từ Gemini; gắn tag pass-T02 trên commit 74c6549d6db667b29adb0b0a51ecf98f029ffbe0; cập nhật TASKS.md (T02 → [x]), STATE.md, CHANGELOG.md; hoàn tất giai đoạn P0 | INBOX.md, TASKS.md, STATE.md, CHANGELOG.md | T02 PASS (pass-T02); chờ Task Card T10

Sat Nov 28 22:50:44 +07 2026 | T10 | Hoàn thành schematic/symbol cell_inv (pfet_01v8 W=0.84/L=0.15, nfet_01v8 W=0.42/L=0.15), xuất subckt từ Xschem, chạy Ngspice tt (CL=10 fF: vout_low=1.21543e-6 V, vout_high=1.80000e+00 V, tphl=77.3389 ps, tplh=89.8878 ps) và vẽ waveform PNG | schematic/cell/cell_inv.sch, schematic/cell/cell_inv.sym, sim/pre_layout/cell_inv.spice, sim/tb/tb_inv.spice, sim/pre_layout/tb_inv_wave.dat, scripts/plot_t10_inv.py, reports/t10_inv_waveform.png, logs/T10_inv.log, logs/T10_ngspice.log, reports/RR_T10.md | READY_FOR_REVIEW (T10 → [R])
Sat Nov 28 22:51:44 +07 2026 | T10 | Commit f0af021 ("T10: schematic symbol cell_inv va mo phong transient", 16 files) và ghi git log -n 1 --stat vào reports/RR_T10.md | reports/RR_T10.md, STATE.md, CHANGELOG.md | READY_FOR_REVIEW (chờ phán quyết Gemini)
Sat Nov 28 23:12:56 +07 2026 | T10 | Ghi nhận VERDICT | T10 | PASS từ Gemini; gắn tag pass-T10 trên commit f0af0213c4cf95d68029341c251353fdb20151c6; tiếp nhận Task Card T11 | INBOX.md, TASKS.md, STATE.md, CHANGELOG.md | T10 PASS (pass-T10); bắt đầu T11
Sat Nov 28 23:16:28 +07 2026 | T11 | Chuẩn hóa xuất netlist pre-layout (set top_is_subckt 1) & LVS (set lvs_netlist 1), thêm XSCHEM_USER_LIBRARY_PATH vào run_eda.sh, kiểm chứng phân cấp tb_inv_hier.sch, đo đủ thông số cell_inv tt (tphl=79.39 ps, tplh=92.29 ps, tpd=85.84 ps, tr=145.77 ps, tf=99.67 ps) | scripts/run_eda.sh, sim/pre_layout/cell_inv.spice, verification/lvs/cell_inv_sch.spice, sim/tb/tb_inv_hier.sch, sim/pre_layout/tb_inv_hier_check.spice, sim/tb/tb_inv.spice, logs/T11_cell_inv.log, logs/T11_ngspice.log, reports/RR_T11.md | READY_FOR_REVIEW (T11 → [R])
Sat Nov 28 23:17:21 +07 2026 | T11 | Commit 7dae3e1 ("T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS", 16 files) và ghi git log -n 1 --stat vào reports/RR_T11.md | reports/RR_T11.md, STATE.md, CHANGELOG.md | READY_FOR_REVIEW (chờ phán quyết Gemini)
Sat Nov 28 23:23:17 +07 2026 | T11 | Ghi nhận VERDICT | T11 | PASS từ Gemini; gắn tag pass-T11 trên commit 7dae3e180f1880a4a809a3b6ec1338c474dfe91e; tiếp nhận Task Card T12 (cell_nand2) | INBOX.md, TASKS.md, STATE.md, CHANGELOG.md | T11 PASS (pass-T11); bắt đầu T12
Sat Nov 28 23:26:27 +07 2026 | T12 | Hoàn thành schematic/symbol cell_nand2 (4 MOSFET), xuất 2 netlist chuẩn (786 B pre-layout, 374 B LVS), mô phỏng Ngspice tt bảng chân trị khớp 100% (y_00=y_01=y_10=y_10_back=1.80 V, y_11=4.86521e-6 V, tphl=120.660 ps, tplh=100.963 ps) | schematic/cell/cell_nand2.sch, schematic/cell/cell_nand2.sym, sim/pre_layout/cell_nand2.spice, verification/lvs/cell_nand2_sch.spice, sim/tb/tb_nand2.spice, sim/pre_layout/tb_nand2_wave.dat, logs/T12_cell_nand2.log, logs/T12_ngspice.log, reports/RR_T12.md | READY_FOR_REVIEW (T12 → [R])
