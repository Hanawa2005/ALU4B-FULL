# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T38 (`[R]` READY_FOR_REVIEW — layout phân cấp `top_alu4` ghép 4× `slice_alu1b` + 6 leaf cell = 488 MOSFET, 18 pins)
- Bước vừa xong: Bước 4–6 (Chạy `./scripts/run_drc_lvs.sh top_alu4` đạt DRC 0 lỗi `drc(full)` & LVS `Circuits match uniquely.`, xuất `reports/t38_top_alu4_layout.png`, viết `reports/RR_T38.md`, dọn sạch `.ext`, cập nhật `TASKS.md`/`STATE.md`/`CHANGELOG.md`)
- Bước kế tiếp: Chờ Gemini đánh giá `RR_T38.md` (VERDICT cho `T38`) trước khi thực hiện T40/T41
- File đang dở: Không (T38 đã READY_FOR_REVIEW)
- Lệnh đang chạy/đã chạy dở: Không

## Checklist con của task hiện tại
- [x] Bước 1: Cập nhật `INBOX.md`, gắn tag `pass-T903` trên `25e567c`, cập nhật `TASKS.md` (`T903 → [x]`, `T38 → [~]`), `STATE.md`
- [x] Bước 2: Đọc `verification/lvs/top_alu4_sch.spice`, kiểm tra quy tắc `via4`/`met5` (nếu dùng) và thiết kế floorplan 4 slice + 1 hàng top
- [x] Bước 3: Xây dựng `scripts/build_top_alu4.py` / `scripts/gen_top_alu4.tcl` và sinh `layout/top/top_alu4.mag`
- [x] Bước 4: Chạy thử `./scripts/run_drc_lvs.sh top_alu4` kiểm chứng DRC & LVS sẵn sàng cho T40/T41 → `logs/T38_top_alu4.log`, dọn `.ext`
- [x] Bước 5: Viết `scripts/plot_layout_top_alu4.py` gọi `scripts/plot_common.py` xuất `reports/t38_top_alu4_layout.png`
- [x] Bước 6: Viết `reports/RR_T38.md`, cập nhật `TASKS.md` (`T38 → [R]`), `STATE.md`, `CHANGELOG.md`, commit sạch

## Cập nhật lần cuối
Tue Dec  1 18:44:00 +07 2026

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
