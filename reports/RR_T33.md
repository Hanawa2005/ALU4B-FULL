# RUN REPORT – RR_T33

- Task ID: T33
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 18:11:35 +07 2026 – Sun Nov 29 18:19:00 +07 2026
- Commit git: `ce7a237d7874a201909d798b5d17e7853122e974` ("T33: layout cell_nor2 dat DRC 0 loi va Netgen LVS match uniquely", 13 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận chỉ thị và phán quyết `VERDICT | T32 | PASS` cùng Task Card T33 vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md).
2. Gắn tag Git `pass-T32` trên commit T32: `git tag pass-T32 0edc69a2c48d5224e0f06c6930091cdcc8b06c5b`.
3. Đọc trước netlist schematic LVS [verification/lvs/cell_nor2_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_sch.spice) xác định cấu trúc đối ngẫu của `cell_nor2`:
   - `XMp1 net1 A VDD VDD`: PMOS có Gate A nối nguồn `VDD` và nút nội `net1`.
   - `XMp2 Y B net1 VDD`: PMOS có Gate B nối nút nội `net1` và ngõ ra `Y`.
   - `XMn1 Y A GND GND`: NMOS có Gate A nối giữa `Y` và `GND`.
   - `XMn2 Y B GND GND`: NMOS có Gate B nối giữa `Y` và `GND`.
4. Phân tích Euler path & phân bổ cực cho 4 MOSFET chuẩn pitch-matching ($H_{cell} = 3.600\ \mu\text{m}$, $W_{cell} = 3.000\ \mu\text{m}$):
   - **PMOS nối tiếp**: chung diffusion `VDD — Gate A — net1 — Gate B — Y` (nút nội `net1` ở giữa không cần contact).
   - **NMOS song song**: chung diffusion `GND — Gate A — Y — Gate B — GND` (nút ngõ ra Y ở giữa dùng chung contact).
   - 2 đường Gate thẳng hàng hoàn hảo theo phương Y giữa NMOS và PMOS ($X_{gateA} \in [1.330, 1.480]\ \mu\text{m}$, $X_{gateB} \in [1.810, 1.960]\ \mu\text{m}$).
   - Bố trí 5 chân trên `metal1`: `GND` (ray dưới), `VDD` (ray trên), `A` (trái), `Y` (giữa), `B` (phải).
5. Viết script Tcl tái lập [scripts/gen_cell_nor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl) và sinh layout [layout/cell/cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag).
6. Phân tích và khắc phục lỗi DRC `li.3` ban đầu giữa locali Drain Mp2 và locali Source Mn2 tại $X \in [2.040, 2.210]\ \mu\text{m}$:
   - Chuyển `mcon` của Drain Mp2 lên $Y \in [1.265, 1.435]\ \mu\text{m}$ (cùng cao độ Y với mcon Drain Mn1/Mn2) và rút ngắn đáy locali về $Y = 1.240\ \mu\text{m}$.
   - Tăng khoảng cách theo phương Y giữa locali Drain Mp2 ($Y_{min}=1.240\ \mu\text{m}$) và locali Source Mn2 ($Y_{max}=1.025\ \mu\text{m}$) lên $0.215\ \mu\text{m} \ge 0.170\ \mu\text{m}$ (`li.3` thỏa mãn hoàn toàn, 0 lỗi DRC).
7. Thực thi Magic batch sinh layout và kiểm tra tự động DRC/LVS:
   `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" scripts/gen_cell_nor2.tcl < /dev/null'`  
   `./scripts/run_drc_lvs.sh cell_nor2`  
   Lưu toàn bộ log thực thi vào [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log).
