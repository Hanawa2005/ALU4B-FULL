# RUN REPORT – RR_T02

- Task ID: T02
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): `Sat Nov 28 22:05:28 +07 2026` – `Sat Nov 28 22:25:48 +07 2026`
- Commit git: `74c6549d6db667b29adb0b0a51ecf98f029ffbe0` (`"T02: kiem chung GUI xschem va magic tren WSL2"`, `11 files changed, 342 insertions(+), 30 deletions(-)`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T01 | PASS`, gắn `git tag pass-T01 d6786e50462db3c51d02e3cdd5c099d87ae60bee`, ghi nguyên văn Task Card `T02` vào `INBOX.md`, cập nhật `TASKS.md` (`T01 → [x]`, `T02 → [~]`), `STATE.md` và `CHANGELOG.md`.
2. Kiểm tra lần 1 mở GUI `xschem` (`logs/T02_gui_check.log` L3–25):
   - Lệnh `timeout 60 ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch'` gặp `EXIT_CODE: 1`: `mkdir: cannot create directory '/run/user/1000/': Permission denied`.
   - Kiểm tra `/dockerstartup` và `/headless/.bashrc` (`L9–25`) phát hiện `.bashrc` L104–111 tự tạo `/tmp/runtime-default` nếu `XDG_RUNTIME_DIR` chưa đặt. Đã bỏ truyền `-e XDG_RUNTIME_DIR` và `-e WAYLAND_DISPLAY` khỏi nhánh `--gui` trong `scripts/run_eda.sh` (giữ `DISPLAY=:0`, `/tmp/.X11-unix`, `/mnt/wslg`).
3. Kiểm chứng GUI **Xschem** qua WSLg (`logs/T02_gui_check.log` L27–30):
   - `timeout 60 ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch'`
   - Cửa sổ Xschem mở thành công trên màn hình Windows (`reports/t02_xschem_gui.png`), hiển thị đúng 2 transistor (`Mp pfet_01v8 0.84/0.15`, `Mn nfet_01v8 0.42/0.15`) và 4 chân (`VDD`, `in`, `out`, `VSS`), menu `SKY130`, thao tác bình thường; do cửa sổ mở quá 60s khi người dùng xem & chụp ảnh trước khi đóng nên log ghi `EXIT_CODE: 124` (không có lỗi X11).
4. Kiểm chứng GUI **Magic (`-d XR`)** qua WSLg (`logs/T02_gui_check.log` L33–52):
   - Lượt 1: `timeout 60 ./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag'` → thoát sạch trong 37s với `EXIT_CODE: 0`, không lỗi stdout/stderr. Do khung nhìn mặc định nằm ngoài vùng cell (`(+69.88 -5.77)`), vùng vẽ ban đầu đen.
   - Lượt 2 (kèm lệnh `view` zoom thẳng vào cell): `timeout 120 ./scripts/run_eda.sh --gui 'cat << "EOF" > /tmp/open_inv.tcl ... view ... EOF; magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /tmp/open_inv.tcl'` → mở đầy đủ layout màu của `sky130_fd_sc_hd__inv_1` (`reports/t02_magic_gui.jpg`, thấy rõ `VPWR`, `VGND`, `A`, `Y`, `nwell`, `pdiff`, `ndiff`, `polysilicon`, `met1`, `✓ DRC` và `tkcon 2.3 Main`); người dùng đóng cửa sổ sau > 120s (`EXIT_CODE: 124` trên lệnh timeout, không lỗi X11).
5. Người dùng xác nhận bằng text `"Tất cả điều ổn rồi"` (`INBOX.md`), không cần bật phương án dự phòng noVNC.
6. Lưu 2 ảnh màn hình vào `reports/t02_xschem_gui.png` và `reports/t02_magic_gui.jpg`, ghi lệnh mở GUI chuẩn vào `STATE.md`, viết `reports/RR_T02.md`, cập nhật `TASKS.md` (`T02 → [R]`), `CHANGELOG.md` và commit `"T02: kiem chung GUI xschem va magic tren WSL2"`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T02_gui_check.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t02_xschem_gui.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t02_magic_gui.jpg` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T02.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/scripts/run_eda.sh` (bỏ truyền `XDG_RUNTIME_DIR`/`WAYLAND_DISPLAY` trong `--gui`) |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md`, `STATE.md`, `TASKS.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
```text
--- logs/T02_gui_check.log (L27–52) ---
CMD: timeout 60 ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch'
TIME: Sat Nov 28 22:06:45 +07 2026
EXIT_CODE: 124
--- STDOUT/STDERR ---

============================================================
CMD: timeout 60 ./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag'
TIME: Sat Nov 28 22:11:05 +07 2026
EXIT_CODE: 0
--- STDOUT/STDERR ---

============================================================
CMD: timeout 120 ./scripts/run_eda.sh --gui 'cat << "EOF" > /tmp/open_inv.tcl
load /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag
view
EOF
magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /tmp/open_inv.tcl'
TIME: Sat Nov 28 22:19:45 +07 2026
EXIT_CODE: 124
--- STDOUT/STDERR ---

--- logs/T02_gui_check.log (L76–106: git commit & git log -n 1 --stat) ---
[master 74c6549] T02: kiem chung GUI xschem va magic tren WSL2
 11 files changed, 342 insertions(+), 30 deletions(-)
commit 74c6549d6db667b29adb0b0a51ecf98f029ffbe0
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 22:25:48 2026 +0700

    T02: kiem chung GUI xschem va magic tren WSL2

 CHANGELOG.md               |   8 ++++-
 INBOX.md                   |  75 +++++++++++++++++++++++++++++++++++++++++-
 STATE.md                   |  35 ++++++++++----------
 TASKS.md                   |  12 +++++--
 logs/T01_smoke.log         |  67 +++++++++++++++++++++++++++++++++++++
 logs/T02_gui_check.log     |  56 +++++++++++++++++++++++++++++++
 reports/RR_T01.md          |  31 ++++++++++++++++--
 reports/RR_T02.md          |  80 +++++++++++++++++++++++++++++++++++++++++++++
 reports/t02_magic_gui.jpg  | Bin 0 -> 58960 bytes
 reports/t02_xschem_gui.png | Bin 0 -> 122942 bytes
 scripts/run_eda.sh         |   8 ++---
 11 files changed, 342 insertions(+), 30 deletions(-)
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| `xschem` GUI (WSLg) | Mở hiển thị đủ `Mp`, `Mn`, 4 chân (`SKY130`); `EXIT_CODE: 124` (do mở > 60s trước khi đóng) | `logs/T02_gui_check.log` (L27–30), `reports/t02_xschem_gui.png` | `timeout 60 ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch'` |
| `magic -d XR` GUI (WSLg, lượt 1) | `EXIT_CODE: 0` (đóng sau 37s, không lỗi X11) | `logs/T02_gui_check.log` (L33–36) | `timeout 60 ./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag'` |
| `magic -d XR` GUI (WSLg, lượt 2 + `view`) | Hiển thị đầy đủ layout `sky130_fd_sc_hd__inv_1` + `tkcon 2.3`; `EXIT_CODE: 124` (> 120s) | `logs/T02_gui_check.log` (L39–52), `reports/t02_magic_gui.jpg` | `timeout 120 ./scripts/run_eda.sh --gui '... magic -d XR ... /tmp/open_inv.tcl'` |
| Xác nhận trực quan người dùng | `"Tất cả điều ổn rồi"` + 2 ảnh màn hình | `INBOX.md`, `reports/t02_xschem_gui.png`, `reports/t02_magic_gui.jpg` | Tương tác GUI trực tiếp |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Cả `xschem` và `magic` mở được cửa sổ GUI hoạt động bình thường qua WSLg/noVNC với `sky130A`, có xác nhận trực quan | Có (`reports/t02_xschem_gui.png`, `reports/t02_magic_gui.jpg`, `INBOX.md`) | WSLg hoạt động trực tiếp, không cần noVNC |
| `logs/T02_gui_check.log` ghi đầy đủ lệnh, exit code (`0` khi đóng bình thường), stdout/stderr, không lỗi X11/Wayland fatal | Có với lưu ý (`logs/T02_gui_check.log` L27–52) | `magic -d XR` có `EXIT_CODE: 0` (L35); `xschem` ghi `EXIT_CODE: 124` (L29) do người dùng giữ cửa sổ > 60s để xem & chụp ảnh trước khi đóng, không có lỗi X11 fatal |
| Lệnh mở GUI chuẩn ghi cố định vào `STATE.md`, `TASKS.md` (`T01 → [x]`, `T02 → [R]`), `CHANGELOG.md`, commit sạch | Có (`STATE.md`, `TASKS.md`, `CHANGELOG.md`) | Không sửa PDK, không `sudo`, không `docker pull/rm/update` |

## 6. Lỗi / cảnh báo (nguyên văn)
- Lần thử `xschem --gui` đầu tiên trước khi sửa `scripts/run_eda.sh` (`logs/T02_gui_check.log` L7):
  - `mkdir: cannot create directory ‘/run/user/1000/’: Permission denied` (đã khắc phục bằng cách không truyền `XDG_RUNTIME_DIR` host vào container).
- Các lần mở sau qua WSLg (`L27–52`): không có lỗi hay cảnh báo nào trên stdout/stderr.

## 7. Điều chưa chắc / cần hỏi
(Không tự phán quyết PASS. Phán quyết do Gemini.)

- Lưu ý minh bạch về `EXIT_CODE`: `magic -d XR` có lần đóng sạch trong 37s ghi `EXIT_CODE: 0` (`logs/T02_gui_check.log` L35); riêng `xschem` (`L29`) và lượt mở lại `magic` (`L41`) có `EXIT_CODE: 124` vì người dùng giữ cửa sổ quá ngưỡng `timeout 60`/`120` để xem và chụp ảnh màn hình (cả hai ảnh đã lưu tại `reports/t02_xschem_gui.png`, `reports/t02_magic_gui.jpg`), sau đó người dùng xác nhận `"Tất cả điều ổn rồi"` và không yêu cầu mở lại thêm.
