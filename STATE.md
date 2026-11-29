# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T22 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T22`: tạo testbench `tb_alu4_shift.spice` (10 vector: 5 SHL + 5 SHR thường & biên, CL=10 fF trên 5 ngõ ra, giữ 20 ns/vector = 200 ns), mô phỏng Ngspice `tt` KLU ra `tb_alu4_shift_wave.dat` (`2083806` B), chạy `verify_t22_shift.py` xác minh 10/10 vector (50/50 bit) khớp 100% kỳ vọng toán học, chứng minh bit mới điền 0 (R0=0 mọi SHL, R3=0 mọi SHR) và Cout = 0 trên 10/10 vector, viết `reports/RR_T22.md`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T22` (gắn tag `pass-T22`) và phát hành Task Card `T23` (Hồi quy đủ 8 phép ALU)
- File đang dở: (không — `T22` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Bước 1: Tạo testbench `sim/tb/tb_alu4_shift.spice` gọi `sim/pre_layout/top_alu4.spice`, nạp `sky130.lib.spice tt`, đặt tụ tải `CL = 10 fF` tại 5 ngõ ra `Result0..Result3, Cout`, cấp nguồn `VDD = 1.8 V`, ngõ vào PWL `tr = tf = 100 ps`, giữ 20 ns/vector (10 vector: 5 SHL + 5 SHR = 200 ns), đo 50 điện áp ngõ ra tại cuối khoảng giữ (AT=19n..199n) và xuất waveform `tb_alu4_shift_wave.dat`
- [x] Bước 2: Chạy Ngspice batch qua `./scripts/run_eda.sh` (`timeout 300`) → `logs/T22_ngspice.log`
- [x] Bước 3: Viết script `scripts/verify_t22_shift.py` tính độc lập 4-bit, kiểm tra khớp 100% (10/10 vector, 50/50 bit, < 0.1 V → 0, > 1.7 V → 1), kiểm chứng bit mới điền 0 (R0=0 mọi SHL, R3=0 mọi SHR) và Cout < 0.1 V trên toàn bộ 10 vector
- [x] Bước 4: Gắn `pass-T21` (đã gắn tag), viết `reports/RR_T22.md`, cập nhật `TASKS.md` (`T21 → [x]`, `T22 → [R]`), `STATE.md`, `CHANGELOG.md` và commit `"T22: testbench va mo phong pre-layout SHL SHR cho top_alu4"`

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
Sun Nov 29 13:41:11 +07 2026
