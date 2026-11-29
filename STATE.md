# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T18 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T18`: tạo `top_alu4.sch` (4× `slice_alu1b` + 3× `cell_inv` S đảo + gating Cout = 488 MOSFET) & `top_alu4.sym` (18 chân ngoài), xuất `sim/pre_layout/top_alu4.spice` (`5936` B) & `verification/lvs/top_alu4_sch.spice` (`4494` B), viết & chạy `scripts/count_devices.py` xác minh 488 MOSFET (244 pfet, 244 nfet) khớp 100%, viết `reports/RR_T18.md`, cập nhật docs & chuẩn bị commit `T18`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T18` (gắn tag `pass-T18`) và phát hành Task Card `T20` (P2 Testbench mức top)
- File đang dở: (không — `T18` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi `T17 PASS` (tag `pass-T17`) + Task Card `T18` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Tạo `schematic/top/top_alu4.sch` (phân cấp 100%, 4× `slice_alu1b` + 3× `cell_inv` cho S0B/S1B/S2B + gating Cout bằng 1× `cell_nor2` + 1× `cell_nand2` + 1× `cell_inv`, 18 chân: A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, VDD, GND)
- [x] Tạo `schematic/top/top_alu4.sym` (`type=subcircuit`, `format="@name @pinlist @symname"`, 18 chân khớp tên)
- [x] Xuất 2 netlist chuẩn từ Xschem: `sim/pre_layout/top_alu4.spice` (`set top_is_subckt 1`) và `verification/lvs/top_alu4_sch.spice` (`set lvs_netlist 1`), kiểm tra không có `IS MISSING` hay nút nguồn nổi
- [x] Viết script `scripts/count_devices.py`, chạy qua `run_eda.sh` kiểm đếm phân cấp đệ quy 2 netlist, xác nhận 488 MOSFET (244 pfet + 244 nfet) khớp 100%
- [x] Gắn `pass-T17` (đã xong), viết `reports/RR_T18.md`, cập nhật `TASKS.md` (`T17 → [x]`, `T18 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T18: schematic symbol top_alu4 va kiem dem thiet bi tu netlist"`

## Vấn đề đang chờ quyết định
- (không — tuân thủ quy chuẩn `DECISIONS.md` mục A, B, C; dùng `sky130.lib.spice tt`, `nfet_01v8`/`pfet_01v8`)

## Công cụ & đường dẫn môi trường (điền ở T00, bổ sung T01–T02)
- Docker Image đã khóa (`scripts/run_eda.sh`): `hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85` (`Image ID` = `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`, `IIC_OSIC_TOOLS_VERSION=2026.04`; bỏ qua hoàn toàn `~/.ciel` trên host)
- Wrapper: `./scripts/run_eda.sh` (mount `$PROJ_ROOT:/foss/designs`, `--user $(id -u):$(id -g)`, `SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice`; nhánh `--gui` dùng `DISPLAY=:0`, `/tmp/.X11-unix`, `/mnt/wslg`, không truyền `XDG_RUNTIME_DIR` host để container tự tạo `/tmp/runtime-default`)
- xschem: `/foss/tools/bin/xschem` (`XSCHEM V3.4.8RC`)
- ngspice: `/foss/tools/bin/ngspice` (`ngspice-46`)
- magic: `/foss/tools/bin/magic` (`Magic 8.3 revision 636`)
- netgen: `/foss/tools/bin/netgen` (`Netgen 1.5.318 compiled on Thu Apr 16 09:02:45 PM CEST 2026`)
- PDK_ROOT: `/foss/pdks` (trong container)   PDK: `sky130A` (`PDKPATH=/foss/pdks/sky130A`)
- 4 file `sky130A` trong container: `/foss/pdks/sky130A/libs.tech/xschem/xschemrc` (`32534` B), `.../magic/sky130A.magicrc` (`2494` B), `.../netgen/sky130A_setup.tcl` (`19891` B), `.../ngspice/sky130.lib.spice` (`16541` B, corner `tt`/`ff`/`ss`)
- Tiền đề WSLg (host WSL2): `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`, `WSL_DISTRO_NAME=Ubuntu`, `XDG_RUNTIME_DIR=/run/user/1000/`, `/tmp/.X11-unix/X0` và `/mnt/wslg` tồn tại — **đã kiểm chứng GUI hoạt động trực tiếp qua WSLg ở T02**
- Lệnh mở xschem (GUI): `./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" <file.sch>'`
- Lệnh xuất netlist Pre-layout (`.subckt` đầy đủ `ad/as/pd/ps/nrd/nrs`): `./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N <cell>.spice schematic/.../<cell>.sch'`
- Lệnh xuất netlist LVS (`lvs_netlist=1`, bỏ `ad/as/pd/ps/nrd/nrs`): `./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N <cell>_sch.spice schematic/.../<cell>.sch'`
- Lệnh mở magic (GUI): `./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <file.mag>'` *(bấm phím `v` hoặc gõ `view` trong `tkcon` để zoom vừa cell)*
- Lệnh mở magic (non-GUI / batch): `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <script.tcl> < /dev/null'`
- Lệnh chạy ngspice: `./scripts/run_eda.sh 'ngspice -b -o <log> <tb>'`

## Cập nhật lần cuối
Sun Nov 29 13:07:35 +07 2026
