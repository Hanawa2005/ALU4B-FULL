# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T10 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `schematic/cell/cell_inv.sch`, `schematic/cell/cell_inv.sym`, xuất `sim/pre_layout/cell_inv.spice`, chạy Ngspice (`vout_low=1.21543e-06 V`, `vout_high=1.80000e+00 V`, `tphl=77.3389 ps`, `tplh=89.8878 ps`), vẽ `reports/t10_inv_waveform.png`, viết `reports/RR_T10.md`, cập nhật `TASKS.md` (`T10 → [R]`) & `CHANGELOG.md` và chuẩn bị commit `T10`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T10` (gắn tag `pass-T10`) và phát hành Task Card `T11`
- File đang dở: (không — `T10` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi Task Card `T10` vào `INBOX.md` (`[Sat Nov 28 22:46:24 +07 2026]`) và tách checklist `TASKS.md`
- [x] Tạo `schematic/cell/cell_inv.sch` (transistor `pfet_01v8` W=0.84/L=0.15, `nfet_01v8` W=0.42/L=0.15, 4 chân `A`, `Y`, `VDD`, `GND`)
- [x] Tạo `schematic/cell/cell_inv.sym` (`type=subcircuit`, 4 chân `A`, `Y`, `VDD`, `GND`)
- [x] Xuất `sim/pre_layout/cell_inv.spice` từ Xschem và kiểm tra `.subckt cell_inv` / `.ends` không bị comment `**`
- [x] Tạo `sim/tb/tb_inv.spice` và chạy Ngspice (`tt`, `CL=10 fF`, `.meas`, `wrdata sim/pre_layout/tb_inv_wave.dat`)
- [x] Vẽ `reports/t10_inv_waveform.png` bằng Python (`matplotlib`) trong container
- [x] Viết `reports/RR_T10.md`, cập nhật `TASKS.md` (`T10 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T10: schematic symbol cell_inv va mo phong transient"`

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
- Lệnh mở magic (GUI): `./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <file.mag>'` *(bấm phím `v` hoặc gõ `view` trong `tkcon` để zoom vừa cell)*
- Lệnh mở magic (non-GUI / batch): `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <script.tcl> < /dev/null'`
- Lệnh chạy ngspice: `./scripts/run_eda.sh 'ngspice -b -o <log> <tb>'`

## Cập nhật lần cuối
Sat Nov 28 22:51:26 +07 2026
