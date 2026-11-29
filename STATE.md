# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T24 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T24`: tạo testbench đo delay chuyên biệt `sim/tb/tb_alu4_delay.spice` (ADD, A=1111, B: 0000→0001→0000), mô phỏng Ngspice `tt` KLU ra `sim/pre_layout/tb_alu4_delay_wave.dat` (`1739780` B), đo đủ 10 thông số timing (tpd_r3=822.59 ps, tpd_cout=668.05 ps, tf_r3=101.39 ps, tr_r3=144.91 ps), chứng minh thứ tự lan truyền carry tăng nghiêm ngặt t(B0) < t(c1) < t(c2) < t(c3) < t(Cout) < t(Result3), vẽ ảnh waveform 2 khung phóng đại `reports/t24_critical_path_waveform.png` (`511816` B) và viết `reports/RR_T24.md`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T24` (gắn tag `pass-T24`) và phát hành Task Card `T25` ([ADV] Power trung bình + PDP) hoặc chuyển sang P3 layout
- File đang dở: (không — `T24` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Bước 1: Gắn tag `pass-T23 dcc5a5c7e445752038a26bf221ec1d3749297b15`, cập nhật `TASKS.md` (`T23 → [x]`, `T24 → [~]`), `STATE.md`
- [x] Bước 2: Tạo testbench đo delay chuyên biệt `sim/tb/tb_alu4_delay.spice` cho `sim/pre_layout/top_alu4.spice` (VDD=1.8V, CL=10fF trên 5 ngõ ra, S=000, A=1111, B: 0000→0001→0000 qua PULSE trên B0, .tran 10p 60n, đầy đủ .meas tran đo logic, tpHL, tpLH, tpd, tr, tf cho Result3 và Cout, đo lan truyền carry B0→c1→c2→c3→Cout/Result3, xuất waveform `tb_alu4_delay_wave.dat`)
- [x] Bước 3: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 300`) → `logs/T24_ngspice.log` và ghi log tổng thể vào `logs/T24_delay.log`
- [x] Bước 4: Viết `scripts/plot_t24_delay.py` và chạy xuất ảnh waveform phóng đại `reports/t24_critical_path_waveform.png` (2 khung: 19.8..22.5 ns và 39.8..42.5 ns, chú thích các giá trị delay đo được, đường ngưỡng 0.9 V)
- [x] Bước 5: Viết Run Report `reports/RR_T24.md` đầy đủ số liệu đo từ log thật, bảng delay, bảng kiểm chứng chuỗi carry tăng nghiêm ngặt t(B0) < t(c1) < t(c2) < t(c3) < t(Cout) và < t(Result3)
- [x] Bước 6: Cập nhật `TASKS.md` (`T24 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git `"T24: do delay pre-layout va chung minh critical path carry 0->3"`

## Cập nhật lần cuối
Sun Nov 29 14:31:00 +07 2026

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
