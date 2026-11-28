# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T01 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn thành Smoke test thông luồng headless (Xschem `smoke_xschem.spice` `477` B → Ngspice `EXIT_CODE: 0` với `SPICE_SCRIPTS`, `vout_low=1.21631e-06 V`, `vout_high=1.80000 V`, `tphl=79.3875 ps`, `tplh=92.2853 ps` → Magic `-dnull -noconsole` DRC `Total DRC errors found: 3` & extract `313` B → Netgen LVS `Final result: Circuits match uniquely.`); viết `reports/RR_T01.md`, cập nhật `TASKS.md` (`T01 → [R]`), `CHANGELOG.md` và chuẩn bị commit `"T01: smoke test luong Xschem-Ngspice-Magic-Netgen"`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T01` (gắn tag `pass-T01`), rồi chuyển sang `T02` hoặc task tiếp theo
- File đang dở: (không — `T01` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi phán quyết `T00 PASS` (tag `pass-T00`) + Task Card `T01` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Đồng bộ sai lệch nhỏ ở `reports/env_check.md` §5 (commit `acf8072`)
- [x] Smoke test Xschem headless → `sim/tb/smoke_xschem.spice` (xác nhận cú pháp `nfet_01v8`/`pfet_01v8` và đơn vị W/L µm)
- [x] Smoke test Ngspice (`sim/tb/smoke_inv_tb.spice`, corner `tt`) → `logs/T01_ngspice.log` (`vout_low`, `vout_high`, `tphl`, `tplh`)
- [x] Smoke test Magic headless (`-dnull -noconsole`) → `drc count` (`3`) + `verification/lvs/smoke_magic_ext.spice`
- [x] Smoke test Netgen batch LVS → `verification/lvs/smoke_lvs.out` (`Circuits match uniquely`)
- [x] Viết `reports/RR_T01.md`, cập nhật `TASKS.md` (`T01 → [R]`), `STATE.md`, `CHANGELOG.md`, commit `"T01: smoke test luong Xschem-Ngspice-Magic-Netgen"`

## Vấn đề đang chờ quyết định
- (không — chờ phán quyết `T01` của Gemini; có 3 điểm kỹ thuật ghi tại `reports/RR_T01.md` §7)

## Công cụ & đường dẫn môi trường (điền ở T00)
- Docker Image đã khóa (`scripts/run_eda.sh`): `hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85` (`Image ID` = `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`, `IIC_OSIC_TOOLS_VERSION=2026.04`; bỏ qua hoàn toàn `~/.ciel` trên host)
- Wrapper: `./scripts/run_eda.sh` (mount `$PROJ_ROOT:/foss/designs`, `--user $(id -u):$(id -g)`, `SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice`)
- xschem: `/foss/tools/bin/xschem` (`XSCHEM V3.4.8RC`)
- ngspice: `/foss/tools/bin/ngspice` (`ngspice-46`)
- magic: `/foss/tools/bin/magic` (`Magic 8.3 revision 636`)
- netgen: `/foss/tools/bin/netgen` (`Netgen 1.5.318 compiled on Thu Apr 16 09:02:45 PM CEST 2026`)
- PDK_ROOT: `/foss/pdks` (trong container)   PDK: `sky130A` (`PDKPATH=/foss/pdks/sky130A`)
- 4 file `sky130A` trong container: `/foss/pdks/sky130A/libs.tech/xschem/xschemrc` (`32534` B), `.../magic/sky130A.magicrc` (`2494` B), `.../netgen/sky130A_setup.tcl` (`19891` B), `.../ngspice/sky130.lib.spice` (`16541` B, corner `tt`/`ff`/`ss`)
- Tiền đề WSLg (host WSL2): `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`, `WSL_DISTRO_NAME=Ubuntu`, `XDG_RUNTIME_DIR=/run/user/1000/`, `/tmp/.X11-unix/X0` và `/mnt/wslg` tồn tại
- Lệnh mở magic (non-GUI): `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <script.tcl> < /dev/null'` (nhanh, tránh deadlock của `-d NULL` + `xvfb-run` khi `drc catchup`)   Lệnh chạy ngspice: `./scripts/run_eda.sh 'ngspice -b -o <log> <tb>'`

## Cập nhật lần cuối
Sat Nov 28 21:28:43 +07 2026
