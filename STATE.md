# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T40 (`[R]` READY_FOR_REVIEW — Xác minh chính thức DRC toàn chip `top_alu4` + xuất GDSII `layout/top/top_alu4.gds`)
- Bước vừa xong: Bước 3–5 (Chạy `./scripts/run_drc_lvs.sh top_alu4 --drc-only` và Magic batch độc lập `drc(full)` + `drc euclidean on` đạt 0 lỗi DRC, xuất sạch `layout/top/top_alu4.gds` 82166 B không offgrid/CIF, kiểm chứng `sha256sum` `top_alu4.mag` bất biến, viết `reports/RR_T40.md`, cập nhật `TASKS.md`/`STATE.md`/`CHANGELOG.md`)
- Bước kế tiếp: Chờ Gemini đánh giá `RR_T40.md` (VERDICT cho `T40`) trước khi chuyển sang `T41`
- File đang dở: Không (T40 đã READY_FOR_REVIEW)
- Lệnh đang chạy/đã chạy dở: Không

## Checklist con của task hiện tại
- [x] Bước 1: Cập nhật `INBOX.md`, gắn tag `pass-T38` trên `6e23dfa`, cập nhật `TASKS.md` (`T38 → [x]`, `T40 → [~]`), `STATE.md`
- [x] Bước 2: Ghi `sha256sum` của `layout/top/top_alu4.mag` trước kiểm tra (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`)
- [x] Bước 3: Chạy `./scripts/run_drc_lvs.sh top_alu4 --drc-only` + Magic batch `drc euclidean on` + `gds write layout/top/top_alu4.gds` → `logs/T40_drc_top.log`
- [x] Bước 4: Xác nhận `top_alu4_drc.rpt` CLEAN, `.gds` > 0 B không offgrid/CIF, `sha256sum` `.mag` bất biến, 0 `.ext`
- [x] Bước 5: Viết `reports/RR_T40.md`, cập nhật `TASKS.md` (`T40 → [R]`), `STATE.md`, `CHANGELOG.md`, commit sạch

## Cập nhật lần cuối
Tue Dec  1 18:50:38 +07 2026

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
Sun Nov 29 13:52:17 +07 2026
