# RUN REPORT – RR_T01

- Task ID: T01
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): `Sat Nov 28 20:45:49 +07 2026` – `Sat Nov 28 21:29:55 +07 2026`
- Commit git: `d6786e50462db3c51d02e3cdd5c099d87ae60bee` (`"T01: smoke test luong Xschem-Ngspice-Magic-Netgen"`, `16 files changed, 2607 insertions(+), 42 deletions(-)`)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận `VERDICT | T00 | PASS`, gắn `git tag pass-T00 acf80720ee03fe97a2f5d89543530d97758c9e1b`, đồng bộ `reports/env_check.md` §5, ghi nguyên văn Task Card `T01` vào `INBOX.md` và cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`.
2. Smoke test **Xschem headless netlist** (`logs/T01_smoke.log` L3–294):
   - Kiểm tra mẫu `/foss/examples/demo_sky130A/ana/inv.sch` và symbol PDK `$PDKPATH/libs.tech/xschem/sky130_fd_pr/{nfet_01v8,pfet_01v8}.sym` để xác nhận cú pháp gọi subcircuit và đơn vị `W`/`L` theo micromet (`L=0.15`, `W=0.42`/`0.84`).
   - Tạo `schematic/cell/smoke_inv.sch` dùng `sky130_fd_pr/pfet_01v8.sym` (`W=0.84`, `L=0.15`) và `sky130_fd_pr/nfet_01v8.sym` (`W=0.42`, `L=0.15`).
   - Chạy: `timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" -o sim/tb -N smoke_xschem.spice schematic/cell/smoke_inv.sch'`
3. Smoke test **Ngspice corner `tt`** (`logs/T01_smoke.log` L297–604, `logs/T01_ngspice.log` L1–23):
   - Tạo `sim/tb/smoke_inv_tb.spice` (`VDD=1.8 V`, `CL=10 fF`, `PULSE(0 1.8 5n 100p 100p 10n 20n)`, `.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt`, `.tran 10p 25n`, `.meas tran` cho `vout_low`, `vout_high`, `tphl`, `tplh` tại `0.9 V`).
   - Lần chạy đầu (`L297–312`) bị `EXIT_CODE: 124` (timeout 60s) vì `/headless/.spiceinit` không nạp `$PDKPATH/libs.tech/ngspice/spinit` (`set skywaterpdk`, `option klu`). Sau khi kiểm tra (`L326–559`) và bổ sung `SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice` vào `scripts/run_eda.sh`, chạy lại:
   - `timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice'` → `EXIT_CODE: 0`, dùng `KLU Direct Linear Solver`.
4. Smoke test **Magic headless (DRC + extract + ext2spice)** (`logs/T01_smoke.log` L608–1859):
   - Đã phát hiện khi thử `xvfb-run -a magic -d NULL -noconsole` có `drc catchup` trên vùng cell thì tiến trình `magicexec` bị treo ở `Loading DRC CIF style.` (`EXIT_CODE: 137`, L1398–1717). Kiểm tra script PDK `sky130A` (`/foss/tools/sak/sak-drc.sh`, `/foss/pdks/sky130A/libs.tech/magic/run_standard_drc.py`, L1208–1379, L1725–1767) cho thấy chuẩn batch của `sky130A` dùng `magic -dnull -noconsole`.
   - Chạy `magic -dnull -noconsole` trên cell chuẩn `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag` trong thư mục tạm `/tmp/magic_smoke` (không tạo `.ext` ở gốc dự án):
     `timeout -k 2 25 ./scripts/run_eda.sh '... cd /tmp/magic_smoke && magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /tmp/magic_smoke/test_dnull.tcl < /dev/null'` (chạy `drc euclidean on`, `drc style drc(full)`, `drc on`, `box -1um -1um 3um 4um`, `drc check`, `drc catchup`, `drc statistics`, `drc listall why`, `drc count total`, `extract all`, `ext2spice lvs`, `ext2spice -o /foss/designs/verification/lvs/smoke_magic_ext.spice`).
5. Smoke test **Netgen batch LVS** (`logs/T01_smoke.log` L1861–2011):
   - Chạy so sánh layout đã extract với subcircuit tham chiếu PDK `$PDKPATH/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice`:
     `timeout 60 ./scripts/run_eda.sh 'netgen -batch lvs "verification/lvs/smoke_magic_ext.spice sky130_fd_sc_hd__inv_1" "$PDKPATH/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice sky130_fd_sc_hd__inv_1" "$PDKPATH/libs.tech/netgen/sky130A_setup.tcl" verification/lvs/smoke_lvs.out'`
   - Kiểm tra không còn file `.ext` dư trong dự án (`timeout 30 find . -name "*.ext" -not -path "*/.git*"`).
