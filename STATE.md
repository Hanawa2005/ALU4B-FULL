# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T14 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T14`: tạo `cell_xor2.sch` (4× `cell/cell_nand2.sym` = 16 MOSFET) & `cell_xor2.sym`, xuất `sim/pre_layout/cell_xor2.spice` (`1161` B) & `verification/lvs/cell_xor2_sch.spice` (`749` B), mô phỏng Ngspice `tt` (`y_00=4.86521e-06 V`, `y_01=1.80000e+00 V`, `y_11=5.14466e-06 V`, `y_10=1.80000e+00 V`, `y_00_back=4.86533e-06 V`, `tplh=146.243 ps`, `tphl=218.083 ps`, `tb_xor2_wave.dat` `652145` B), viết `reports/RR_T14.md`, cập nhật docs & chuẩn bị commit `T14`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T14` (gắn tag `pass-T14`) và phát hành Task Card `T15` (`cell_mux2`)
- File đang dở: (không — `T14` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi `T13 PASS` (tag `pass-T13`) + Task Card `T14` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Tạo `schematic/cell/cell_xor2.sch` (4× `cell/cell_nand2.sym`: `n1=NAND(A,B)`, `n2=NAND(A,n1)`, `n3=NAND(B,n1)`, `Y=NAND(n2,n3)`, 5 chân `A, B, Y, VDD, GND`)
- [x] Tạo `schematic/cell/cell_xor2.sym` (`type=subcircuit`, 5 chân `A, B, Y, VDD, GND`)
- [x] Xuất 2 netlist chuẩn (`sim/pre_layout/cell_xor2.spice` `top_is_subckt=1`, `verification/lvs/cell_xor2_sch.spice` `lvs_netlist=1`)
- [x] Tạo `sim/tb/tb_xor2.spice` (`00→01→11→10→00`, `20 ns`/vector, `CL=10 fF`) và chạy Ngspice `tt` → `logs/T14_ngspice.log`
- [x] Viết `reports/RR_T14.md`, cập nhật `TASKS.md` (`T14 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T14: schematic symbol cell_xor2 va mo phong bang chan tri"`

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
Sat Nov 28 23:42:34 +07 2026
