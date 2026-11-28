# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T13 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T13`: tạo `cell_nor2.sch` & `cell_nor2.sym`, xuất `sim/pre_layout/cell_nor2.spice` (`784` B) & `verification/lvs/cell_nor2_sch.spice` (`372` B), mô phỏng Ngspice `tt` (`y_00=y_00_back=1.80000e+00 V`, `y_01=1.21624e-06 V`, `y_10=4.93226e-06 V`, `y_11=1.94174e-09 V`, `tphl=81.6695 ps`, `tplh=163.179 ps`, `tb_nor2_wave.dat` `652145` B), viết `reports/RR_T13.md`, cập nhật docs & chuẩn bị commit `T13`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T13` (gắn tag `pass-T13`) và phát hành Task Card `T14` (`cell_xor2`)
- File đang dở: (không — `T13` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi `T12 PASS` (tag `pass-T12`) + Task Card `T13` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Tạo `schematic/cell/cell_nor2.sch` (4 transistor: 2 PMOS nối tiếp `W=0.84/L=0.15`, 2 NMOS song song `W=0.42/L=0.15`, 5 chân `A, B, Y, VDD, GND`)
- [x] Tạo `schematic/cell/cell_nor2.sym` (`type=subcircuit`, 5 chân `A, B, Y, VDD, GND`)
- [x] Xuất 2 netlist chuẩn (`sim/pre_layout/cell_nor2.spice` `top_is_subckt=1`, `verification/lvs/cell_nor2_sch.spice` `lvs_netlist=1`)
- [x] Tạo `sim/tb/tb_nor2.spice` (`00→01→00→10→11`, `20 ns`/vector, `CL=10 fF`) và chạy Ngspice `tt` → `logs/T13_ngspice.log`
- [x] Viết `reports/RR_T13.md`, cập nhật `TASKS.md` (`T13 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T13: schematic symbol cell_nor2 va mo phong bang chan tri"`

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
Sat Nov 28 23:34:45 +07 2026
