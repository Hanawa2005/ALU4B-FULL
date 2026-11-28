# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T11 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T11`: chuẩn hóa 2 đường xuất netlist (`set top_is_subckt 1` → `sim/pre_layout/cell_inv.spice` đủ `ad/as/pd/ps/nrd/nrs`, `set lvs_netlist 1` → `verification/lvs/cell_inv_sch.spice`), kiểm chứng phân cấp `sim/tb/tb_inv_hier.sch` → `sim/pre_layout/tb_inv_hier_check.spice`, đo đủ `vout_low=1.21631e-06 V`, `vout_high=1.80000e+00 V`, `tphl=79.3875 ps`, `tplh=92.2868 ps`, `tpd=85.8372 ps`, `tr=145.768 ps`, `tf=99.6689 ps`, viết `reports/RR_T11.md`, cập nhật docs & chuẩn bị commit `T11`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T11` (gắn tag `pass-T11`) và phát hành Task Card `T12` (`cell_nand2`)
- File đang dở: (không — `T11` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi `T10 PASS` (tag `pass-T10`) + Task Card `T11` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Grep `xschem.tcl` tìm biến `top_subckt`/`spice_top_subckt`/`lvs_netlist` và xuất 2 netlist (`sim/pre_layout/cell_inv.spice` đủ `ad/as/pd/ps/nrd/nrs`, `verification/lvs/cell_inv_sch.spice` `lvs_netlist=1`)
- [x] Tạo `sim/tb/tb_inv_hier.sch` kiểm chứng `cell_inv.sym` phân cấp → `sim/pre_layout/tb_inv_hier_check.spice`
- [x] Cập nhật `sim/tb/tb_inv.spice` & chạy Ngspice `tt` đo chân trị + `tphl`, `tplh`, `tpd`, `tr`, `tf` → `logs/T11_ngspice.log`
- [x] Ghi chuẩn xuất netlist vào `STATE.md`, viết `reports/RR_T11.md`, cập nhật `TASKS.md` (`T11 → [R]`), `CHANGELOG.md`, commit `"T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS"`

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
Sat Nov 28 23:17:06 +07 2026
