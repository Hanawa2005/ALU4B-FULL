# TASKS.md – HÀNG ĐỢI CÔNG VIỆC

Trạng thái: [ ] chưa làm | [~] đang làm | [R] READY_FOR_REVIEW (chờ Gemini) | [x] PASS (đã dán phán quyết) | [!] bị chặn/FAIL
Luật: chỉ MỘT task [~] tại một thời điểm. Task chỉ chuyển [x] khi người dùng dán phán quyết PASS của Gemini.
Mỗi task xong phải có reports/RR_<ID>.md và commit git.

## P0 – Khởi tạo
- [x] T00 Kiểm tra môi trường + git init *(PASS bởi Gemini `[Sat Nov 28 20:45:49 +07 2026]`, tag `pass-T00` trên commit `acf8072`, xem `reports/RR_T00.md`)*
  - Làm: khóa Docker image `hpretl/iic-osic-tools`, tạo `scripts/run_eda.sh`, kiểm tra 4 công cụ + `magic` không GUI + `sky130A` trong container, kiểm tra tiền đề WSLg, chuẩn hóa 9 thư mục + `.gitkeep`, `git init` & commit
  - Đầu ra: `scripts/run_eda.sh`, `logs/T00_env_check.log`, `reports/env_check.md`, `reports/RR_T00.md`, `.gitkeep`
  - Checklist thực thi (tách từ Task Card T00 bản Docker):
    - [x] (Đợt 1 trên host WSL) Đã kiểm tra host WSL và ghi nhận 4 công cụ thiếu trên PATH host trong `logs/T00_env_check.log`
    - [x] Bước 1: Khóa Docker image cục bộ (`docker --version`, `docker images --digests --no-trunc hpretl/iic-osic-tools`, `docker image inspect` Entrypoint/Cmd/Env) → `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`
    - [x] Bước 2: Tạo wrapper `scripts/run_eda.sh` (khóa Image ID/Digest, mount `/foss/designs`, `PDK=sky130A`, UID/GID đồng bộ, `chmod +x`)
    - [x] Bước 3a: Kiểm tra môi trường PDK/mount trong container qua `scripts/run_eda.sh`
    - [x] Bước 3b: Kiểm tra đường dẫn & phiên bản 4 công cụ trong container (`xschem`, `netgen`, `ngspice`, `magic` không GUI với `xvfb-run -a`)
    - [x] Bước 3c: Kiểm tra 4 file cốt lõi của `sky130A` trong `$PDK_ROOT/sky130A` và 3 corner `tt`/`ss`/`ff` (bỏ qua hoàn toàn `~/.ciel` trên host)
    - [x] Bước 4: Kiểm tra tiền đề GUI WSL2 (`DISPLAY`, `WAYLAND_DISPLAY`, `WSL_DISTRO_NAME`, `XDG_RUNTIME_DIR`, `/tmp/.X11-unix`, `/mnt/wslg`)
    - [x] Bước 5: Chuẩn hóa 9 thư mục (`AGENTS.md` mục 6) + 14 `.gitkeep` trong các thư mục rỗng; ghi `find . -maxdepth 2 -not -path '*/.git*' | sort` vào log
    - [x] Bước 6a: Điền `STATE.md`, viết `reports/env_check.md` và `reports/RR_T00.md`, cập nhật `TASKS.md` (`T00 → [R]`, thêm `T02`) và `CHANGELOG.md`
    - [x] Bước 6b-init: Chạy `timeout 30 git init` và kiểm tra `git config user.name` & `user.email` (thiếu cả 2 → `EXIT_CODE: 1`)
    - [x] Bước 6b-commit: Đặt `user.name` (`Hanyui Hanawa`) & `user.email` (`182212565+Hanawa2005@users.noreply.github.com`) mức repo (không `--global`), xác nhận lại, stage & commit `"T00: kiểm tra môi trường"` (`acf8072`), ghi `git log -n 1 --stat` vào `reports/RR_T00.md` (chưa làm `T02`)
  - PASS: đã được Gemini phán quyết PASS (`pass-T00`)
- [x] T01 Smoke test thông luồng headless (Xschem → Ngspice → Magic → Netgen) với `sky130A` *(PASS bởi Gemini `[Sat Nov 28 22:05:28 +07 2026]`, tag `pass-T01` trên commit `d6786e5`, xem `reports/RR_T01.md`; mục B/C của `DECISIONS.md` đã chốt 2026-11-28)*
  - Làm: đồng bộ sai lệch nhỏ ở `reports/env_check.md` §5; kiểm tra/tạo `schematic/cell/smoke_inv.sch` và chạy Xschem headless xuất `sim/tb/smoke_xschem.spice`; tạo `sim/tb/smoke_inv_tb.spice` và chạy Ngspice `tt` đo `vout_low`, `vout_high`, `tphl`, `tplh` → `logs/T01_ngspice.log`; chạy Magic headless (`-dnull -noconsole`) DRC + extract + `ext2spice` → `verification/lvs/smoke_magic_ext.spice`; chạy Netgen LVS batch → `verification/lvs/smoke_lvs.out`; viết `reports/RR_T01.md`, cập nhật `TASKS.md`/`STATE.md`/`CHANGELOG.md` và commit
  - Checklist thực thi (tách từ Task Card T01):
    - [x] Đồng bộ `reports/env_check.md` §5 theo ghi chú sai lệch nhỏ từ phán quyết `T00`
    - [x] Bước 1: Kiểm tra `.sch` mẫu và tạo `schematic/cell/smoke_inv.sch` tối thiểu; xuất `sim/tb/smoke_xschem.spice` bằng `xschem -n -s -q -x` qua `./scripts/run_eda.sh`; xác nhận cú pháp `sky130_fd_pr__nfet_01v8` / `pfet_01v8` và đơn vị W/L (`µm`)
    - [x] Bước 2: Tạo `sim/tb/smoke_inv_tb.spice` (VDD=1.8V, CL=10fF, Wn=0.42µm, Wp=0.84µm, L=0.15µm, PULSE(0 1.8 5n 100p 100p 10n 20n), `.lib .../sky130.lib.spice tt`) và chạy `ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice` đo `vout_low`, `vout_high`, `tphl`, `tplh` tại `0.9 V`
    - [x] Bước 3: Chạy Magic headless (`magic -dnull -noconsole`) đọc cell chuẩn sẵn có (`sky130_fd_sc_hd__inv_1`), chạy `drc check`, `drc catchup`, `drc count total` (`3`), `extract all`, `ext2spice lvs`, `ext2spice` → `verification/lvs/smoke_magic_ext.spice` (không để file `.ext` ở gốc dự án)
    - [x] Bước 4: Chạy Netgen LVS batch → `verification/lvs/smoke_lvs.out` (`Final result: Circuits match uniquely.`)
    - [x] Bước 5: Viết `reports/RR_T01.md`, cập nhật `TASKS.md` (`T01 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T01: smoke test luong Xschem-Ngspice-Magic-Netgen"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T01`); chốt chuẩn `magic -dnull -noconsole` cho batch P3–P5, ALU P1+ dùng `nfet_01v8`/`pfet_01v8`, giữ `sky130.lib.spice`
