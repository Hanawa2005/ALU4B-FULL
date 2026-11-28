# RUN REPORT – RR_T00

- Task ID: T00
- Trạng thái: Cần quyết định (đã đạt mọi kiểm tra Docker/PDK/WSLg/9 thư mục/`git init`; **DỪNG trước `git commit`** do thiếu `git config user.name` và `user.email`; `TASKS.md` đã chuyển `T00 → [R]` và thêm `T02`)
- Giờ bắt đầu – kết thúc (từ `date`): `Sat Nov 28 20:20:00 +07 2026` – `Sat Nov 28 20:22:36 +07 2026` (đợt 1 kiểm tra host WSL: `20:09:47` – `20:11:40`)
- Commit git: Chưa thực hiện (**DỪNG trước `git commit`** vì `git config user.name` và `git config user.email` trả về `EXIT_CODE: 1`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nguyên văn Task Card `T00 (Bản Docker iic-osic-tools)` vào `INBOX.md` (`Sat Nov 28 20:20:00 +07 2026`), cập nhật `TASKS.md` (`[~]`) và `STATE.md`.
2. Kiểm tra Docker & khóa image cục bộ (`logs/T00_env_check.log` L331–541):
   - `timeout 30 docker --version`
   - `timeout 30 docker images --digests --no-trunc hpretl/iic-osic-tools`
   - `timeout 30 docker image inspect --format 'Entrypoint={{json .Config.Entrypoint}} Cmd={{json .Config.Cmd}} Env={{json .Config.Env}}' sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`
   - `timeout 30 docker run --rm --pull=never --entrypoint /bin/bash hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85 -c 'ls -la /dockerstartup/scripts && head -n 120 /dockerstartup/scripts/ui_startup.sh'`
   - `timeout 30 docker run --rm --pull=never --entrypoint /bin/bash hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85 -c 'cat /dockerstartup/scripts/generate_container_user.sh && echo "=== .bashrc ===" && grep -nE "(PDK|PATH|STD_CELL|SPICE|KLAYOUT|QUIET)" /headless/.bashrc'`
3. Tạo wrapper `scripts/run_eda.sh` (khóa `IMAGE_REF="hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85"`, `--pull=never`, `--user "$(id -u):$(id -g)"`, mount `/foss/designs`, re-export `PDK=sky130A`, `PDK_ROOT=/foss/pdks`, `PDKPATH`, `STD_CELL_LIBRARY`, `SPICE_USERINIT_DIR`, `KLAYOUT_PATH`, có nhánh `--gui` cho `T02`) và cấp quyền `chmod +x scripts/run_eda.sh`.
4. Kiểm tra trong container qua `scripts/run_eda.sh` (`logs/T00_env_check.log` L554–720):
   - `timeout 30 ./scripts/run_eda.sh 'pwd && id && env | grep -E "^(PDK|PDK_ROOT|PDKPATH|STD_CELL_LIBRARY|SPICE_USERINIT_DIR|IIC_OSIC_TOOLS_VERSION)="'`
   - `timeout 30 ./scripts/run_eda.sh 'ls -la /foss/designs/scripts/run_eda.sh'`
   - `timeout 30 ./scripts/run_eda.sh 'which xschem ngspice magic netgen'`
   - `timeout 30 ./scripts/run_eda.sh 'xschem --version'`
   - `timeout 30 ./scripts/run_eda.sh 'netgen -batch'`
   - `timeout 30 ./scripts/run_eda.sh 'ngspice --version'`
   - `timeout 30 ./scripts/run_eda.sh 'echo "version; quit" | magic -d NULL -noconsole'`
   - `timeout 30 ./scripts/run_eda.sh 'DISPLAY= bash -c "echo \"version; quit\" | magic -d NULL -noconsole"'`
   - `timeout 30 ./scripts/run_eda.sh 'which xvfb-run && echo "version; quit" | xvfb-run -a magic -d NULL -noconsole'`
   - `timeout 30 ./scripts/run_eda.sh 'ls -la "$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc" "$PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc" "$PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'`
   - `timeout 30 ./scripts/run_eda.sh 'grep -nE "^[[:space:]]*\.lib\b" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'`
5. Kiểm tra tiền đề WSLg trên host WSL2 (`logs/T00_env_check.log` L722–756):
   - `timeout 30 env | grep -E '^(DISPLAY|WAYLAND_DISPLAY|WSL_DISTRO_NAME|XDG_RUNTIME_DIR)='`
   - `timeout 30 ls -la /tmp/.X11-unix /mnt/wslg 2>&1`
6. Chuẩn hóa 9 thư mục + 14 `.gitkeep` từ bên trong container, kiểm tra cây thư mục & `git init` (`logs/T00_env_check.log` L762–839):
   - `timeout 30 ./scripts/run_eda.sh 'mkdir -p ... && touch ...'`
   - `timeout 30 find . -maxdepth 2 -not -path "*/.git*" | sort`
   - `timeout 30 ls -la _quarantine/.gitkeep schematic/cell/.gitkeep`
   - `timeout 30 git init`
   - `timeout 30 git config user.name`
   - `timeout 30 git config user.email`
7. Cập nhật `STATE.md`, `reports/env_check.md`, `reports/RR_T00.md`, `TASKS.md` (`T00 → [R]` + thêm `T02`) và `CHANGELOG.md`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/run_eda.sh` |
| Tạo | 14 file `.gitkeep` trong `_quarantine/`, `layout/{cell,slice,top}/`, `schematic/{cell,slice,top}/`, `sim/{corners,post_layout,pre_layout,tb}/`, `verification/{drc,lvs,pex}/` |
| Khởi tạo | `/home/hanyuihanawa/VLSI/alu4/.git/` (qua `git init`) |
| Cập nhật (append) | `/home/hanyuihanawa/VLSI/alu4/logs/T00_env_check.log` |
| Cập nhật | `/home/hanyuihanawa/VLSI/alu4/reports/env_check.md` |
| Cập nhật | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T00.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
```text
--- logs/T00_env_check.log (L331–349) ---
CMD: timeout 30 docker --version
EXIT_CODE: 0
Docker version 29.1.3, build 29.1.3-0ubuntu3~24.04.2

CMD: timeout 30 docker images --digests --no-trunc hpretl/iic-osic-tools
EXIT_CODE: 0
hpretl/iic-osic-tools   latest    sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85   sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85   7 months ago    25.2GB

Entrypoint=["/dockerstartup/scripts/ui_startup.sh"] Cmd=["--wait"] Env=[...,"PDK_ROOT=/foss/pdks","DESIGNS=/foss/designs",...,"IIC_OSIC_TOOLS_VERSION=2026.04"]

--- logs/T00_env_check.log (L554–655) ---
/foss/designs
uid=1000(designer) gid=1000(designers) groups=1000(designers)
PDK=sky130A
STD_CELL_LIBRARY=sky130_fd_sc_hd
PDKPATH=/foss/pdks/sky130A
PDK_ROOT=/foss/pdks
IIC_OSIC_TOOLS_VERSION=2026.04
SPICE_USERINIT_DIR=/foss/pdks/sky130A/libs.tech/ngspice
/foss/tools/bin/xschem
/foss/tools/bin/ngspice
/foss/tools/bin/magic
/foss/tools/bin/netgen
XSCHEM V3.4.8RC
Netgen 1.5.318 compiled on Thu Apr 16 09:02:45 PM CEST 2026
** ngspice-46 : Circuit level simulation program
application-specific initialization failed: no display name and no $DISPLAY environment variable
application-specific initialization failed: couldn't connect to display ""
/usr/bin/xvfb-run
Magic 8.3 revision 636 - Compiled on Thu Apr 16 09:13:57 PM CEST 2026.
Using technology "sky130A", version 1.0.575-2-g7b70722
Version 8.3 revision 636.  Compiled on Thu Apr 16 09:13:57 PM CEST 2026.

--- logs/T00_env_check.log (L657–673, L722–756, L812–839) ---
-rw-r--r-- 1 root root  2494 Apr 16  2026 /foss/pdks/sky130A/libs.tech/magic/sky130A.magicrc
-rw-r--r-- 1 root root 19891 Apr 16  2026 /foss/pdks/sky130A/libs.tech/netgen/sky130A_setup.tcl
-rw-r--r-- 1 root root 16541 Apr 16  2026 /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice
-rw-r--r-- 1 root root 32534 Apr 16  2026 /foss/pdks/sky130A/libs.tech/xschem/xschemrc
18:.lib tt
44:.lib ff
57:.lib ss
WSL_DISTRO_NAME=Ubuntu
WAYLAND_DISPLAY=wayland-0
DISPLAY=:0
XDG_RUNTIME_DIR=/run/user/1000/
srwxrwxrwx 1 hanyuihanawa hanyuihanawa    0 Nov 28 19:41 X0
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 0 Nov 28 20:22 _quarantine/.gitkeep
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 0 Nov 28 20:22 schematic/cell/.gitkeep
Initialized empty Git repository in /home/hanyuihanawa/VLSI/alu4/.git/
CMD: timeout 30 git config user.name -> EXIT_CODE: 1
CMD: timeout 30 git config user.email -> EXIT_CODE: 1
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Docker version | `29.1.3` | `logs/T00_env_check.log` (L331–335) | `timeout 30 docker --version` |
| Image Digest / ID đã khóa | `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85` | `logs/T00_env_check.log` (L337–343) | `timeout 30 docker images --digests --no-trunc hpretl/iic-osic-tools` |
| `IIC_OSIC_TOOLS_VERSION` | `2026.04` | `logs/T00_env_check.log` (L554–565) | `timeout 30 ./scripts/run_eda.sh 'pwd && id && env \| grep ...'` |
| `xschem` | `/foss/tools/bin/xschem`, `XSCHEM V3.4.8RC` | `logs/T00_env_check.log` (L573–589) | `timeout 30 ./scripts/run_eda.sh 'xschem --version'` |
| `netgen` | `/foss/tools/bin/netgen`, `Netgen 1.5.318` | `logs/T00_env_check.log` (L573–597) | `timeout 30 ./scripts/run_eda.sh 'netgen -batch'` |
| `ngspice` | `/foss/tools/bin/ngspice`, `ngspice-46` | `logs/T00_env_check.log` (L573–612) | `timeout 30 ./scripts/run_eda.sh 'ngspice --version'` |
| `magic` (qua `xvfb-run -a`) | `/foss/tools/bin/magic`, `Magic 8.3 revision 636` | `logs/T00_env_check.log` (L626–655) | `timeout 30 ./scripts/run_eda.sh 'which xvfb-run && echo "version; quit" \| xvfb-run -a magic -d NULL -noconsole'` |
| `xschemrc` (trong container) | `32534` bytes | `logs/T00_env_check.log` (L657–664) | `timeout 30 ./scripts/run_eda.sh 'ls -la ...'` |
| `sky130A.magicrc` (trong container) | `2494` bytes | `logs/T00_env_check.log` (L657–664) | `timeout 30 ./scripts/run_eda.sh 'ls -la ...'` |
| `sky130A_setup.tcl` (trong container) | `19891` bytes | `logs/T00_env_check.log` (L657–664) | `timeout 30 ./scripts/run_eda.sh 'ls -la ...'` |
| `sky130.lib.spice` (trong container) | `16541` bytes (`18:.lib tt`, `44:.lib ff`, `57:.lib ss`) | `logs/T00_env_check.log` (L657–720) | `timeout 30 ./scripts/run_eda.sh 'grep -nE ...'` |
| Tiền đề WSLg (`DISPLAY` / `WAYLAND_DISPLAY`) | `:0` / `wayland-0` (`/tmp/.X11-unix/X0` + `/mnt/wslg` tồn tại) | `logs/T00_env_check.log` (L722–756) | `timeout 30 env \| grep ...` & `ls -la /tmp/.X11-unix /mnt/wslg` |
| `git config user.name` / `user.email` | Chưa đặt (`EXIT_CODE: 1`) | `logs/T00_env_check.log` (L831–839) | `timeout 30 git config user.name` & `user.email` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Không `docker pull/rm/rmi/update`, không cài đặt, không sửa PDK, không `sudo`, không dùng `~/.ciel` | Có (`logs/T00_env_check.log`, `scripts/run_eda.sh`) | Chỉ chạy kiểm tra đọc và tạo thư mục/wrapper trong dự án |
| Mọi lệnh chạy qua `timeout 30` + log nguyên văn | Có (`logs/T00_env_check.log` L327–839) | Đầy đủ lệnh, `EXIT_CODE`, stdout/stderr |
| Image khóa bằng Digest/ID trong `scripts/run_eda.sh` và `STATE.md` | Có (`scripts/run_eda.sh`, `STATE.md`) | `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85` |
| Mount `/foss/designs` đọc/ghi đúng, `PDK=sky130A`, `PDK_ROOT=/foss/pdks` | Có (`logs/T00_env_check.log` L554–571, L762–813) | Tạo `.gitkeep` từ trong container giữ đúng UID `1000` trên host |
| 4 công cụ có đường dẫn & phiên bản; xác nhận `magic` không GUI | Có (`logs/T00_env_check.log` L573–655) | `magic -d NULL -noconsole` thuần báo `no $DISPLAY`; qua `xvfb-run -a` chạy thành công và nạp `sky130A` |
| 4 file `sky130A` > 0 byte + 3 corner `tt`, `ss`, `ff` | Có (`logs/T00_env_check.log` L657–720) | Đủ cả 4 file và 3 corner |
| Hiện trạng tiền đề WSLg ghi trong `reports/env_check.md` | Có (`reports/env_check.md` §4, log L722–756) | `DISPLAY=:0`, `/tmp/.X11-unix/X0`, `/mnt/wslg` sẵn sàng cho `T02` |
| Cây thư mục 9 thư mục (`AGENTS.md` mục 6) + `.gitkeep` | Có (`logs/T00_env_check.log` L762–813) | 9 thư mục + 14 `.gitkeep` |
| Git init & commit hoặc dừng hỏi `user.name`/`user.email`; `STATE.md`, `TASKS.md` (`[R]` + `T02`), `CHANGELOG.md` | Có (`logs/T00_env_check.log` L815–839, `TASKS.md`, `STATE.md`, `CHANGELOG.md`) | Đã `git init`; **dừng trước `git commit`** do thiếu `user.name`/`user.email` |

## 6. Lỗi / cảnh báo (nguyên văn)
- `netgen -batch` (`logs/T00_env_check.log` L596–597):
  - `Warning: netgen command 'format' use fully-qualified name '::netgen::format'`
  - `Warning: netgen command 'global' use fully-qualified name '::netgen::global'`
- `magic -d NULL -noconsole` không có X display (`logs/T00_env_check.log` L618, L624):
  - `application-specific initialization failed: no display name and no $DISPLAY environment variable`
  - `application-specific initialization failed: couldn't connect to display ""`
  *(Khắc phục trong container bằng `/usr/bin/xvfb-run`: `echo "version; quit" | xvfb-run -a magic -d NULL -noconsole`, L626–655).*
- `magic` startup với `sky130A` (`logs/T00_env_check.log` L645–646):
  - `The following types are not handled by extraction and will be treated as non-electrical types:`
  - `    ubm `
- `git init` (`logs/T00_env_check.log` L819):
  - `hint: Using 'master' as the name for the initial branch...`

## 7. Điều chưa chắc / cần hỏi
(Không tự phán quyết PASS. Phán quyết do Gemini.)

- **Cần người dùng cung cấp danh tính Git mức repo (không dùng `--global`):**
  `git config user.name` và `git config user.email` đều trả về `EXIT_CODE: 1` (chưa cấu hình). Theo đúng quy trình của Task Card `T00`, tôi đã **DỪNG trước bước `git commit`** và không tự đặt giá trị bịa.
  Vui lòng cung cấp `user.name` và `user.email` để tôi chạy:
  - `timeout 30 git config user.name "<Tên>"`
  - `timeout 30 git config user.email "<Email>"`
  - Stage các file/thư mục hợp lệ và chạy `timeout 30 git commit -m "T00: kiểm tra môi trường"`, ghi `git log -n 1 --stat`.