8. Xây dựng script [scripts/plot_layout_cell_nor2.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_nor2.py) đọc [layout/cell/cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) và xuất ảnh trực quan [reports/t33_cell_nor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t33_cell_nor2_layout.png).
9. Dọn dẹp sạch sẽ không để sót file rác `.ext`, cập nhật [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git sạch.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_nor2.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nor2_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t33_cell_nor2_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T33.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log#L308-L334):
```
COMMAND 2: ./scripts/run_drc_lvs.sh cell_nor2
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: cell_nor2
Thời gian: Sun Nov 29 12:17:40 PM CET 2026
File layout: layout/cell/cell_nor2.mag
File schematic LVS: verification/lvs/cell_nor2_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/cell_nor2_lay.spice (475 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/cell_nor2_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_nor2
  - DRC (PASS): 0 errors  -> verification/drc/cell_nor2_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_nor2_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0

COMMAND 3: ls -la cell_nor2.ext layout/cell/cell_nor2.ext
ls: cannot access 'cell_nor2.ext': No such file or directory
ls: cannot access 'layout/cell/cell_nor2.ext': No such file or directory
CLEAN: No temporary .ext files found

=== SUMMARY ===
DRC 0 errors, Netgen LVS match uniquely, clean workspace.
```

Trích từ [verification/drc/cell_nor2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nor2_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: cell_nor2
File layout: layout/cell/cell_nor2.mag
Thời gian kiểm tra: Sun Nov 29 12:17:14 PM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/cell_nor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lay.spice#L1-L8):
```spice
* NGSPICE file created from cell_nor2.ext - technology: sky130A

.subckt cell_nor2 GND VDD A B Y
X0 a_296_340# A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1386 pd=1.17 as=0.2772 ps=2.34 w=0.84 l=0.15
X1 Y B a_296_340# VDD sky130_fd_pr__pfet_01v8 ad=0.2856 pd=2.36 as=0.1386 ps=1.17 w=0.84 l=0.15
X2 Y A GND GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1386 ps=1.5 w=0.42 l=0.15
X3 GND B Y GND sky130_fd_pr__nfet_01v8 ad=0.1428 pd=1.52 as=0.0693 ps=0.75 w=0.42 l=0.15
.ends
```

Trích từ [verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L32-L55):
```
Subcircuit summary:
Circuit 1: cell_nor2                       |Circuit 2: cell_nor2                       
-------------------------------------------|-------------------------------------------
sky130_fd_pr__pfet_01v8 (2)                |sky130_fd_pr__pfet_01v8 (2)                
sky130_fd_pr__nfet_01v8 (2)                |sky130_fd_pr__nfet_01v8 (2)                
Number of devices: 4                       |Number of devices: 4                       
Number of nets: 6                          |Number of nets: 6                          
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_nor2                       |Circuit 2: cell_nor2                       
-------------------------------------------|-------------------------------------------
GND                                        |GND                                        
VDD                                        |VDD                                        
Y                                          |Y                                          
B                                          |B                                          
A                                          |A                                          
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_nor2 and cell_nor2 are equivalent.

Final result: Circuits match uniquely.
.
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Mã thoát tạo layout | `GEN_EXIT: 0` | [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log#L306) | `./scripts/run_eda.sh 'magic ... scripts/gen_cell_nor2.tcl'` |
| Mã thoát xác minh DRC/LVS | `VERIFY_EXIT: 0` | [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log#L326) | `./scripts/run_drc_lvs.sh cell_nor2` |
| Tổng số lỗi DRC (drc(full)) | `0` | [verification/drc/cell_nor2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nor2_drc.rpt#L8) | `./scripts/run_drc_lvs.sh cell_nor2` |
| Kết quả LVS tổng thể | `Circuits match uniquely.` | [verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L54) | `netgen -batch lvs ...` |
| Số thiết bị mạch 1 vs 2 | 4 MOSFETs vs 4 MOSFETs (2 PMOS + 2 NMOS) | [verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L35-L37) | `netgen -batch lvs ...` |
| Số net mạch 1 vs 2 | 6 nets vs 6 nets | [verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L38) | `netgen -batch lvs ...` |
| Danh sách pin khớp LVS | `GND, VDD, Y, B, A` (Cell pin lists are equivalent) | [verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L44-L51) | `netgen -batch lvs ...` |
| Chiều cao chuẩn tế bào | $H_{cell} = 3.600\ \mu\text{m}$ ($Y \in [0.000, 3.600]$) | [layout/cell/cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) | Magic layout coordinates |
| Chiều rộng tế bào | $W_{cell} = 3.000\ \mu\text{m}$ ($X \in [0.000, 3.000]$) | [layout/cell/cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) | Magic layout coordinates |
| Tọa độ ray nguồn GND | $Y \in [0.000, 0.480]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl#L11), [cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) | `magic` |
| Tọa độ ray nguồn VDD | $Y \in [3.120, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl#L19), [cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) | `magic` |
| Tọa độ vùng N-well | $Y \in [1.450, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 3.000]$ | [scripts/gen_cell_nor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl#L27), [cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag) | `magic` |
| PMOS trích xuất từ layout | 2× `sky130_fd_pr__pfet_01v8 w=0.84 l=0.15`, bulk VDD | [verification/lvs/cell_nor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lay.spice#L4-L5) | `ext2spice lvs` |
| NMOS trích xuất từ layout | 2× `sky130_fd_pr__nfet_01v8 w=0.42 l=0.15`, bulk GND | [verification/lvs/cell_nor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lay.spice#L6-L7) | `ext2spice lvs` |
| Kích thước ảnh trực quan | `496027 bytes` (> 0 B) | [reports/t33_cell_nor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t33_cell_nor2_layout.png) | `python3 scripts/plot_layout_cell_nor2.py` |
| Rác file `.ext` trong workspace | `0` (ls không tìm thấy) | [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log#L328-L331) | `ls -la cell_nor2.ext layout/cell/cell_nor2.ext` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/cell/cell_nor2.mag` tuân thủ đúng chuẩn $H_{cell} = 3.600\ \mu\text{m}$ và bảng tọa độ Y trong `docs/layout_rules.md` §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment) | CÓ ([layout/cell/cell_nor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_nor2.mag), [scripts/gen_cell_nor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_nor2.tcl), [reports/t33_cell_nor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t33_cell_nor2_layout.png)) | $H_{cell} = 3.600\ \mu\text{m}, W_{cell} = 3.000\ \mu\text{m}$; VDD $[3.12, 3.60]$, GND $[0.00, 0.48]$, N-well $[1.45, 3.60]$ phủ suốt $X \in [0, 3.000]\ \mu\text{m}$. Khoảng cách tới biên phải: diff $0.700\ \mu\text{m} \ge 0.135\ \mu\text{m}$, poly $0.230\ \mu\text{m} \ge 0.105\ \mu\text{m}$, metal1 $0.230\ \mu\text{m} \ge 0.070\ \mu\text{m}$ |
| `verification/drc/cell_nor2_drc.rpt` báo 0 lỗi DRC ở chế độ `drc(full)` | CÓ ([verification/drc/cell_nor2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_nor2_drc.rpt#L8-L10), [logs/T33_cell_nor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T33_cell_nor2.log#L316)) | Báo cáo ghi nhận: `TỔNG SỐ LỖI DRC: 0`, `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/cell_nor2_lay.spice` trích đúng 4 MOSFET (2× `pfet_01v8` W=0.84 L=0.15 bulk VDD, 2× `nfet_01v8` W=0.42 L=0.15 bulk GND) | CÓ ([verification/lvs/cell_nor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lay.spice#L4-L7)) | Khớp 100% loại thiết bị, kích thước và chân nối cực thân |
| `verification/lvs/cell_nor2_lvs.rpt` báo `Circuits match uniquely.` với 0 property error và đủ 5 pin tương đương (`A, B, Y, VDD, GND`) | CÓ ([verification/lvs/cell_nor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L40), [L51](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L51), [L54](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_nor2_lvs.rpt#L54)) | Khớp duy nhất cả netlist thiết bị lẫn 5 chân con `GND, VDD, Y, B, A` |
| `reports/t33_cell_nor2_layout.png` tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan; không còn file .ext tạm | CÓ ([reports/t33_cell_nor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t33_cell_nor2_layout.png) kích thước 496,027 bytes) | Thể hiện đầy đủ 9 lớp, kích thước cell, 4 MOSFET, nhãn 5 pin |
| Đã gắn tag `pass-T32`, cập nhật `TASKS.md` (T32 → [x], T33 → [R]), `STATE.md`, `CHANGELOG.md`, `reports/RR_T33.md` và commit Git sạch | CÓ (`git tag -l pass-T32`, [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md), [reports/RR_T33.md](file:///home/hanyuihanawa/VLSI/alu4/reports/RR_T33.md)) | Không có file rác `.ext`, commit sạch mốc T33 |

## 6. Lỗi / cảnh báo (nguyên văn)
Trong quá trình xác minh ban đầu:
1. Ban đầu Magic báo 2 lỗi DRC `Local interconnect spacing < 0.17um (li.3)` tại hộp $[2.040, 1.005, 2.210, 1.025]\ \mu\text{m}$.
   - Nguyên nhân: `locali` của PMOS Drain Mp2 kéo xuống $Y = 1.175\ \mu\text{m}$, trong khi `locali` của NMOS Source Mn2 kéo lên $Y = 1.025\ \mu\text{m}$. Khoảng hở chỉ đạt $1.175 - 1.025 = 0.150\ \mu\text{m} < 0.170\ \mu\text{m}$.
   - Khắc phục: Đưa `mcon` của Drain Mp2 lên cao độ $Y \in [1.265, 1.435]\ \mu\text{m}$ (đồng mức với mcon Drain NMOS) và rút ngắn đáy locali về $Y = 1.240\ \mu\text{m}$. Khoảng hở nâng lên $1.240 - 1.025 = 0.215\ \mu\text{m} \ge 0.170\ \mu\text{m}$.
   - Kết quả: DRC sạch hoàn toàn 0 lỗi.
2. Trong `cell_nor2_lvs.rpt` có cảnh báo chuẩn của Netgen đối với linh kiện cơ sở PDK (`placeholder, treated as a black box`), hoàn toàn bình thường.

## 7. Điều chưa chắc / cần hỏi
Không có. Toàn bộ hình học, DRC và LVS đều đạt 100% yêu cầu.
*(Không tự phán quyết PASS. Phán quyết do Gemini.)*
