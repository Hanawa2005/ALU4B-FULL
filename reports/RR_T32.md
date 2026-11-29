# RUN REPORT – RR_T32

- Task ID: T32
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 17:53:05 +07 2026 – Sun Nov 29 18:02:00 +07 2026
- Commit git: `0edc69a2c48d5224e0f06c6930091cdcc8b06c5b` ("T32: layout cell_nand2 dat DRC 0 loi va Netgen LVS match uniquely", 13 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận chỉ thị và phán quyết `VERDICT | T31 | PASS` cùng Task Card T32 vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md).
2. Gắn tag Git `pass-T31` trên commit T31: `git tag pass-T31 79badc48528e476454515bf70bb0a88b60c3790f`.
3. Phân tích Euler path & phân bổ cực cho 4 MOSFET chuẩn pitch-matching ($H_{cell} = 3.600\ \mu\text{m}$, $W_{cell} = 3.000\ \mu\text{m}$):
   - PMOS: 2 transistor song song chung diffusion `VDD — Gate B — Y — Gate A — VDD` (nút Y ở giữa giảm điện dung ký sinh).
   - NMOS: 2 transistor nối tiếp chung diffusion `GND — Gate B — net1 — Gate A — Y` (nút nội `net1` ở giữa không cần contact).
   - 2 đường Gate thẳng hàng hoàn hảo theo phương Y giữa NMOS và PMOS.
   - Bố trí 5 chân trên `metal1`: `GND` (ray dưới), `VDD` (ray trên), `B` (trái), `Y` (giữa), `A` (phải).
4. Viết script Tcl tái lập [scripts/gen_cell_nand2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl) và sinh layout [layout/cell/cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag).
5. Phân tích và khắc phục 3 nhóm lỗi DRC ban đầu:
   - `licon.8a`: mở rộng poly bao quanh poly contact `pc_B` theo phương X đạt $\ge 0.080\ \mu\text{m}$ cả 2 phía.
   - `met1.4` & `met1.5`: mở rộng dải `metal1` của chân Y theo phương Y ($Y \in [1.110, 1.500]\ \mu\text{m}$) để bao quanh cả 2 `mcon` của NMOS Drain và PMOS Drain đạt $\ge 0.060\ \mu\text{m}$.
   - `met1.2`: đảm bảo khoảng cách giữa dải `metal1` của chân Y và pad của chân A đạt $0.175\ \mu\text{m} \ge 0.140\ \mu\text{m}$.
6. Thực thi Magic batch sinh layout và kiểm tra tự động DRC/LVS:
   `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" scripts/gen_cell_nand2.tcl < /dev/null'`
   `./scripts/run_drc_lvs.sh cell_nand2`
   Lưu toàn bộ log thực thi vào [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log).
