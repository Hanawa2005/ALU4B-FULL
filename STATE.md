# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T70 (`[R]` READY_FOR_REVIEW — RTL kiểm chứng ngược: `alu4_rtl.v` & kiểm chứng vét cạn `2048/2048` vector bằng `iverilog`/`vvp` + Python golden model)
- Bước vừa xong: Bước 2–5 (Ghi nhận phiên bản `iverilog 14.0`, `vvp 14.0`, `verilator 5.046`, `yosys 0.64`; viết `rtl/src/alu4_rtl.v` & `rtl/tb/tb_alu4_exhaustive.v`; biên dịch `-Wall` & chạy `vvp` xuất `rtl/results/t70_rtl_exhaustive.csv`; chạy `scripts/rtl_verify_exhaustive.py` đối chiếu `2048/2048` vector = `10240/10240` bit + `13/13` biên PASS → `rtl/results/t70_summary.md`; `sha256sum` 122 file bất biến 100%; viết `reports/RR_T70.md`, cập nhật `TASKS.md`/`STATE.md`/`CHANGELOG.md`)
- Bước kế tiếp: Chờ Gemini đánh giá `RR_T70.md` (VERDICT cho `T70`) trước khi sang `T71`
- File đang dở: Không (T70 đã READY_FOR_REVIEW)
- Lệnh đang chạy/đã chạy dở: Không

## Checklist con của task hiện tại
- [x] Bước 1: Ghi `VERDICT | T53 | PASS` + Task Card T70 vào `INBOX.md`, gắn tag `pass-T53` trên `a4c57a8`, cập nhật `AGENTS.md` §6, `TASKS.md`, `STATE.md`, tạo `rtl/`
- [x] Bước 2: Ghi `sha256sum` baseline `layout/`, `schematic/`, `sim/`, `verification/` (`122` file) và kiểm tra phiên bản `iverilog`/`vvp`/`verilator`/`yosys` → `logs/T70_rtl_exhaustive.log`
- [x] Bước 3: Viết `rtl/src/alu4_rtl.v` & `rtl/tb/tb_alu4_exhaustive.v`
- [x] Bước 4: Biên dịch `iverilog -Wall`, chạy `vvp`, chạy `scripts/rtl_verify_exhaustive.py` đối chiếu `2048/2048` vector → `t70_summary.md` & `logs/T70_rtl_exhaustive.log`
- [x] Bước 5: Xác nhận `sha256sum` bất biến 100%, viết `reports/RR_T70.md`, cập nhật `TASKS.md` (`T70 → [R]`), `STATE.md`, `CHANGELOG.md`, commit sạch

## Cập nhật lần cuối
Tue Dec  1 19:55:10 +07 2026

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
