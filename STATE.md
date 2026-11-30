# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T36 (`[R]` READY_FOR_REVIEW — layout phân cấp cell_fa trong Magic, DRC 0 + Netgen LVS match)
- Bước vừa xong: Bước 6 (Viết `reports/RR_T36.md`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md` và commit Git sạch)
- Bước kế tiếp: Chờ Gemini review T36, chuẩn bị T37 (layout `slice_alu1b` + DRC + LVS)
- File đang dở: không
- Lệnh đang chạy/đã chạy dở: không

## Checklist con của task hiện tại
- [x] Bước 1: Gắn tag `pass-T35 8f812dbb86994d408364caeae77f2cf46db13f8e`, cập nhật `INBOX.md`, `TASKS.md` (`T35 → [x]`, `T36 → [~]`), `STATE.md`
- [x] Bước 2: Đọc `verification/lvs/cell_fa_sch.spice` xác nhận sơ đồ kết nối 5 subcell (Xxor1: p=A⊕B, Xxor2: Sum=p⊕Cin, Xnand1: n1=NAND(A,B), Xnand2: n2=NAND(p,Cin), Xnand3: Cout=NAND(n1,n2)); phân tích floorplan abutment (1 hàng 33.000 × 3.600 µm: Xxor1 | Xnand1 | Xxor2 | Xnand2 | Xnand3), xác định tọa độ port của các subcell và hoạch định các track metal3/metal2/via2
- [x] Bước 3: Xây dựng script Tcl `scripts/gen_cell_fa.tcl` sinh layout phân cấp `layout/cell/cell_fa.mag` (đặt 5 subcell, đi dây liên kết 6 net A, B, Cin, p, n1, n2 trên metal3 + via2 + metal2, gán nhãn 7 port A, B, Cin, Sum, Cout, VDD, GND) và tạo `scripts/run_t36.sh`
- [x] Bước 4: Chạy `./scripts/run_drc_lvs.sh cell_fa` kiểm tra DRC 0 lỗi (drc(full)), Netgen LVS `Circuits match uniquely.` (khớp 2× cell_xor2 + 3× cell_nand2 = 44 MOSFET, 0 property error, đủ 7 pin tương đương) → `logs/T36_cell_fa.log`
- [x] Bước 5: Viết `scripts/plot_layout_cell_fa.py` xuất ảnh trực quan layout `reports/t36_cell_fa_layout.png` thể hiện rõ 5 subcell, mạng dây metal3/via2 phân màu rõ từng net và tọa độ 7 port (không chồng nhãn)
- [x] Bước 6: Viết `reports/RR_T36.md` (kèm bảng tọa độ & lớp của 7 pin để tái dùng ở T37), cập nhật `TASKS.md` (`T36 → [R]`), `STATE.md`, `CHANGELOG.md` và commit Git sạch

## Cập nhật lần cuối
Mon Nov 30 08:05:00 +07 2026
Sun Nov 29 18:34:00 +07 2026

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