7. Xây dựng script [scripts/plot_layout_cell_nand2.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_nand2.py) đọc [layout/cell/cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) và xuất ảnh trực quan chất lượng cao [reports/t32_cell_nand2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t32_cell_nand2_layout.png).
8. Kiểm tra dọn dẹp không để sót file rác `.ext`, cập nhật [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git sạch.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_nand2.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nand2_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t32_cell_nand2_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T32.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log#L304-L328):
```
COMMAND 2: ./scripts/run_drc_lvs.sh cell_nand2
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: cell_nand2
Thời gian: Sun Nov 29 12:00:43 PM CET 2026
File layout: layout/cell/cell_nand2.mag
File schematic LVS: verification/lvs/cell_nand2_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/cell_nand2_lay.spice (477 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/cell_nand2_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_nand2
  - DRC (PASS): 0 errors  -> verification/drc/cell_nand2_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_nand2_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
COMMAND 3: ls -la cell_nand2.ext layout/cell/cell_nand2.ext
ls: cannot access 'cell_nand2.ext': No such file or directory
ls: cannot access 'layout/cell/cell_nand2.ext': No such file or directory
CLEAN: No temporary .ext files found
=== SUMMARY ===
GEN_EXIT=0, VERIFY_EXIT=0
```

Trích từ [verification/drc/cell_nand2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nand2_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: cell_nand2
File layout: layout/cell/cell_nand2.mag
Thời gian kiểm tra: Sun Nov 29 12:00:44 PM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/cell_nand2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lay.spice#L1-L9):
```
* NGSPICE file created from cell_nand2.ext - technology: sky130A

.subckt cell_nand2 GND VDD B A Y
X0 Y B VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1386 pd=1.17 as=0.2772 ps=2.34 w=0.84 l=0.15
X1 VDD A Y VDD sky130_fd_pr__pfet_01v8 ad=0.2856 pd=2.36 as=0.1386 ps=1.17 w=0.84 l=0.15
X2 a_296_130# B GND GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1386 ps=1.5 w=0.42 l=0.15
X3 Y A a_296_130# GND sky130_fd_pr__nfet_01v8 ad=0.1428 pd=1.52 as=0.0693 ps=0.75 w=0.42 l=0.15
.ends
```

Trích từ [verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L32-L55):
```
Subcircuit summary:
Circuit 1: cell_nand2                      |Circuit 2: cell_nand2                      
-------------------------------------------|-------------------------------------------
sky130_fd_pr__pfet_01v8 (2)                |sky130_fd_pr__pfet_01v8 (2)                
sky130_fd_pr__nfet_01v8 (2)                |sky130_fd_pr__nfet_01v8 (2)                
Number of devices: 4                       |Number of devices: 4                       
Number of nets: 6                          |Number of nets: 6                          
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_nand2                      |Circuit 2: cell_nand2                      
-------------------------------------------|-------------------------------------------
VDD                                        |VDD                                        
A                                          |A                                          
B                                          |B                                          
Y                                          |Y                                          
GND                                        |GND                                        
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_nand2 and cell_nand2 are equivalent.

Final result: Circuits match uniquely.
.
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Mã thoát tạo layout | `GEN_EXIT: 0` | [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log#L303) | `./scripts/run_eda.sh 'magic ... scripts/gen_cell_nand2.tcl'` |
| Mã thoát xác minh DRC/LVS | `VERIFY_EXIT: 0` | [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log#L322) | `./scripts/run_drc_lvs.sh cell_nand2` |
| Tổng số lỗi DRC (drc(full)) | `0` | [verification/drc/cell_nand2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nand2_drc.rpt#L8) | `./scripts/run_drc_lvs.sh cell_nand2` |
| Kết quả LVS tổng thể | `Circuits match uniquely.` | [verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L54) | `netgen -batch lvs ...` |
| Số thiết bị mạch 1 vs 2 | 4 MOSFETs vs 4 MOSFETs (2 PMOS + 2 NMOS) | [verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L35-L37) | `netgen -batch lvs ...` |
| Số net mạch 1 vs 2 | 6 nets vs 6 nets | [verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L38) | `netgen -batch lvs ...` |
| Danh sách pin khớp LVS | `VDD, A, B, Y, GND` (Cell pin lists are equivalent) | [verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L44-L51) | `netgen -batch lvs ...` |
| Chiều cao chuẩn tế bào | $H_{cell} = 3.600\ \mu\text{m}$ ($Y \in [0.000, 3.600]$) | [layout/cell/cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) | Magic layout coordinates |
| Chiều rộng tế bào | $W_{cell} = 3.000\ \mu\text{m}$ ($X \in [0.000, 3.000]$) | [layout/cell/cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) | Magic layout coordinates |
| Tọa độ ray nguồn GND | $Y \in [0.000, 0.480]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nand2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl#L11), [cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) | `magic` |
| Tọa độ ray nguồn VDD | $Y \in [3.120, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nand2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl#L19), [cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) | `magic` |
| Tọa độ vùng N-well | $Y \in [1.450, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nand2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl#L27), [cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag) | `magic` |
| PMOS trích xuất từ layout | 2× `sky130_fd_pr__pfet_01v8 w=0.84 l=0.15`, bulk VDD | [verification/lvs/cell_nand2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lay.spice#L4-L5) | `ext2spice lvs` |
| NMOS trích xuất từ layout | 2× `sky130_fd_pr__nfet_01v8 w=0.42 l=0.15`, bulk GND | [verification/lvs/cell_nand2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lay.spice#L6-L7) | `ext2spice lvs` |
| Kích thước ảnh trực quan | `499797 bytes` (> 0 B) | [reports/t32_cell_nand2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t32_cell_nand2_layout.png) | `python3 scripts/plot_layout_cell_nand2.py` |
| Rác file `.ext` trong workspace | `0` (ls không tìm thấy) | [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log#L324-L326) | `ls -la cell_nand2.ext layout/cell/cell_nand2.ext` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/cell/cell_nand2.mag` tuân thủ đúng chuẩn $H_{cell} = 3.600\ \mu\text{m}$ và bảng tọa độ Y trong `docs/layout_rules.md` §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment) | CÓ ([layout/cell/cell_nand2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nand2.mag), [scripts/gen_cell_nand2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nand2.tcl), [reports/t32_cell_nand2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t32_cell_nand2_layout.png)) | $H_{cell} = 3.600\ \mu\text{m}, W_{cell} = 3.000\ \mu\text{m}$; VDD $[3.12, 3.60]$, GND $[0.00, 0.48]$, N-well $[1.45, 3.60]$ phủ suốt $X \in [0, 3.000]\ \mu\text{m}$. Khoảng cách tới biên phải: diff $0.700\ \mu\text{m} \ge 0.135\ \mu\text{m}$, poly $0.250\ \mu\text{m} \ge 0.105\ \mu\text{m}$, metal1 $0.230\ \mu\text{m} \ge 0.070\ \mu\text{m}$ |
| `verification/drc/cell_nand2_drc.rpt` báo 0 lỗi DRC ở chế độ `drc(full)` | CÓ ([verification/drc/cell_nand2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nand2_drc.rpt#L8-L10), [logs/T32_cell_nand2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T32_cell_nand2.log#L312)) | Báo cáo ghi nhận: `TỔNG SỐ LỖI DRC: 0`, `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/cell_nand2_lay.spice` trích đúng 4 MOSFET (2× `pfet_01v8` W=0.84 L=0.15 bulk VDD, 2× `nfet_01v8` W=0.42 L=0.15 bulk GND) | CÓ ([verification/lvs/cell_nand2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lay.spice#L4-L7)) | Khớp 100% loại thiết bị, kích thước và chân nối cực thân |
| `verification/lvs/cell_nand2_lvs.rpt` báo `Circuits match uniquely.` với 0 property error và đủ 5 pin tương đương (`A, B, Y, VDD, GND`) | CÓ ([verification/lvs/cell_nand2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L40), [L51](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L51), [L54](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nand2_lvs.rpt#L54)) | Khớp duy nhất cả netlist thiết bị lẫn 5 chân con `VDD, A, B, Y, GND` |
| `reports/t32_cell_nand2_layout.png` tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan; không còn file .ext tạm | CÓ ([reports/t32_cell_nand2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t32_cell_nand2_layout.png) kích thước 499,797 bytes) | Thể hiện đầy đủ 9 lớp, kích thước cell, 4 MOSFET, nhãn 5 pin |
| Đã gắn tag `pass-T31`, cập nhật `TASKS.md` (T31 → [x], T32 → [R]), `STATE.md`, `CHANGELOG.md`, `reports/RR_T32.md` và commit Git sạch | CÓ (`git tag -l pass-T31`, [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md), [reports/RR_T32.md](file:///home/hanyuihanawa/VLSI/alu4/reports/RR_T32.md)) | Không có file rác `.ext`, commit sạch mốc T32 |

## 6. Lỗi / cảnh báo (nguyên văn)
Trong quá trình xác minh ban đầu:
1. Ban đầu Netgen báo mismatch pin A và B: `Subcircuit pins: B | A **Mismatch**, A | B **Mismatch**` do thứ tự gán nhãn A/B ngược với netlist schematic T12 (schematic nối Mn1 có Gate A với Y, Mn2 có Gate B với GND).
   → Đã sửa: hoán đổi vị trí nhãn cổng: gán cổng trái (nối GND) là Gate B, cổng phải (nối Y) là Gate A. Kết quả LVS chuyển thành `Circuits match uniquely.`, pin lists equivalent.
2. Ban đầu Magic báo 7 lỗi DRC:
   - `licon.8a`: poly overlap of poly contact < 0.08um (đạt 0.070 um tại `pc_B`). Sửa: mở rộng poly thêm 0.050 um theo X sang phải ($X=2.750\ \mu\text{m}$).
   - `met1.4` / `met1.5`: Metal1 overlap of mcon < 0.03um / 0.06um. Sửa: mở rộng dải `metal1` của Y theo Y ($Y \in [1.110, 1.500]\ \mu\text{m}$).
   - `met1.2`: khoảng cách giữa `metal1` chân Y và pad chân A chỉ đạt 0.110 um < 0.140 um. Sửa: thu ngắn biên phải dải Y về $X=2.245\ \mu\text{m}$ và đặt pad chân A từ $X=2.420\ \mu\text{m}$, nâng khoảng cách lên 0.175 um.
   Toàn bộ lỗi DRC được giải quyết triệt để, đưa số lỗi DRC về đúng 0.
3. Trong `cell_nand2_lvs.rpt` có cảnh báo chuẩn của Netgen đối với linh kiện cơ sở PDK (`placeholder, treated as a black box`), hoàn toàn bình thường.

## 7. Điều chưa chắc / cần hỏi
Không có. Toàn bộ hình học, DRC và LVS đều đạt 100% yêu cầu.
*(Không tự phán quyết PASS. Phán quyết do Gemini.)*