- [x] T02 Kiểm chứng mở GUI `xschem` và `magic` từ container `iic-osic-tools` trên WSL2 qua WSLg hoặc dự phòng noVNC *(PASS bởi Gemini `[Sat Nov 28 22:36:48 +07 2026]`, tag `pass-T02` trên commit `74c6549`, xem `reports/RR_T02.md`)*
  - Checklist thực thi (tách từ Task Card T02):
    - [x] Bước 1: Sửa nhánh `--gui` của `scripts/run_eda.sh` (bỏ truyền `XDG_RUNTIME_DIR` host để tránh lỗi quyền `/run/user/1000/`), chạy `xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch` qua `./scripts/run_eda.sh --gui` → người dùng xác nhận trực quan kèm ảnh `reports/t02_xschem_gui.png` (`EXIT_CODE: 124` do cửa sổ mở > 60s trước khi đóng)
    - [x] Bước 2: Chạy `magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag` qua `./scripts/run_eda.sh --gui` (`EXIT_CODE: 0` ở L33–36) và mở lại kèm `view` (`L39–52`) → người dùng xác nhận trực quan kèm ảnh `reports/t02_magic_gui.jpg` và xác nhận `"Tất cả điều ổn rồi"`
    - [x] Bước 3 (không cần dùng): WSLg hoạt động bình thường, bỏ qua phương án dự phòng noVNC
    - [x] Bước 4: Ghi lệnh mở GUI chuẩn vào `STATE.md`, viết `reports/RR_T02.md`, cập nhật `TASKS.md` (`T02 → [x]`), `CHANGELOG.md`, commit `"T02: kiem chung GUI xschem va magic tren WSL2"`, gắn tag `pass-T02`
  - PASS: đã được Gemini phán quyết PASS (`pass-T02`); giai đoạn P0 (`T00–T02`) hoàn tất

## P1 – Schematic + symbol (mức transistor)
- [x] T10 Smoke test luồng: inverter + sim transient chạy được (xschem → ngspice) *(PASS bởi Gemini `[Sat Nov 28 23:12:56 +07 2026]`, tag `pass-T10` trên commit `f0af021`, xem `reports/RR_T10.md`)*
  - Đầu ra: `schematic/cell/cell_inv.sch`, `schematic/cell/cell_inv.sym`, `sim/pre_layout/cell_inv.spice`, `sim/tb/tb_inv.spice`, `sim/pre_layout/tb_inv_wave.dat`, `reports/t10_inv_waveform.png`, `logs/T10_inv.log`, `logs/T10_ngspice.log`, `reports/RR_T10.md`
  - Checklist thực thi (tách từ Task Card T10):
    - [x] Bước 1: Tạo `schematic/cell/cell_inv.sch` (PMOS `sky130_fd_pr/pfet_01v8.sym` W=0.84 L=0.15 nf=1 mult=1 body→VDD; NMOS `sky130_fd_pr/nfet_01v8.sym` W=0.42 L=0.15 nf=1 mult=1 body→GND; chân `A`, `Y`, `VDD`, `GND`)
    - [x] Bước 2: Tạo symbol `schematic/cell/cell_inv.sym` (đủ 4 chân `A`, `Y`, `VDD`, `GND`, `type=subcircuit`)
    - [x] Bước 3: Xuất netlist `sim/pre_layout/cell_inv.spice` bằng `xschem -n -s -q -x` qua `./scripts/run_eda.sh`; kiểm tra `.subckt cell_inv ...` và `.ends` không bị comment `**` (kiểm tra biến `lvs_netlist` trong `xschemrc`)
    - [x] Bước 4: Tạo `sim/tb/tb_inv.spice` (`.include "../pre_layout/cell_inv.spice"`, `.lib .../sky130.lib.spice tt`, `VDD=1.8 V`, `CL=10 fF`, `PULSE(0 1.8 5n 100p 100p 20n 40n)`, `.tran 10p 50n`, `.meas tran`, `wrdata sim/pre_layout/tb_inv_wave.dat v(A) v(Y)`) và chạy `ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice`
    - [x] Bước 5: Vẽ waveform PNG `reports/t10_inv_waveform.png` bằng Python (`matplotlib`) trong container (trục ns/V, đường ngưỡng 0.9 V)
    - [x] Bước 6: Viết `reports/RR_T10.md`, cập nhật `TASKS.md` (`T10 → [x]`), `STATE.md`, `CHANGELOG.md`, commit `"T10: schematic symbol cell_inv va mo phong transient"`, gắn tag `pass-T10`
  - PASS: đã được Gemini phán quyết PASS (`pass-T10`)
