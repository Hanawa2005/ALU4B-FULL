# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T30 (`[R]` READY_FOR_REVIEW — quy ước layout SKY130 & chuẩn hóa script run_drc_lvs.sh)
- Bước vừa xong: Hoàn thành toàn bộ 6 bước của Task Card T30, biên soạn `docs/layout_rules.md`, tạo script thực thi `scripts/run_drc_lvs.sh`, trích xuất PDK ra `logs/T30_tech_extract.log`, kiểm thử script ra `logs/T30_layout_rules.log`, viết `reports/RR_T30.md`, cập nhật `TASKS.md` (`T30 → [R]`) và commit Git
- Bước kế tiếp: Chờ phán quyết của Gemini cho T30 để chuyển sang T31 (layout `cell_inv` + DRC 0 + LVS match)
- File đang dở: (không)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Bước 1: Gắn tag `pass-T25 12a35cb6d3da1c87b90abf54574b5bf556f31113`, cập nhật `TASKS.md` (`T25 → [x]`, `T30 → [~]`), `STATE.md`
- [x] Bước 2: Trích xuất thông số thực từ `sky130A.tech` trong Docker container (đơn vị lưới, tên lớp Magic, quy tắc DRC tối thiểu của 9 nhóm lớp) → `logs/T30_tech_extract.log`
- [x] Bước 3: Biên soạn `docs/layout_rules.md` đầy đủ 5 mục (PDK/grid, bảng DRC cốt lõi, chuẩn hình học cell H_cell và tọa độ Y ray nguồn VDD/GND/ntap/ptap/PMOS/NMOS kèm phép cộng chứng minh, quy ước pin/port/body tap cho LVS, chuỗi lệnh DRC/LVS batch)
- [x] Bước 4: Tạo script thực thi `scripts/run_drc_lvs.sh` (chmod +x) tự động hóa kiểm tra DRC (Magic batch drc(full)) và LVS (Netgen batch với `sky130A_setup.tcl`), trả exit code 0 chỉ khi DRC=0 và Netgen match uniquely
- [x] Bước 5: Kiểm thử cú pháp `bash -n scripts/run_drc_lvs.sh` và chạy thử nghiệm (smoke/dry-run), ghi log `logs/T30_layout_rules.log`
- [x] Bước 6: Viết Run Report `reports/RR_T30.md`, cập nhật `TASKS.md` (`T30 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git `"T30: quy tac layout SKY130 va script run_drc_lvs.sh"`

## Cập nhật lần cuối
Sun Nov 29 15:10:45 +07 2026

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
