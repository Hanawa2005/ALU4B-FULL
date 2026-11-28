# Báo cáo kiểm tra môi trường — T00 (Bản Docker `hpretl/iic-osic-tools`)

- **Thời gian kiểm tra (từ `date`):** `Sat Nov 28 20:20:41 +07 2026` – `Sat Nov 28 20:22:36 +07 2026` (đợt 1 trên host WSL: `20:10:24` – `20:11:40`)
- **File log nguồn:** `/home/hanyuihanawa/VLSI/alu4/logs/T00_env_check.log`
- **Chính sách PDK:** Bỏ qua hoàn toàn `~/.ciel` trên host WSL; sử dụng duy nhất PDK `sky130A` nội bộ trong container (`PDK_ROOT=/foss/pdks`).

---

## 1. Khóa Docker image cục bộ & kiểm tra metadata (`logs/T00_env_check.log` L331–541)

- **Docker version:** `Docker version 29.1.3, build 29.1.3-0ubuntu3~24.04.2` (`EXIT_CODE: 0`, L331–335).
- **Image cục bộ sẵn có (`docker images --digests --no-trunc hpretl/iic-osic-tools`, L337–343):**
  - Bản được khóa (`latest`, `IIC_OSIC_TOOLS_VERSION=2026.04`):
    - **RepoDigest / IMAGE ID:** `sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`
    - **Tham chiếu khóa cứng trong `scripts/run_eda.sh`:** `hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85`
    - **Kích thước:** `25.2GB` (`CREATED: 7 months ago`)
  - Bản cũ hơn cũng có trên máy (`2025.12`, không dùng): `sha256:92961478ad3c4f508efb42d9ccdba12ab262eb42a14926d2bd49862230ba8521` (`21GB`).
- **Kết quả `docker image inspect` (`L345–350`):**
  - `Entrypoint=["/dockerstartup/scripts/ui_startup.sh"]`
  - `Cmd=["--wait"]`
  - `PDK_ROOT=/foss/pdks`, `TOOLS=/foss/tools`, `DESIGNS=/foss/designs`, `HOME=/headless`, `IIC_OSIC_TOOLS_VERSION=2026.04`.
- **Inspect `ui_startup.sh`, `generate_container_user.sh`, `/headless/.bashrc` (`L352–541`):**
  - `ui_startup.sh --skip` bỏ qua UI và thực thi lệnh tiếp theo (`exec "${@:2}"`), sau khi nạp `generate_container_user.sh` (`nss_wrapper` đồng bộ `--user $(id -u):$(id -g)`) và `source "$HOME/.bashrc"`.
  - `/headless/.bashrc` (L94–98) mặc định đặt `PDK=ihp-sg13g2`, do đó wrapper `scripts/run_eda.sh` re-export `PDK=sky130A`, `PDK_ROOT=/foss/pdks`, `PDKPATH=/foss/pdks/sky130A`, `STD_CELL_LIBRARY=sky130_fd_sc_hd`, `SPICE_USERINIT_DIR=/foss/pdks/sky130A/libs.tech/ngspice`, `KLAYOUT_PATH=/foss/pdks/sky130A/libs.tech/klayout` ngay trước khi chạy lệnh.

---

## 2. Kiểm tra mount, môi trường & 4 công cụ TRONG container qua `scripts/run_eda.sh`

- **Mount & UID/GID (`L554–571`, `L762–813`, `EXIT_CODE: 0`):**
  - `pwd` = `/foss/designs`
  - `id` = `uid=1000(designer) gid=1000(designers) groups=1000(designers)`
  - `PDK=sky130A`, `PDK_ROOT=/foss/pdks`, `PDKPATH=/foss/pdks/sky130A`, `STD_CELL_LIBRARY=sky130_fd_sc_hd`, `SPICE_USERINIT_DIR=/foss/pdks/sky130A/libs.tech/ngspice`, `IIC_OSIC_TOOLS_VERSION=2026.04`
  - Tạo thư mục và `.gitkeep` từ bên trong container (`./scripts/run_eda.sh 'mkdir -p ... && touch ...'`) thành công (`EXIT_CODE: 0`), file tạo ra trên host thuộc quyền `hanyuihanawa:hanyuihanawa` (`L812–813`).