- [x] T11 cell_inv (hoàn thiện + symbol)         dep: T10 *(PASS bởi Gemini `[Sat Nov 28 23:23:17 +07 2026]`, tag `pass-T11` trên commit `7dae3e1`, xem `reports/RR_T11.md`)*
  - Đầu ra: `schematic/cell/cell_inv.sch`, `schematic/cell/cell_inv.sym`, `sim/tb/tb_inv_hier.sch`, `sim/pre_layout/tb_inv_hier_check.spice`, `sim/pre_layout/cell_inv.spice` (đủ `ad/as/pd/ps/nrd/nrs`), `verification/lvs/cell_inv_sch.spice` (`lvs_netlist=1`), `sim/tb/tb_inv.spice`, `logs/T11_cell_inv.log`, `logs/T11_ngspice.log`, `reports/RR_T11.md`
  - Checklist thực thi (tách từ Task Card T11):
    - [x] Bước 1a: Grep trong `/foss/tools/xschem/share/xschem/xschem.tcl` các biến liên quan `lvs_netlist` / `top_subckt` / `spice_top_subckt` để tìm cờ xuất `.subckt` không comment mà giữ đủ `ad/as/pd/ps/nrd/nrs`
    - [x] Bước 1b: Xuất LVS netlist `verification/lvs/cell_inv_sch.spice` với `--tcl "set lvs_netlist 1"` và xuất Pre-layout netlist `sim/pre_layout/cell_inv.spice` đủ `ad/as/pd/ps/nrd/nrs` + `.subckt cell_inv A Y VDD GND ... .ends` hợp lệ
    - [x] Bước 2: Tạo `sim/tb/tb_inv_hier.sch` gọi 1 instance `cell_inv.sym` (nối 4 chân `A`, `Y`, `VDD`, `GND`), xuất `sim/pre_layout/tb_inv_hier_check.spice` (không bật `lvs_netlist=1`) để kiểm chứng liên kết `cell_inv.sym` → `cell_inv.sch` và khối `.subckt cell_inv` đủ `ad/as/pd/ps/nrd/nrs`
    - [x] Bước 3: Cập nhật `sim/tb/tb_inv.spice` dùng `sim/pre_layout/cell_inv.spice` (đủ `ad/as/pd/ps/nrd/nrs`), bổ sung `.meas tran` cho 2 trạng thái (`vout_high_init`/`vout_high`, `vout_low`), `tphl`, `tplh` tại `0.9 V`, `tpd = param('(tphl+tplh)/2')`, `tr` (`0.18 V → 1.62 V`), `tf` (`1.62 V → 0.18 V`), và chạy `ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice`
    - [x] Bước 4: Ghi chuẩn lệnh xuất netlist (pre-layout vs LVS) vào `STATE.md`, viết `reports/RR_T11.md`, cập nhật `TASKS.md` (`T10 → [x]`, `T11 → [R]`), `CHANGELOG.md`, gắn tag `pass-T10`, và commit `"T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T11`)