6. Viết `reports/RR_T01.md`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md` và commit `"T01: smoke test luong Xschem-Ngspice-Magic-Netgen"`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/schematic/cell/smoke_inv.sch` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/tb/smoke_xschem.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/tb/smoke_inv_tb.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/smoke_magic_ext.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/smoke_lvs.out` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T01_smoke.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T01_ngspice.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T01.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/scripts/run_eda.sh` (thêm `SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice`) |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/reports/env_check.md` (đồng bộ §5 theo ghi chú sai lệch T00) |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md`, `TASKS.md`, `STATE.md`, `CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
```text
--- sim/tb/smoke_xschem.spice (logs/T01_smoke.log L282–294) ---
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 477 Nov 28 20:47 sim/tb/smoke_xschem.spice
** sch_path: /foss/examples/demo_sky130A/ana/inv.sch  [tham khảo] -> thực tế xuất từ schematic/cell/smoke_inv.sch:
** sch_path: /foss/designs/schematic/cell/smoke_inv.sch
**.subckt smoke_inv VDD in out VSS
XMp out in VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1 ad=0.2436 as=0.2436 pd=2.26 ps=2.26 nrd=0.345238095238095
+ nrs=0.345238095238095 sa=0 sb=0 sd=0 mult=1
XMn out in VSS VSS sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1 ad=0.1218 as=0.1218 pd=1.42 ps=1.42 nrd=0.69047619047619
+ nrs=0.69047619047619 sa=0 sb=0 sd=0 mult=1
**.ends
.end

--- logs/T01_ngspice.log (L1–23, EXIT_CODE: 0 tại logs/T01_smoke.log L580) ---
option SCALE: Scale is set to 1e-06 for instance and model parameters
Using KLU as Direct Linear Solver
No. of Data Rows : 2520
  Measurements for Transient Analysis
vout_low            =  1.21631e-06
vout_high           =  1.80000e+00
tphl                =  7.93875e-11 targ=  5.12939e-09 trig=  5.05000e-09
tplh                =  9.22853e-11 targ=  1.52423e-08 trig=  1.51500e-08
ngspice-46 done

--- logs/T01_smoke.log (L1804–1859: Magic DRC & extract) ---
EXIT_CODE: 0
    Squares processed: 4/4
    Tiles processed: 888/888
    Edges pieces processed: 1372/1372
    Constraint areas checked: 7008/7008
    Multi-tile constraints: 3452/3452
DRC_ERR: All nwells must contain metal-connected N+ taps (nwell.4) (1)
DRC_ERR: P-diff distance to N-tap must be < 15.0um (LU.3) (2)
DRC_ERR: N-diff distance to P-tap must be < 15.0um (LU.2) (2)
DRC_COUNT=5
Total DRC errors found: 3
Extracting sky130_fd_sc_hd__inv_1 into sky130_fd_sc_hd__inv_1.ext:
exttospice finished.
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 313 Nov 28 21:28 verification/lvs/smoke_magic_ext.spice
.subckt sky130_fd_sc_hd__inv_1 A VGND VNB VPB VPWR Y
X0 Y A VGND VNB sky130_fd_pr__nfet_01v8 ad=0.169 pd=1.82 as=0.169 ps=1.82 w=0.65 l=0.15
X1 Y A VPWR VPB sky130_fd_pr__pfet_01v8_hvt ad=0.26 pd=2.52 as=0.26 ps=2.52 w=1 l=0.15
.ends

--- verification/lvs/smoke_lvs.out (L31–55) & logs/T01_smoke.log (L2000–2011) ---
Number of devices: 2                       |Number of devices: 2                       
Number of nets: 6                          |Number of nets: 6                          
Final result: Circuits match uniquely.
find . -name "*.ext" -> (trống, EXIT_CODE: 0)

--- logs/T01_smoke.log (L2047–2086: git commit & git log -n 1 --stat) ---
[master d6786e5] T01: smoke test luong Xschem-Ngspice-Magic-Netgen
 16 files changed, 2607 insertions(+), 42 deletions(-)
