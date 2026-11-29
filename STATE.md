# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T31 (`[R]` READY_FOR_REVIEW — layout leaf cell `cell_inv` trong Magic, DRC 0 + Netgen LVS match)
- Bước vừa xong: Bước 6 (chạy DRC 0 lỗi, LVS Circuits match uniquely, xuất `reports/t31_cell_inv_layout.png`, viết `reports/RR_T31.md`, sẵn sàng commit)
- Bước kế tiếp: Chờ Gemini đánh giá và phán quyết PASS cho T31, nhận Task Card T32
- File đang dở: không
- Lệnh đang chạy/đã chạy dở: (không)

## Checklist con của task hiện tại
- [x] Bước 1: Gắn tag `pass-T30 3c15e1dd8135c7589e9255c132fdfa9ac086ee81`, cập nhật `INBOX.md`, `TASKS.md` (`T30 → [x]`, `T31 → [~]`), `STATE.md`
- [x] Bước 2: Tối ưu `scripts/run_drc_lvs.sh` bổ sung dọn dẹp file `.ext` sau khi extract để workspace luôn sạch
- [x] Bước 3: Tạo script `scripts/gen_cell_inv.tcl` sinh layout `layout/cell/cell_inv.mag` chuẩn $H_{cell} = 3.600\ \mu\text{m}$, ray GND/VDD ngang $0.48\ \mu\text{m}$, N-well, NMOS ($W=0.42, L=0.15$), PMOS ($W=0.84, L=0.15$), P-tap/N-tap đạt `licon.7`, 4 port `A, Y, VDD, GND` trên `metal1`
- [x] Bước 4: Chạy `./scripts/run_drc_lvs.sh cell_inv` kiểm tra DRC 0 lỗi và Netgen LVS `Circuits match uniquely.` → `logs/T31_cell_inv.log`
- [x] Bước 5: Tạo ảnh visual layout `reports/t31_cell_inv_layout.png` thể hiện rõ các lớp và pin kèm kích thước
- [x] Bước 6: Viết `reports/RR_T31.md`, cập nhật `TASKS.md` (`T31 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git sạch (không commit file .ext tạm)

## Cập nhật lần cuối
Sun Nov 29 17:35:30 +07 2026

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