- [x] T12 cell_nand2 + test chức năng bảng chân trị   dep: T11 *(PASS bởi Gemini `[Sat Nov 28 23:31:41 +07 2026]`, tag `pass-T12` trên commit `4abbdbf`, xem `reports/RR_T12.md`)*
  - Đầu ra: `schematic/cell/cell_nand2.sch`, `schematic/cell/cell_nand2.sym`, `sim/pre_layout/cell_nand2.spice`, `verification/lvs/cell_nand2_sch.spice`, `sim/tb/tb_nand2.spice`, `sim/pre_layout/tb_nand2_wave.dat`, `logs/T12_cell_nand2.log`, `logs/T12_ngspice.log`, `reports/RR_T12.md`
  - Checklist thực thi (tách từ Task Card T12):
    - [x] Bước 1: Tạo `schematic/cell/cell_nand2.sch` (2× `pfet_01v8` `W=0.84, L=0.15, nf=1, mult=1` song song kéo `Y` lên `VDD`, body→`VDD`; 2× `nfet_01v8` `W=0.42, L=0.15, nf=1, mult=1` nối tiếp qua nút nội bộ kéo `Y` xuống `GND`, body→`GND`; 5 chân `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 2: Tạo `schematic/cell/cell_nand2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 5 chân `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/cell_nand2.spice` (`set top_is_subckt 1`) và `verification/lvs/cell_nand2_sch.spice` (`set lvs_netlist 1`), kiểm tra nguyên văn cả 2 file trong `logs/T12_cell_nand2.log`
    - [x] Bước 4: Tạo `sim/tb/tb_nand2.spice` (`VDD=1.8 V`, `GND=0`, `CL=10 fF`, `tr=tf=100 ps`, chuỗi `00 → 01 → 10 → 11 → 10` giữ `20 ns`/vector = `100 ns`, `.meas tran y_00/y_01/y_10/y_11/y_10_back` và `tphl`/`tplh` tại `0.9 V`, `wrdata sim/pre_layout/tb_nand2_wave.dat`) và chạy Ngspice `tt` → `logs/T12_ngspice.log`
    - [x] Bước 5: Gắn `pass-T11`, viết `reports/RR_T12.md`, cập nhật `TASKS.md` (`T11 → [x]`, `T12 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T12: schematic symbol cell_nand2 va mo phong bang chan tri"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T12`)
- [x] T13 cell_nor2  + test chức năng             dep: T11 *(PASS bởi Gemini `[Sat Nov 28 23:38:40 +07 2026]`, tag `pass-T13` trên commit `1808745`, xem `reports/RR_T13.md`)*
  - Đầu ra: `schematic/cell/cell_nor2.sch`, `schematic/cell/cell_nor2.sym`, `sim/pre_layout/cell_nor2.spice`, `verification/lvs/cell_nor2_sch.spice`, `sim/tb/tb_nor2.spice`, `sim/pre_layout/tb_nor2_wave.dat`, `logs/T13_cell_nor2.log`, `logs/T13_ngspice.log`, `reports/RR_T13.md`
  - Checklist thực thi (tách từ Task Card T13):
    - [x] Bước 1: Tạo `schematic/cell/cell_nor2.sch` (2× `pfet_01v8` `W=0.84, L=0.15, nf=1, mult=1` nối tiếp qua nút nội bộ kéo `Y` lên `VDD`, body→`VDD`; 2× `nfet_01v8` `W=0.42, L=0.15, nf=1, mult=1` song song kéo `Y` xuống `GND`, body→`GND`; 5 chân `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 2: Tạo `schematic/cell/cell_nor2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 5 chân `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/cell_nor2.spice` (`set top_is_subckt 1`) và `verification/lvs/cell_nor2_sch.spice` (`set lvs_netlist 1`), kiểm tra nguyên văn cả 2 file trong `logs/T13_cell_nor2.log`
    - [x] Bước 4: Tạo `sim/tb/tb_nor2.spice` (`VDD=1.8 V`, `GND=0`, `CL=10 fF`, `tr=tf=100 ps`, chuỗi `00 → 01 → 00 → 10 → 11` giữ `20 ns`/vector = `100 ns`, `.meas tran y_00/y_01/y_00_back/y_10/y_11` và `tphl`/`tplh` tại `0.9 V`, `wrdata sim/pre_layout/tb_nor2_wave.dat`) và chạy Ngspice `tt` → `logs/T13_ngspice.log`
    - [x] Bước 5: Gắn `pass-T12`, viết `reports/RR_T13.md`, cập nhật `TASKS.md` (`T12 → [x]`, `T13 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T13: schematic symbol cell_nor2 va mo phong bang chan tri"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T13`)
- [x] T14 cell_xor2  + test chức năng             dep: T12 *(PASS bởi Gemini `[Sun Nov 29 12:26:36 +07 2026]`, tag `pass-T14` trên commit `02aa302`, xem `reports/RR_T14.md`)*
  - Đầu ra: `schematic/cell/cell_xor2.sch`, `schematic/cell/cell_xor2.sym`, `sim/pre_layout/cell_xor2.spice`, `verification/lvs/cell_xor2_sch.spice`, `sim/tb/tb_xor2.spice`, `sim/pre_layout/tb_xor2_wave.dat`, `logs/T14_cell_xor2.log`, `logs/T14_ngspice.log`, `reports/RR_T14.md`
  - Checklist thực thi (tách từ Task Card T14):
    - [x] Bước 1: Tạo `schematic/cell/cell_xor2.sch` ghép 4 instance `cell/cell_nand2.sym` (X1: `n1=NAND(A,B)`, X2: `n2=NAND(A,n1)`, X3: `n3=NAND(B,n1)`, X4: `Y=NAND(n2,n3)`, nối đủ `VDD`, `GND`; 5 chân ngoài `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 2: Tạo `schematic/cell/cell_xor2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 5 chân `A`, `B`, `Y`, `VDD`, `GND`)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/cell_xor2.spice` (`set top_is_subckt 1`, kiểm tra mở rộng `cell/cell_nand2.sym` đủ `ad/as/pd/ps/nrd/nrs`) và `verification/lvs/cell_xor2_sch.spice` (`set lvs_netlist 1`), kiểm tra nguyên văn cả 2 file trong `logs/T14_cell_xor2.log`
    - [x] Bước 4: Tạo `sim/tb/tb_xor2.spice` (`VDD=1.8 V`, `GND=0`, `CL=10 fF`, `tr=tf=100 ps`, chuỗi `00 → 01 → 11 → 10 → 00` giữ `20 ns`/vector = `100 ns`, `.meas tran y_00/y_01/y_11/y_10/y_00_back` và `tplh`/`tphl` tại `0.9 V`, `wrdata sim/pre_layout/tb_xor2_wave.dat`) và chạy Ngspice `tt` → `logs/T14_ngspice.log`
    - [x] Bước 5: Gắn `pass-T13`, viết `reports/RR_T14.md` (kèm đếm tổng 16 transistor từ netlist), cập nhật `TASKS.md` (`T13 → [x]`, `T14 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T14: schematic symbol cell_xor2 va mo phong bang chan tri"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T14`)
- [x] T15 cell_mux2 (hoặc kiểu đã chốt) + test    dep: T11 *(PASS bởi Gemini `[Sun Nov 29 12:37:06 +07 2026]`, tag `pass-T15` trên commit `c55b999`, xem `reports/RR_T15.md`)*
  - Đầu ra: `schematic/cell/cell_mux2.sch`, `schematic/cell/cell_mux2.sym`, `sim/pre_layout/cell_mux2.spice`, `verification/lvs/cell_mux2_sch.spice`, `sim/tb/tb_mux2.spice`, `sim/pre_layout/tb_mux2_wave.dat`, `logs/T15_cell_mux2.log`, `logs/T15_ngspice.log`, `reports/RR_T15.md`
  - Checklist thực thi (tách từ Task Card T15):
    - [x] Bước 1: Tạo `schematic/cell/cell_mux2.sch` (4 MOSFET TG: `XMn0` gate=`SB` body=`GND`, `XMp0` gate=`S` body=`VDD` nối `D0–Y`; `XMn1` gate=`S` body=`GND`, `XMp1` gate=`SB` body=`VDD` nối `D1–Y`; `W=0.42`/`W=0.84`, `L=0.15`, `nf=1`, `mult=1`; 7 chân `D0, D1, S, SB, Y, VDD, GND`)
    - [x] Bước 2: Tạo `schematic/cell/cell_mux2.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 7 chân `D0, D1, S, SB, Y, VDD, GND`)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/cell_mux2.spice` (`set top_is_subckt 1`) và `verification/lvs/cell_mux2_sch.spice` (`set lvs_netlist 1`), ghi nguyên văn cả 2 file vào `logs/T15_cell_mux2.log`
    - [x] Bước 4: Tạo `sim/tb/tb_mux2.spice` (`.include cell_inv.spice` + `cell_mux2.spice`, `Xinv_s S SB VDD 0 cell_inv`, `VDD=1.8 V`, `CL=10 fF`, `tr=tf=100 ps`, phủ đủ 8 tổ hợp `(S,D0,D1) = 000→001→010→011→100→101→110→111` giữ `20 ns`/vector, `.meas tran y_000..y_111` và `tplh`/`tphl` tại `0.9 V`, `wrdata sim/pre_layout/tb_mux2_wave.dat`) và chạy Ngspice `tt` → `logs/T15_ngspice.log`
    - [x] Bước 5: Gắn `pass-T14`, viết `reports/RR_T15.md` (8 tổ hợp expected vs actual, đếm 4 MOSFET), cập nhật `TASKS.md` (`T14 → [x]`, `T15 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T15: schematic symbol cell_mux2 TG va mo phong 8 to hop"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T15`)
- [x] T16 cell_fa (full adder) + test 8 tổ hợp    dep: T14 *(PASS bởi Gemini `[Sun Nov 29 12:52:34 +07 2026]`, tag `pass-T16` trên commit `34f37e7`, xem `reports/RR_T16.md`)*
  - Đầu ra: `schematic/cell/cell_fa.sch`, `schematic/cell/cell_fa.sym`, `sim/pre_layout/cell_fa.spice`, `verification/lvs/cell_fa_sch.spice`, `sim/tb/tb_fa.spice`, `sim/pre_layout/tb_fa_wave.dat`, `logs/T16_cell_fa.log`, `logs/T16_ngspice.log`, `reports/RR_T16.md`
  - Checklist thực thi (tách từ Task Card T16):
    - [x] Bước 1: Tạo `schematic/cell/cell_fa.sch` ghép 2× `cell/cell_xor2.sym` + 3× `cell/cell_nand2.sym` (`Xxor1: p=A⊕B`, `Xxor2: Sum=p⊕Cin`, `Xnand1: n_ab=NAND(A,B)`, `Xnand2: n_pc=NAND(p,Cin)`, `Xnand3: Cout=NAND(n_ab,n_pc)`), nối dây vật lý rail `VDD`/`GND` tới đủ 5 instance; 7 chân ngoài `A, B, Cin, Sum, Cout, VDD, GND`
    - [x] Bước 2: Tạo `schematic/cell/cell_fa.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 7 chân `A, B, Cin, Sum, Cout, VDD, GND`)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/cell_fa.spice` (`set top_is_subckt 1`, mở rộng đủ `cell_xor2` và `cell_nand2`) và `verification/lvs/cell_fa_sch.spice` (`set lvs_netlist 1`), ghi nguyên văn cả 2 file vào `logs/T16_cell_fa.log`
    - [x] Bước 4: Tạo `sim/tb/tb_fa.spice` (`VDD=1.8 V`, `GND=0`, `CL=10 fF` tại cả `Sum` & `Cout`, `tr=tf=100 ps`, chuỗi `(A,B,Cin) = 000→001→010→011→100→101→110→111` giữ `20 ns`/vector = `160 ns`, `.meas tran sum_000..sum_111`, `cout_000..cout_111`, `t_cin_cout_lh`, `t_cin_sum_lh`, `t_cin_sum_hl` tại `0.9 V`, `wrdata sim/pre_layout/tb_fa_wave.dat`) và chạy Ngspice `tt` → `logs/T16_ngspice.log`
    - [x] Bước 5: Gắn `pass-T15`, viết `reports/RR_T16.md` (8 tổ hợp `Sum` & `Cout`, đếm 44 MOSFET), cập nhật `TASKS.md` (`T15 → [x]`, `T16 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T16: schematic symbol cell_fa va mo phong 8 to hop"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T16`)
  - Với mỗi cell PASS khi: schematic hoàn toàn bằng transistor; symbol đủ chân (kể cả VDD/GND); bảng chân trị mô phỏng khớp 100%; log đính kèm
- [x] T17 slice_alu1b: 1-bit slice (adder-path + logic-unit + MUX 8:1) + symbol  dep: T12–T16 *(nguồn: INBOX.md `[Sun Nov 29 12:52:34 +07 2026]`)*
  - Đầu ra: `schematic/slice/slice_alu1b.sch`, `schematic/slice/slice_alu1b.sym`, `sim/pre_layout/slice_alu1b.spice`, `verification/lvs/slice_alu1b_sch.spice`, `sim/tb/tb_slice_alu1b.spice`, `sim/pre_layout/tb_slice_alu1b_wave.dat`, `logs/T17_slice_alu1b.log`, `logs/T17_ngspice.log`, `reports/RR_T17.md`
  - Checklist thực thi (tách từ Task Card T17):
    - [x] Bước 1: Tạo `schematic/slice/slice_alu1b.sch` ghép hoàn toàn từ 6 cell đã PASS (`Xxor_b` + `Xfa`; `Xnand_and+Xinv_and`, `Xnor_or+Xinv_or`, `Xxor_log`, `Xinv_not`; cây `6× cell_mux2`; buffer `Xbuf1+Xbuf2` = 118 MOSFET), nối đủ `VDD`/`GND` và 15 chân ngoài `A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND`
    - [x] Bước 2: Tạo `schematic/slice/slice_alu1b.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 15 chân khớp tên)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/slice_alu1b.spice` (`set top_is_subckt 1`) và `verification/lvs/slice_alu1b_sch.spice` (`set lvs_netlist 1`), kiểm tra mở rộng đủ 6 cell con, không `IS MISSING`/nút nổi, đếm đủ `118` MOSFET
    - [x] Bước 4: Tạo `sim/tb/tb_slice_alu1b.spice` (tạo `S0B/S1B/S2B` bằng `3× cell_inv`, `CL=10 fF` tại `Result` & `Cout`, ≥ 12 vector giữ `20 ns`/vector phủ đủ 8 phép `ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`, `.meas tran`, `wrdata sim/pre_layout/tb_slice_alu1b_wave.dat`) và chạy Ngspice `tt` (`timeout 180`) → `logs/T17_ngspice.log`
    - [x] Bước 5: Gắn `pass-T16`, viết `reports/RR_T17.md` (expected vs actual đủ 8 phép, bảng đếm 118 MOSFET), cập nhật `TASKS.md` (`T16 → [x]`, `T17 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T17: schematic symbol slice_alu1b va mo phong du 8 phep"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T17`)
- [x] T18 top_alu4 schematic (4 slice nối carry) + symbol  dep: T17 *(nguồn: INBOX.md `[Sun Nov 29 13:01:09 +07 2026]`)*
  - Đầu ra: `schematic/top/top_alu4.sch`, `schematic/top/top_alu4.sym`, `sim/pre_layout/top_alu4.spice`, `verification/lvs/top_alu4_sch.spice`, `scripts/count_devices.py`, `logs/T18_top_alu4.log`, `reports/RR_T18.md`
  - Checklist thực thi (tách từ Task Card T18):
    - [x] Bước 1: Tạo `schematic/top/top_alu4.sch` (phân cấp 100%, 4× `slice_alu1b` + 3× `cell_inv` cho S0B/S1B/S2B + gating Cout bằng 1× `cell_nor2` + 1× `cell_nand2` + 1× `cell_inv`, 18 chân: A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, VDD, GND)
    - [x] Bước 2: Tạo `schematic/top/top_alu4.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 18 chân khớp tên)
    - [x] Bước 3: Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/top_alu4.spice` (`set top_is_subckt 1`) và `verification/lvs/top_alu4_sch.spice` (`set lvs_netlist 1`), kiểm tra không có `IS MISSING` hay nút nguồn nổi
    - [x] Bước 4: Viết script `scripts/count_devices.py`, chạy qua `run_eda.sh` kiểm đếm phân cấp đệ quy 2 netlist, xác nhận 488 MOSFET (244 pfet + 244 nfet) khớp 100%
    - [x] Bước 5: Gắn `pass-T17`, viết `reports/RR_T18.md`, cập nhật `TASKS.md` (`T17 → [x]`, `T18 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T18: schematic symbol top_alu4 va kiem dem thiet bi tu netlist"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T18`)
- [x] T20 tb_alu4_arith: ADD, SUB (thường + biên: 0000, 1111, tràn, carry/borrow)  dep: T18 *(nguồn: INBOX.md `[Sun Nov 29 13:11:27 +07 2026]`)*
  - Đầu ra: `sim/tb/tb_alu4_arith.spice`, `sim/pre_layout/tb_alu4_arith_wave.dat`, `scripts/verify_t20_arith.py`, `logs/T20_arith.log`, `logs/T20_ngspice.log`, `reports/RR_T20.md`
  - Checklist thực thi (tách từ Task Card T20):
    - [x] Bước 1: Tạo testbench `sim/tb/tb_alu4_arith.spice` gọi `sim/pre_layout/top_alu4.spice`, nạp `sky130.lib.spice tt`, đặt tụ tải `CL = 10 fF` tại 5 ngõ ra `Result0..Result3, Cout`, cấp nguồn `VDD = 1.8 V`, ngõ vào PWL `tr = tf = 100 ps`, giữ 20 ns/vector (12 vector: 6 ADD + 6 SUB = 240 ns), đo 60 điện áp ngõ ra tại cuối khoảng giữ (AT=19n..239n) và xuất waveform `tb_alu4_arith_wave.dat`
    - [x] Bước 2: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 300`) → `logs/T20_ngspice.log`
    - [x] Bước 3: Viết script `scripts/verify_t20_arith.py` tính độc lập 4-bit, kiểm tra khớp 100% (12/12 vector, 60/60 bit, < 0.1 V → 0, > 1.7 V → 1) từ `logs/T20_ngspice.log`
    - [x] Bước 4: Gắn `pass-T18`, viết `reports/RR_T20.md`, cập nhật `TASKS.md` (`T18 → [x]`, `T20 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T20: testbench va mo phong pre-layout ADD SUB cho top_alu4"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T20`)
- [x] T21 tb_alu4_logic: AND, OR, XOR, NOT (NOT bỏ qua B)  dep: T18 *(nguồn: INBOX.md `[Sun Nov 29 13:23:42 +07 2026]`)*
  - Đầu ra: `sim/tb/tb_alu4_logic.spice`, `sim/pre_layout/tb_alu4_logic_wave.dat`, `scripts/verify_t21_logic.py`, `logs/T21_logic.log`, `logs/T21_ngspice.log`, `reports/RR_T21.md`
  - Checklist thực thi (tách từ Task Card T21):
    - [x] Bước 1: Tạo testbench `sim/tb/tb_alu4_logic.spice` gọi `sim/pre_layout/top_alu4.spice`, nạp `sky130.lib.spice tt`, đặt tụ tải `CL = 10 fF` tại 5 ngõ ra `Result0..Result3, Cout`, cấp nguồn `VDD = 1.8 V`, ngõ vào PWL `tr = tf = 100 ps`, giữ 20 ns/vector (12 vector: 3 AND + 3 OR + 3 XOR + 3 NOT = 240 ns), đo 60 điện áp ngõ ra tại cuối khoảng giữ (AT=19n..239n) và xuất waveform `tb_alu4_logic_wave.dat`
    - [x] Bước 2: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 300`) → `logs/T21_ngspice.log`
    - [x] Bước 3: Viết script `scripts/verify_t21_logic.py` tính độc lập 4-bit, kiểm tra khớp 100% (12/12 vector, 60/60 bit, < 0.1 V → 0, > 1.7 V → 1), kiểm chứng NOT độc lập B (V09 == V10) và Cout < 0.1 V trên toàn bộ 12 vector
    - [x] Bước 4: Gắn `pass-T20`, viết `reports/RR_T21.md`, cập nhật `TASKS.md` (`T20 → [x]`, `T21 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T21: testbench va mo phong pre-layout AND OR XOR NOT cho top_alu4"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T21`)
- [x] T22 tb_alu4_shift: SHL, SHR (bit tràn ra, bit mới = 0)  dep: T18 *(PASS bởi Gemini `[Sun Nov 29 13:46:17 +07 2026]`, tag `pass-T22` trên commit `723daf0`, xem `reports/RR_T22.md`)*
  - Đầu ra: `sim/tb/tb_alu4_shift.spice`, `sim/pre_layout/tb_alu4_shift_wave.dat`, `scripts/verify_t22_shift.py`, `logs/T22_shift.log`, `logs/T22_ngspice.log`, `reports/RR_T22.md`
  - Checklist thực thi (tách từ Task Card T22):
    - [x] Bước 1: Tạo testbench `sim/tb/tb_alu4_shift.spice` gọi `sim/pre_layout/top_alu4.spice`, nạp `sky130.lib.spice tt`, đặt tụ tải `CL = 10 fF` tại 5 ngõ ra `Result0..Result3, Cout`, cấp nguồn `VDD = 1.8 V`, ngõ vào PWL `tr = tf = 100 ps`, giữ 20 ns/vector (10 vector: 5 SHL + 5 SHR = 200 ns), đo 50 điện áp ngõ ra tại cuối khoảng giữ (AT=19n..199n) và xuất waveform `tb_alu4_shift_wave.dat`
    - [x] Bước 2: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 300`) → `logs/T22_ngspice.log`
    - [x] Bước 3: Viết script `scripts/verify_t22_shift.py` tính độc lập 4-bit, kiểm tra khớp 100% (10/10 vector, 50/50 bit, < 0.1 V → 0, > 1.7 V → 1), kiểm chứng bit mới điền 0 (R0=0 mọi SHL, R3=0 mọi SHR) và Cout < 0.1 V trên toàn bộ 10 vector
    - [x] Bước 4: Gắn `pass-T21`, viết `reports/RR_T22.md`, cập nhật `TASKS.md` (`T21 → [x]`, `T22 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T22: testbench va mo phong pre-layout SHL SHR cho top_alu4"`
  - PASS: đã được Gemini phán quyết PASS (`pass-T22`)
- [R] T23 Hồi quy đủ 8 phép: bảng expected (tính từ script, độc lập mạch) vs actual  dep: T20–T22 *(nguồn: INBOX.md `[Sun Nov 29 13:46:17 +07 2026]`)*
  - Đầu ra: `sim/tb/tb_alu4_regression.spice`, `sim/pre_layout/tb_alu4_regression_wave.dat`, `scripts/verify_t23_regression.py`, `scripts/plot_t23_regression.py`, `reports/t23_regression_table.md`, `reports/t23_regression_waveform.png`, `logs/T23_regression.log`, `logs/T23_ngspice.log`, `reports/RR_T23.md`
  - Checklist thực thi (tách từ Task Card T23):
    - [x] Bước 1: Tạo testbench hồi quy `sim/tb/tb_alu4_regression.spice` gọi `sim/pre_layout/top_alu4.spice`, nạp `sky130.lib.spice tt`, đặt tụ tải `CL = 10 fF` tại đủ 5 ngõ ra `Result0..3, Cout`, cấp nguồn `VDD = 1.8 V`, ngõ vào PWL `tr = tf = 100 ps`, giữ 20 ns/vector gồm 24 vector (3 vector/phép × 8 phép = 480 ns), đo 120 điện áp `.meas tran` tại cuối mỗi khoảng giữ (`AT=19n..479n`) và xuất waveform `tb_alu4_regression_wave.dat`
    - [x] Bước 2: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 600`) → `logs/T23_ngspice.log`
    - [x] Bước 3: Viết script `scripts/verify_t23_regression.py` (hỗ trợ `--log`) tính độc lập theo mô hình vàng 4-bit cả 8 opcode, đối chiếu 100% vector (24/24 vector, 120/120 bit, < 0.1 V → 0, > 1.7 V → 1), xuất bảng tổng hợp `reports/t23_regression_table.md`, chạy qua `run_eda.sh` (`timeout 60`) → `logs/T23_regression.log`
    - [x] Bước 4: Viết script `scripts/plot_t23_regression.py` vẽ đồ thị waveform từ `sim/pre_layout/tb_alu4_regression_wave.dat` (trục thời gian 0..480 ns, phân vùng 8 phép toán) xuất ra ảnh `reports/t23_regression_waveform.png`
    - [x] Bước 5: Gắn `pass-T22`, viết `reports/RR_T23.md`, cập nhật `TASKS.md` (`T22 → [x]`, `T23 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T23: hoi quy du 8 phep va mo hinh vang doc lap cho top_alu4"`
- [ ] T24 Đo delay pre-layout: tpLH, tpHL, tpd, tr, tf (50% VDD, có CL); critical path carry bit0→bit3  dep: T23, DECISIONS mục C
  - PASS: số đo lấy từ .meas/log; nêu rõ vector và cặp trig/targ
- [ ] T25 [ADV] Power trung bình + PDP (pre-layout)  dep: T24

## P3 – Layout (Magic, sky130A)
- [ ] T30 Quy ước layout cell: chiều cao chuẩn, rail VDD trên/GND dưới thẳng hàng, vị trí tap, quy tắc đặt chân; ghi docs/layout_rules.md kèm nguồn tài liệu
- [ ] T31 layout cell_inv + DRC 0 + LVS match   dep: T11, T30
- [ ] T32 layout cell_nand2 + DRC + LVS         dep: T12, T31
- [ ] T33 layout cell_nor2  + DRC + LVS         dep: T13, T31
- [ ] T34 layout cell_xor2  + DRC + LVS         dep: T14, T32
- [ ] T35 layout cell_mux2  + DRC + LVS         dep: T15, T31
- [ ] T36 layout cell_fa    + DRC + LVS         dep: T16, T34
- [ ] T37 layout slice_alu1b + DRC + LVS        dep: T17, T31–T36
  - Mỗi layout PASS khi: DRC 0 lỗi; LVS match; báo cáo nằm trong verification/drc|lvs; netlist layout & schematic lưu cạnh nhau

## P4 – Xác minh top
- [ ] T38 layout top_alu4 (ghép 4 slice, đi dây carry/điều khiển)  dep: T37
- [ ] T40 DRC top: 0 lỗi  dep: T38
- [ ] T41 LVS top: match (tên chân, số thiết bị khớp schematic T18)  dep: T38

## P5 – [ADV] Post-layout
- [ ] T50 PEX trích xuất ký sinh từ layout top (ghi rõ lệnh, tham số, nguồn tài liệu)  dep: T41
- [ ] T51 Chạy lại testbench T23 và đo delay T24 trên netlist post-layout  dep: T50
- [ ] T52 Corner tt/ss/ff cho delay (pre và/hoặc post)  dep: T24
- [ ] T53 Bảng so sánh pre vs post, tt vs ss vs ff; nhận xét có dẫn bằng chứng  dep: T51, T52

## P6 – Báo cáo
- [ ] T60 Gói dữ liệu báo cáo: bảng số liệu, ảnh waveform, ảnh layout, ảnh DRC/LVS, liệt kê file nguồn  dep: T41 (+T53 nếu làm ADV)
- [ ] T61 Bản nháp báo cáo theo 7 yêu cầu của đề (mỗi yêu cầu một mục, kèm bằng chứng)  dep: T60

## Task phát sinh
(Antigravity thêm tại đây, có ID T9xx, ghi nguồn chỉ thị từ INBOX.md)
- [x] T901 Dọn dẹp ban đầu và sắp xếp tài liệu (nguồn: INBOX.md `[Sat Nov 28 19:51:11 +07 2026]`, xác nhận `[Sat Nov 28 19:54:35 +07 2026]`) — T901 hoàn thành theo xác nhận của người dùng
  - [x] Bước 1a: Liệt kê tất cả file có tên kết thúc bằng `:Zone.Identifier` trong dự án (tìm thấy 9 file)
  - [x] Bước 1b: CHỜ người dùng xác nhận rồi mới xoá đúng 9 file `:Zone.Identifier` đã liệt kê (không xoá gì khác)
  - [x] Bước 1c: Chạy lại `find` để chứng minh còn 0 file `:Zone.Identifier` (`COUNT=0`)
  - [x] Bước 2a: Tạo `reports/` và `docs/` nếu chưa có
  - [x] Bước 2b: Chuyển `RUN_REPORT_TEMPLATE.md` vào `reports/`
  - [x] Bước 2c: Chuyển `00_HUONG_DAN_QUY_TRINH.md` và `02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md` vào `docs/`
  - [x] Bước 2d: Chạy `ls -R` (sâu 2 cấp) cho thấy đường dẫn mới của 3 file đã chuyển
  - [x] Bước 3: Kiểm tra mọi tham chiếu đường dẫn trong các file `.md` vẫn đúng sau khi chuyển (đã sửa `docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md` trong `docs/00_HUONG_DAN_QUY_TRINH.md`)
  - [x] Bước 4: Cập nhật `INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` (chưa `git commit`); ghi "T901 hoàn thành theo xác nhận của người dùng"
  - Ràng buộc: Chưa làm `T00` cho đến khi người dùng gửi Task Card.
