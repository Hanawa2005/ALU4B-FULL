# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T16 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T16`: tạo `cell_fa.sch` (`2× cell_xor2 + 3× cell_nand2` = 44 MOSFET) & `cell_fa.sym` (7 chân), xuất `sim/pre_layout/cell_fa.spice` (`1609` B) & `verification/lvs/cell_fa_sch.spice` (`1197` B), mô phỏng Ngspice `tt` đủ 8 tổ hợp `Sum` & `Cout` khớp 100% (`1.80000e+00 V` khi 1, `≤ 4.86618e-06 V` khi 0; `t_cin_cout_lh=146.711 ps`, `t_cin_sum_lh=146.244 ps`, `t_cin_sum_hl=217.539 ps`; `tb_fa_wave.dat` `1556947` B), viết `reports/RR_T16.md`, cập nhật docs & chuẩn bị commit `T16`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T16` (gắn tag `pass-T16`) và phát hành Task Card `T17` (`slice_alu1b`)
- File đang dở: (không — `T16` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi `T15 PASS` (tag `pass-T15`) + Task Card `T16` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Tạo `schematic/cell/cell_fa.sch` (`2× cell_xor2 + 3× cell_nand2` = 44 MOSFET, nối dây vật lý `VDD`/`GND`, 7 chân `A, B, Cin, Sum, Cout, VDD, GND`)
- [x] Tạo `schematic/cell/cell_fa.sym` (`type=subcircuit`, 7 chân `A, B, Cin, Sum, Cout, VDD, GND`)
- [x] Xuất 2 netlist chuẩn (`sim/pre_layout/cell_fa.spice` `top_is_subckt=1`, `verification/lvs/cell_fa_sch.spice` `lvs_netlist=1`)
- [x] Tạo `sim/tb/tb_fa.spice` (8 tổ hợp `000..111`, `CL=10 fF` tại `Sum` & `Cout`) và chạy Ngspice `tt` → `logs/T16_ngspice.log`
- [x] Viết `reports/RR_T16.md`, cập nhật `TASKS.md` (`T16 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T16: schematic symbol cell_fa va mo phong 8 to hop"`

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
Sun Nov 29 12:43:25 +07 2026