| Công cụ | Đường dẫn trong container | Phiên bản / Kết quả | Exit code | Bằng chứng (`logs/T00_env_check.log`) |
|---|---|---|---|---|
| `xschem` | `/foss/tools/bin/xschem` | `XSCHEM V3.4.8RC` | `0` | L573–589 |
| `ngspice` | `/foss/tools/bin/ngspice` | `** ngspice-46 : Circuit level simulation program` (`Creation Date: Thu Apr 16 19:53:00 UTC 2026`) | `0` | L573–580, L599–612 |
| `netgen` | `/foss/tools/bin/netgen` | `Netgen 1.5.318 compiled on Thu Apr 16 09:02:45 PM CEST 2026` | `0` | L573–580, L591–597 |
| `magic` (trực tiếp `-d NULL -noconsole`) | `/foss/tools/bin/magic` | In lỗi Tk: `application-specific initialization failed: no display name and no $DISPLAY environment variable` (với `DISPLAY=`: `couldn't connect to display ""`) | `0` | L614–624 |
| `magic` (qua `xvfb-run -a`) | `/usr/bin/xvfb-run` + `/foss/tools/bin/magic` | `Magic 8.3 revision 636 - Compiled on Thu Apr 16 09:13:57 PM CEST 2026.`, nạp thành công `sky130A` (`version 1.0.575-2-g7b70722`), in `Version 8.3 revision 636.` | `0` | L626–655 |

---

## 3. Kiểm tra `sky130A` nội bộ container (`$PDK_ROOT/sky130A` = `/foss/pdks/sky130A`)

### 4 file cốt lõi (`logs/T00_env_check.log` L657–664, `EXIT_CODE: 0`)
| File | Kích thước (bytes) | Đường dẫn trong container |
|---|---|---|
| `libs.tech/xschem/xschemrc` | `32534` | `/foss/pdks/sky130A/libs.tech/xschem/xschemrc` |
| `libs.tech/magic/sky130A.magicrc` | `2494` | `/foss/pdks/sky130A/libs.tech/magic/sky130A.magicrc` |
| `libs.tech/netgen/sky130A_setup.tcl` | `19891` | `/foss/pdks/sky130A/libs.tech/netgen/sky130A_setup.tcl` |
| `libs.tech/ngspice/sky130.lib.spice` | `16541` | `/foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice` |

### Corner `.lib` trong `/foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice` (`L666–720`, `EXIT_CODE: 0`)
- `18:.lib tt` (L670)
- `44:.lib ff` (L672)
- `57:.lib ss` (L673)
(Cùng 48 mục `.lib` khác như `sf`, `fs`, `ll`, `hh`, `hl`, `lh`, `*_ll`/`hh`/`hl`/`lh`, `*_mm`, `mc`).

---

## 4. Tiền đề GUI trên host WSL2 (chỉ đọc, cho task `T02`, `L722–756`)

- `env | grep -E '^(DISPLAY|WAYLAND_DISPLAY|WSL_DISTRO_NAME|XDG_RUNTIME_DIR)='` (`EXIT_CODE: 0`, L722–729):
  - `WSL_DISTRO_NAME=Ubuntu`
  - `WAYLAND_DISPLAY=wayland-0`
  - `DISPLAY=:0`
  - `XDG_RUNTIME_DIR=/run/user/1000/`
- `ls -la /tmp/.X11-unix /mnt/wslg` (`EXIT_CODE: 0`, L731–756):
  - `/mnt/wslg` tồn tại (có `.X11-unix`, `PulseServer`, `weston.log`, `wlog.log`).
  - `/tmp/.X11-unix/X0` tồn tại (`srwxrwxrwx 1 hanyuihanawa hanyuihanawa 0`).
- **Kết luận WSLg:** Hạ tầng X11/Wayland của WSLg đang hoạt động sẵn trên host WSL2, đủ điều kiện thử nghiệm mở GUI `xschem` và `magic` trong `T02` (với phương án dự phòng noVNC của `iic-osic-tools` nếu cần).

---

## 5. Cây thư mục (`AGENTS.md` mục 6) & Git (`L767–839`)

- Đã tạo đủ **9 thư mục** (`schematic/`, `sim/`, `layout/`, `verification/`, `scripts/`, `logs/`, `reports/`, `docs/`, `_quarantine/`) cùng các thư mục con chuẩn (`cell/`, `slice/`, `top/`, `tb/`, `pre_layout/`, `post_layout/`, `corners/`, `drc/`, `lvs/`, `pex/`) và **14 file `.gitkeep`** trong các thư mục rỗng (`L762–813`).
- `timeout 30 git init` → thành công (`Initialized empty Git repository in /home/hanyuihanawa/VLSI/alu4/.git/`, `EXIT_CODE: 0`, L815–829).
- `timeout 30 git config user.name` & `user.email` mức repo đã đặt và xác nhận: `Hanyui Hanawa` / `182212565+Hanawa2005@users.noreply.github.com` (`EXIT_CODE: 0`, L843–864).
- Đã stage và commit `"T00: kiểm tra môi trường"` thành công: `acf80720ee03fe97a2f5d89543530d97758c9e1b` (`27 files changed, 1776 insertions(+)`, L903–972); `T00` đã được Gemini phán quyết `PASS` (tag `pass-T00`).