commit d6786e50462db3c51d02e3cdd5c099d87ae60bee
Author: Hanyui Hanawa <182212565+Hanawa2005@users.noreply.github.com>
Date:   Sat Nov 28 21:29:55 2026 +0700

    T01: smoke test luong Xschem-Ngspice-Magic-Netgen

 CHANGELOG.md                           |    8 +-
 INBOX.md                               |   64 +
 STATE.md                               |   33 +-
 TASKS.md                               |   19 +-
 logs/T00_env_check.log                 |  108 ++
 logs/T01_ngspice.log                   |   23 +
 logs/T01_smoke.log                     | 2022 ++++++++++++++++++++++++++++++++
 reports/RR_T00.md                      |   79 +-
 reports/RR_T01.md                      |  135 +++
 reports/env_check.md                   |    5 +-
 schematic/cell/smoke_inv.sch           |   40 +
 scripts/run_eda.sh                     |    2 +
 sim/tb/smoke_inv_tb.spice              |   36 +
 sim/tb/smoke_xschem.spice              |   12 +
 verification/lvs/smoke_lvs.out         |   56 +
 verification/lvs/smoke_magic_ext.spice |    7 +
 16 files changed, 2607 insertions(+), 42 deletions(-)
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| `smoke_xschem.spice` kích thước | `477` bytes (`EXIT_CODE: 0`) | `logs/T01_smoke.log` (L273–294) | `xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" -o sim/tb -N smoke_xschem.spice schematic/cell/smoke_inv.sch` |
| `vout_low` (tại `t=14 ns`) | `1.21631e-06` V (`< 0.1 V`) | `logs/T01_ngspice.log` (L18) | `timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice'` |
| `vout_high` (tại `t=24 ns`) | `1.80000e+00` V (`> 1.7 V`) | `logs/T01_ngspice.log` (L19) | `timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice'` |
| `tphl` (ngưỡng `0.9 V`) | `7.93875e-11` s (`79.3875 ps`) | `logs/T01_ngspice.log` (L20) | `timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice'` |
| `tplh` (ngưỡng `0.9 V`) | `9.22853e-11` s (`92.2853 ps`) | `logs/T01_ngspice.log` (L21) | `timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice'` |
| Magic DRC (`sky130_fd_sc_hd__inv_1`) | `Total DRC errors found: 3` (`5` tile vi phạm tapless `nwell.4`, `LU.2`, `LU.3`; `888/888` tiles) | `logs/T01_smoke.log` (L1831–1844) | `magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /tmp/magic_smoke/test_dnull.tcl` |
| `smoke_magic_ext.spice` | `313` bytes (`sky130_fd_pr__nfet_01v8`, `sky130_fd_pr__pfet_01v8_hvt`) | `logs/T01_smoke.log` (L1850–1859) | `extract all; ext2spice lvs; ext2spice -o /foss/designs/verification/lvs/smoke_magic_ext.spice` |
| Netgen LVS (`smoke_lvs.out`) | `Final result: Circuits match uniquely.` (`2` devices, `6` nets) | `verification/lvs/smoke_lvs.out` (L31–55) | `netgen -batch lvs "verification/lvs/smoke_magic_ext.spice sky130_fd_sc_hd__inv_1" "$PDKPATH/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice sky130_fd_sc_hd__inv_1" "$PDKPATH/libs.tech/netgen/sky130A_setup.tcl" verification/lvs/smoke_lvs.out` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| Xschem xuất `sim/tb/smoke_xschem.spice` (`> 0` byte, không lỗi fatal, không GUI) | Có (`sim/tb/smoke_xschem.spice`, `logs/T01_smoke.log` L273–294) | `477` B, `EXIT_CODE: 0`, xác nhận đơn vị `µm` (`L=0.15`, `W=0.42`/`0.84`) |
| Ngspice `corner tt` trả `EXIT_CODE: 0`, không lỗi model/convergence; đủ `vout_low < 0.1 V`, `vout_high > 1.7 V`, `tphl`/`tplh > 0` tại `0.9 V` | Có (`logs/T01_ngspice.log` L1–23, `logs/T01_smoke.log` L578–604) | `vout_low=1.21631e-06 V`, `vout_high=1.80000 V`, `tphl=79.3875 ps`, `tplh=92.2853 ps` |
| Magic headless nạp `sky130A`, in `drc count` cụ thể và xuất `smoke_magic_ext.spice` (`> 0` B, có `nfet_01v8` và `pfet_01v8`) | Có (`verification/lvs/smoke_magic_ext.spice`, `logs/T01_smoke.log` L1779–1859) | Dùng `-dnull -noconsole` (vì `-d NULL` + `xvfb-run` treo ở `drc catchup`); `Total DRC errors found: 3` (do cell chuẩn tapless); thiết bị là `sky130_fd_pr__nfet_01v8` và `sky130_fd_pr__pfet_01v8_hvt` (PMOS HVT của thư viện `sky130_fd_sc_hd`) |
| `verification/lvs/smoke_lvs.out` có `Final result: Circuits match uniquely.` | Có (`verification/lvs/smoke_lvs.out` L55, `logs/T01_smoke.log` L1861–2006) | Đạt LVS khớp giữa layout extract và file spice tham chiếu PDK |
| Mọi lệnh chạy qua `./scripts/run_eda.sh` + `timeout`, không sửa PDK, không `sudo`, cập nhật docs & commit sạch | Có (`logs/T01_smoke.log`, `TASKS.md`, `STATE.md`, `CHANGELOG.md`) | Không có file `.ext` dư (`find . -name "*.ext"` trống) |

