# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task vừa xong: **T918 — Tạo tài liệu ôn vấn đáp ALU 4-bit dạng DOCX** (`[R]`, READY_FOR_REVIEW).
- Bước vừa xong: `hoc_bai.docx` đã có 14 câu, hai bảng và ba hình; generator đọc số corner từ CSV, kiểm DRC/LVS; DOCX ZIP và nội dung đã xác minh. `reports/RR_T918.md` ghi nguồn và giới hạn.
- Bước kế tiếp: Người dùng mở `hoc_bai.docx` để luyện nói, đối chiếu các file chứng cứ được liệt kê trong tài liệu.
- File đang dở: Không.
- Lệnh đang chạy/đã chạy dở: Không.
- Task vừa xong: **T917 — Cho phép lệnh run_eda.sh gốc chạy trên máy hiện tại** (`[R]`, READY_FOR_REVIEW).
- Bước vừa xong: Wrapper chọn image local 2026.02 khi image khóa vắng; Xschem top và Magic cell_inv khởi động bằng đúng cú pháp `run_eda.sh --gui`; DRC `--help` đi qua wrapper. `reports/RR_T917.md` ghi bằng chứng và giới hạn.
- Bước kế tiếp: Người dùng chạy các lệnh GUI gốc trong `docs/verification_commands.md`; demo menu `/tmp` cần task riêng nếu sử dụng.
- File đang dở: Không.
- Lệnh đang chạy/đã chạy dở: Không.
- Task vừa xong: **T916 — Mở Xschem trên máy hiện tại bằng image local 2026.02** (`[R]`, READY_FOR_REVIEW).
- Bước vừa xong: Đã thêm `scripts/local_eda.sh` dùng image local 2026.02; smoke trả `/foss/tools/bin/xschem` và `inputs_ok`; thử GUI cho thấy tiến trình `xschem` chạy trong container đến lúc chủ động dừng container. `scripts/run_eda.sh` và `DECISIONS.md` không đổi.
- Bước kế tiếp: Người dùng chạy lệnh trong `docs/local_machine_setup.md` để mở Xschem từ ALU4_t.
- File đang dở: Không.
- Lệnh đang chạy/đã chạy dở: Không.
- Task hiện tại: **HOÀN TẤT TOÀN BỘ ĐỒ ÁN** (`T61 [x]` PASS bởi Gemini, tag `pass-T61` trên commit `16bdaf9`)
- Bước vừa xong: Ghi nhận `VERDICT | T61 | PASS` vào `INBOX.md`, gắn tag `pass-T61` trên `16bdaf9`, cập nhật `TASKS.md` (`T61 → [x]`), `STATE.md`, `CHANGELOG.md` — toàn bộ `P0–P6`, `[ADV] T50–T53`, `T901/T903` và `RTL T70–T73` đều đã đạt `PASS`.
- Bước kế tiếp: Không còn task tồn đọng; sản phẩm cuối sẵn sàng nộp gồm `reports/FINAL_REPORT_ALU4.md`, `reports/t60_report_data.md`, `layout/top/top_alu4.gds` (`5350.350 µm²`, `488` MOSFET, DRC=0, LVS match 5 cấp) và toàn bộ mã nguồn/log kiểm chứng.
- File đang dở: Không
- Lệnh đang chạy/đã chạy dở: Không

## Checklist con của task hiện tại
- [x] T918: đối chiếu nguồn cho tất cả chủ đề người dùng liệt kê.
- [x] T918: tạo và kiểm tra DOCX với 14 câu, hai bảng, ba hình.
- [x] T918: run report và commit.

## Cập nhật lần cuối
Thu Dec 17 23:45:04 +0700 2026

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
