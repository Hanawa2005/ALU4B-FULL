# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T02 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất kiểm chứng GUI `xschem` và `magic -d XR` qua WSLg (`./scripts/run_eda.sh --gui`), lưu ảnh xác nhận của người dùng (`reports/t02_xschem_gui.png`, `reports/t02_magic_gui.jpg`), viết `reports/RR_T02.md`, cập nhật `STATE.md`, `TASKS.md` (`T02 → [R]`), `CHANGELOG.md` và chuẩn bị commit `"T02: kiem chung GUI xschem va magic tren WSL2"`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T02` (gắn tag `pass-T02`), rồi chuyển sang giai đoạn P1 (`T10` trở đi)
- File đang dở: (không — `T02` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Ghi phán quyết `T01 PASS` (tag `pass-T01`) + Task Card `T02` vào `INBOX.md`, `TASKS.md`, `CHANGELOG.md`
- [x] Mở GUI `xschem` qua WSLg (`./scripts/run_eda.sh --gui`), người dùng xác nhận trực quan kèm ảnh `reports/t02_xschem_gui.png`
- [x] Mở GUI `magic -d XR` qua WSLg (`./scripts/run_eda.sh --gui`), `EXIT_CODE: 0` (L33–36) và mở lại kèm `view` để người dùng xác nhận trực quan qua `reports/t02_magic_gui.jpg`
- [x] (Bỏ qua) Dự phòng noVNC không cần dùng vì WSLg hoạt động bình thường
- [x] Ghi lệnh mở GUI chuẩn vào `STATE.md`, viết `reports/RR_T02.md`, cập nhật `TASKS.md` (`T02 → [R]`), `CHANGELOG.md`, commit `"T02: kiem chung GUI xschem va magic tren WSL2"`

## Vấn đề đang chờ quyết định
- (không — chờ phán quyết `T02` của Gemini; quy chuẩn từ `T01`: batch dùng `magic -dnull -noconsole`, ALU P1+ dùng `nfet_01v8`/`pfet_01v8`, giữ `sky130.lib.spice`)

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
Sat Nov 28 22:24:32 +07 2026
