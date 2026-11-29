# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T25 (`[R]` READY_FOR_REVIEW — chờ phán quyết PASS của Gemini)
- Bước vừa xong: Hoàn tất `T25`: tạo 2 testbench đo công suất `tb_alu4_power_crit.spice` và `tb_alu4_power_reg.spice`, chạy mô phỏng Ngspice `tt` KLU thành công, đo đầy đủ P_static=95.40 nW, P_avg,crit=19.35 µW, E_sw,avg=384.96 fJ, PDP_crit=15.91 fJ (T=40ns), P_avg,reg=26.11 µW, E_total=12.52 pJ, PDP_reg=21.48 fJ (T=480ns), vẽ biểu đồ 2×2 dạng sóng `reports/t25_power_waveform.png` (`428384` B) và viết `reports/RR_T25.md`
- Bước kế tiếp: Chờ người dùng dán phán quyết PASS của Gemini cho `T25` (gắn tag `pass-T25`) và chuyển sang giai đoạn P3 (Layout - bắt đầu từ T30 Quy ước layout cell)
- File đang dở: (không — `T25` `READY_FOR_REVIEW`)
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Bước 1: Gắn tag `pass-T24 9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2`, cập nhật `TASKS.md` (`T24 → [x]`, `T25 → [~]`), `STATE.md`
- [x] Bước 2a: Tạo testbench đo công suất kịch bản đường tới hạn `sim/tb/tb_alu4_power_crit.spice` (nguồn Vvdd 1.8V cấp riêng cho Xalu, đo P_static, P_avg_crit, E_rise, E_fall, E_sw_avg, P_peak_crit, PDP_crit, xuất waveform `tb_alu4_power_crit_wave.dat`)
- [x] Bước 2b: Tạo testbench đo công suất kịch bản 24 vector hồi quy 8 phép `sim/tb/tb_alu4_power_reg.spice` (nguồn Vvdd 1.8V cấp riêng cho Xalu, đo P_avg_reg, E_total_reg, E_per_vec, PDP_reg trên 0..480 ns)
- [x] Bước 3: Chạy cả 2 mô phỏng Ngspice batch qua `./scripts/run_eda.sh` → `logs/T25_ngspice_crit.log`, `logs/T25_ngspice_reg.log` và ghi log tổng thể vào `logs/T25_power.log`
- [x] Bước 4: Viết script `scripts/plot_t25_power.py` và xuất ảnh biểu đồ công suất/dòng điện tức thời `reports/t25_power_waveform.png` (bố cục rõ ràng, hộp thông số tránh đè sóng)
- [x] Bước 5: Viết Run Report `reports/RR_T25.md` (trích nguyên văn log, lập bảng số liệu P_static, P_avg, E_sw, PDP, kiểm tra tự nhất quán toán học)
- [x] Bước 6: Cập nhật `TASKS.md` (`T25 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git `"T25: do cong suat trung binh nang luong va PDP pre-layout"`

## Cập nhật lần cuối
Sun Nov 29 14:48:00 +07 2026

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
