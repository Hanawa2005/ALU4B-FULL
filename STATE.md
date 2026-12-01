# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T73 (`[R]` READY_FOR_REVIEW — Đóng gói kết quả kiểm chứng ngược RTL T70–T72 phục vụ gói dữ liệu báo cáo T60)
- Bước vừa xong: Bước 3–5 (Viết & chạy `scripts/rtl_build_report_section.py` đọc động 100% dữ liệu T70–T72 → xuất `rtl/results/t73_rtl_report_data.md` [`17198` B, `EXIT_CODE: 0`] và `logs/T73_rtl_package.log`, cập nhật mô tả T60 trong `TASKS.md` nhúng `t73_rtl_report_data.md`, xác nhận `sha256sum` `162/162` file [`122` thiết kế + `40` báo cáo cũ] bất biến 100% [`SHA256_DIFF_EXIT: 0`], viết `reports/RR_T73.md`, cập nhật `TASKS.md`/`STATE.md`/`CHANGELOG.md`)
- Bước kế tiếp: Chờ Gemini đánh giá `RR_T73.md` (VERDICT cho `T73`) để hoàn tất giai đoạn RTL và chuyển sang Pha P6 (`T60` → `T61`)
- File đang dở: Không (T73 đã READY_FOR_REVIEW)
- Lệnh đang chạy/đã chạy dở: Không

## Checklist con của task hiện tại
- [x] Bước 1: Ghi `VERDICT | T72 | PASS` + Task Card T73 vào `INBOX.md`, gắn tag `pass-T72` trên `22f46e1`, cập nhật `TASKS.md` (`T72 → [x]`, `T73 → [~]`), `STATE.md`
- [x] Bước 2: Chụp `sha256sum` baseline `122` file thiết kế + `40` file báo cáo cũ (`logs/T73_sha256_before.txt`)
- [x] Bước 3: Viết & chạy `scripts/rtl_build_report_section.py` → xuất `rtl/results/t73_rtl_report_data.md` & `logs/T73_rtl_package.log`
- [x] Bước 4: Kiểm tra `sha256sum` 162 file (`122` thiết kế + `40` báo cáo cũ) bất biến 100% (`diff -u` rỗng)
- [x] Bước 5: Viết `reports/RR_T73.md`, cập nhật `TASKS.md` (`T73 → [R]`), `STATE.md`, `CHANGELOG.md`, commit sạch

## Cập nhật lần cuối
Tue Dec  1 20:19:12 +07 2026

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