## 6. Lỗi / cảnh báo (nguyên văn)
- Ngspice (`logs/T01_ngspice.log` L4):
  - `Warning: m=xx on .subckt line will override multiplier m hierarchy!`
- Lần chạy Ngspice trước khi thêm `SPICE_SCRIPTS` vào `scripts/run_eda.sh` (`logs/T01_smoke.log` L299):
  - `EXIT_CODE: 124` (timeout 60s khi chưa nạp `$PDKPATH/libs.tech/ngspice/spinit`).
- Magic `-d NULL` + `xvfb-run` khi chạy `drc catchup` trên vùng cell (`logs/T01_smoke.log` L1398–1717):
  - Treo ở `Loading DRC CIF style.` (`EXIT_CODE: 137`); chuyển sang `-dnull -noconsole` theo `run_standard_drc.py` / `sak-drc.sh` của PDK chạy xong trong ~1s (`EXIT_CODE: 0`).
- Magic startup (`logs/T01_smoke.log` L1818–1819):
  - `The following types are not handled by extraction and will be treated as non-electrical types: ubm`
- Netgen (`logs/T01_smoke.log` L1866–1889):
  - `Warning: netgen command 'format' use fully-qualified name '::netgen::format'`
  - `Warning: netgen command 'global' use fully-qualified name '::netgen::global'`
  - `Warning: Equate pins: cell sky130_fd_pr__nfet_01v8 / pfet_01v8_hvt is a placeholder, treated as a black box.`

## 7. Điều chưa chắc / cần hỏi
(Không tự phán quyết PASS. Phán quyết do Gemini.)

1. **Cách gọi Magic headless (`-dnull` vs `-d NULL` + `xvfb-run`):** Thực nghiệm ở `T01` cho thấy `xvfb-run -a magic -d NULL -noconsole` bị treo khi chạy `drc catchup` trên vùng layout có hình học (`EXIT_CODE: 137`), trong khi `magic -dnull -noconsole` (chuẩn của `sak-drc.sh` và `run_standard_drc.py` trong PDK) chạy ổn định, nhanh (~1s) và kiểm tra đủ `888/888` tiles. Đề nghị Gemini ghi nhận dùng `magic -dnull -noconsole` cho các task DRC/LVS/PEX batch ở P3–P5.
2. **PMOS trong `sky130_fd_sc_hd__inv_1`:** Cell chuẩn mẫu `sky130_fd_sc_hd__inv_1` dùng `sky130_fd_pr__pfet_01v8_hvt` (theo đặc trưng thư viện standard cell `hd`), còn schematic `smoke_inv.sch` và mạch ALU P1 dùng `sky130_fd_pr__pfet_01v8` theo `DECISIONS.md`.
3. **Thư viện Ngspice rút gọn (`.tt.red`):** Hiện `sky130.lib.spice tt` mất ~53 giây để nạp mô hình ngay cả khi có `SPICE_SCRIPTS` (`set skywaterpdk`). Trong container có sẵn `sky130.lib.spice.tt.red` (`12 MB`, được dùng bởi `/foss/examples/demo_sky130A/ana/tb_inv_pex.sch`); ở `T01` vẫn giữ nguyên `sky130.lib.spice tt` theo Task Card, nhưng xin ý kiến Gemini có cho phép dùng `.red` cho các mô phỏng nhiều vector ở P2 (`T20–T25`) để tránh chạm ngưỡng timeout 60s hay không (hoặc tăng timeout mô phỏng P2).
