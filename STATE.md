# STATE.md – TRẠNG THÁI HIỆN TẠI (cập nhật trước/sau mỗi bước)

## RESUME HERE
- Task hiện tại: T00 (đang hoàn tất bước cấu hình Git mức repo & commit `"T00: kiểm tra môi trường"`; chưa làm `T02`)
- Bước vừa xong: Ghi nguyên văn thông tin Git do người dùng cung cấp vào `INBOX.md` (`Sat Nov 28 20:30:33 +07 2026`)
- Bước kế tiếp: Đặt `git config user.name` & `user.email` (mức repo, `timeout 30`), kiểm tra lại, stage và commit `"T00: kiểm tra môi trường"`, ghi `git log -n 1 --stat` vào `reports/RR_T00.md`
- File đang dở: `logs/T00_env_check.log`, `reports/RR_T00.md`
- Lệnh đang chạy/đã chạy dở: Sắp chạy `git config`, `git add`, `git commit`, `git log -n 1 --stat`

## Checklist con của task hiện tại
- [x] Ghi Task Card `T00 (Bản Docker iic-osic-tools)` vào `INBOX.md` và cập nhật `TASKS.md`
- [x] Khóa Docker image cục bộ & kiểm tra Entrypoint/Cmd/Env bằng `docker image inspect`
- [x] Tạo wrapper `scripts/run_eda.sh` khóa Image ID/Digest, mount `/foss/designs`, thiết lập `PDK=sky130A`, UID/GID đồng bộ
- [x] Kiểm tra trong container qua `scripts/run_eda.sh`: env/mount, 4 công cụ, `magic` không GUI (`xvfb-run -a`), 4 file `sky130A`, 3 corner `tt`/`ss`/`ff`
- [x] Kiểm tra điều kiện tiền đề GUI trên host WSL2 (`DISPLAY`, `/tmp/.X11-unix`, `/mnt/wslg`)
- [x] Chuẩn hóa 9 thư mục dự án (`AGENTS.md` mục 6) + 14 `.gitkeep` + ghi cây thư mục vào log
- [x] Cập nhật `STATE.md`, `reports/env_check.md`, `reports/RR_T00.md`, `TASKS.md` (`[R]` + thêm `T02`), `CHANGELOG.md`
- [x] Chạy `git init` và kiểm tra `git config user.name`/`user.email` → thiếu cả 2, **DỪNG trước `git commit`** chờ người dùng cung cấp

## Vấn đề đang chờ quyết định
- Thiếu `git config user.name` và `git config user.email` (EXIT_CODE 1): chờ người dùng cung cấp để cấu hình mức repo (không `--global`) và commit `"T00: kiểm tra môi trường"`.

## Công cụ & đường dẫn môi trường (điền ở T00)
- Docker Image đã khóa (`scripts/run_eda.sh`): `hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85` (`Image ID` = `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`, `IIC_OSIC_TOOLS_VERSION=2026.04`; bỏ qua hoàn toàn `~/.ciel` trên host)
- Wrapper: `./scripts/run_eda.sh` (mount `$PROJ_ROOT:/foss/designs`, `--user $(id -u):$(id -g)`)
- xschem: `/foss/tools/bin/xschem` (`XSCHEM V3.4.8RC`)
- ngspice: `/foss/tools/bin/ngspice` (`ngspice-46`)
- magic: `/foss/tools/bin/magic` (`Magic 8.3 revision 636`)
- netgen: `/foss/tools/bin/netgen` (`Netgen 1.5.318 compiled on Thu Apr 16 09:02:45 PM CEST 2026`)
- PDK_ROOT: `/foss/pdks` (trong container)   PDK: `sky130A` (`PDKPATH=/foss/pdks/sky130A`)
- 4 file `sky130A` trong container: `/foss/pdks/sky130A/libs.tech/xschem/xschemrc` (`32534` B), `.../magic/sky130A.magicrc` (`2494` B), `.../netgen/sky130A_setup.tcl` (`19891` B), `.../ngspice/sky130.lib.spice` (`16541` B, corner `tt`/`ff`/`ss`)
- Tiền đề WSLg (host WSL2): `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`, `WSL_DISTRO_NAME=Ubuntu`, `XDG_RUNTIME_DIR=/run/user/1000/`, `/tmp/.X11-unix/X0` và `/mnt/wslg` tồn tại
- Lệnh mở magic (non-GUI): `./scripts/run_eda.sh 'xvfb-run -a magic -d NULL -noconsole'`   Lệnh chạy ngspice: `./scripts/run_eda.sh 'ngspice ...'`

## Cập nhật lần cuối
Sat Nov 28 20:22:36 +07 2026 
