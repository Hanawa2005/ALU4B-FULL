# RUN REPORT – RR_T35

- Task ID: T35
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 19:19:22 +07 2026 – Sun Nov 29 19:46:00 +07 2026
- Commit git: `d68054c` ("T35: layout cell_mux2 TG dat DRC 0 loi va Netgen LVS match uniquely", 14 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận chỉ thị và phán quyết `VERDICT | T34 | PASS` cùng Task Card T35 vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md).
2. Gắn tag Git `pass-T34` trên commit T34: `git tag pass-T34 1077f67f14f5c8076d3e955d3094abdcf8a93dd7`.
3. Đọc trước netlist schematic LVS [verification/lvs/cell_mux2_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_sch.spice) xác định cực tính gate của 2 Transmission Gate:
   - **TG0 (D0 ↔ Y, dẫn khi S=0, SB=1)**: PMOS `XMp0` có gate `S` (W=0.84 µm, L=0.15 µm, bulk VDD), NMOS `XMn0` có gate `SB` (W=0.42 µm, L=0.15 µm, bulk GND).
   - **TG1 (D1 ↔ Y, dẫn khi S=1, SB=0)**: PMOS `XMp1` có gate `SB` (W=0.84 µm, L=0.15 µm, bulk VDD), NMOS `XMn1` có gate `S` (W=0.42 µm, L=0.15 µm, bulk GND).
4. Phân tích Euler path, bố cục hình học và chia sẻ khuếch tán:
   - `pdiff` ($Y \in [1.700, 2.540]\ \mu\text{m}$, Wp = 0.840 µm): `D0 — [Gate S] — Y — [Gate SB] — D1`.
   - `ndiff` ($Y \in [0.650, 1.070]\ \mu\text{m}$, Wn = 0.420 µm): `D0 — [Gate SB] — Y — [Gate S] — D1`.
   - Cực D0, Y, D1 thẳng hàng dọc giữa PMOS và NMOS, nối bằng dải `locali` (li1) dọc.
   - Cắt rời thanh poly giữa NMOS ($Y \in [0.520, 1.200]\ \mu\text{m}$) và PMOS ($Y \in [1.570, 2.670]\ \mu\text{m}$) với khoảng hở $1.570 - 1.200 = 0.370\ \mu\text{m} \ge 0.210\ \mu\text{m}$ (`poly.2`).
   - Nối chéo cặp gate S và SB:
     - **Net S (Metal1)**: Chạy ngang ở $Y \in [1.660, 1.800]\ \mu\text{m}$, nối từ pad PMOS Left Gate ($X \in [1.700, 1.850]$) sang pad NMOS Right Gate ($X \in [3.125, 3.425]$).
     - **Net SB (Metal2 qua Via1)**: Từ pad NMOS Left Gate ($X \in [2.145, 2.405]$) nhảy qua `via1` lên `metal2`, chạy dọc lên $Y = 2.960\ \mu\text{m}$, rẽ ngang sang pad PMOS Right Gate ($X \in [3.615, 3.935]$) rồi hạ xuống `metal1` qua `via1`, tránh hoàn toàn giao cắt với Net S.
   - Tích hợp Substrate tap (P-tap nối ray GND) và Well tap (N-tap nối ray VDD) ở bên trái cell ($X \in [0.200, 0.700]\ \mu\text{m}$) bảo đảm bulk độc lập khi trích xuất LVS.
   - Ray GND ($Y \in [0.000, 0.480]$), ray VDD ($Y \in [3.120, 3.600]$) và N-well ($Y \in [1.450, 3.600]$) phủ suốt $X \in [0.000, 4.900]\ \mu\text{m}$, kích thước tế bào gọn $W_{cell} = 4.900\ \mu\text{m} \times H_{cell} = 3.600\ \mu\text{m}$.
5. Viết script Tcl [scripts/gen_cell_mux2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl) và script chạy tự động [scripts/run_t35.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/run_t35.sh).
6. Tinh chỉnh các tham số hình học loại bỏ triệt để 3 lỗi DRC ban đầu:
   - Sửa đỉnh pad metal1 PMOS Right Gate thành $Y = 2.980\ \mu\text{m}$ (overlap contact mcon đạt đúng $0.030\ \mu\text{m}$ thỏa `met1.4`, khoảng hở tới ray VDD đạt $0.140\ \mu\text{m}$ thỏa `met1.2`).
   - Sửa đỉnh pad metal1 NMOS Left Gate thành $Y = 1.510\ \mu\text{m}$ (overlap via1 đạt $0.030\ \mu\text{m}$ thỏa `via.4a`, overlap đáy $0.060\ \mu\text{m}$ thỏa `via.5a`).
   - Bố trí đường ngang Net S tại $Y \in [1.660, 1.800]\ \mu\text{m}$ (cách pad metal1 NMOS Left Gate $0.150\ \mu\text{m} > 0.140\ \mu\text{m}$ thỏa `met1.2`, cách pad Port Y $0.150\ \mu\text{m} > 0.140\ \mu\text{m}$ thỏa `met1.2`).
7. Thực thi kiểm tra tự động DRC và LVS qua:
   `./scripts/run_eda.sh ./scripts/run_t35.sh`  
   Lưu toàn bộ log thực thi vào [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log).
8. Xây dựng script Python [scripts/plot_layout_cell_mux2.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_mux2.py) đọc [layout/cell/cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) và xuất ảnh trực quan [reports/t35_cell_mux2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t35_cell_mux2_layout.png).
9. Lập bảng tọa độ & lớp của 7 pin để tái dùng ở T37, dọn sạch workspace không còn file `.ext`, cập nhật [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git sạch.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/run_t35.sh` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_mux2.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_mux2_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t35_cell_mux2_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T35.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Bảng tọa độ & lớp của các chân cell_mux2 (phục vụ tái dùng ở T37)
Tọa độ trích xuất trực tiếp từ [layout/cell/cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag):

| Tên Pin | Lớp (Layer) | Kiểu Port | Tọa độ X ($\mu\text{m}$) | Tọa độ Y ($\mu\text{m}$) | Tọa độ tâm Pin ($X_c, Y_c$) |
|---|---|---|---|---|---|
| **GND** | `metal1` | Inout / Ground | $[0.000, 4.900]$ | $[0.000, 0.480]$ | $(2.450, 0.240)\ \mu\text{m}$ |
| **VDD** | `metal1` | Inout / Power | $[0.000, 4.900]$ | $[3.120, 3.600]$ | $(2.450, 3.360)\ \mu\text{m}$ |
| **D0** | `metal1` | Input / Signal | $[1.120, 1.450]$ | $[1.950, 2.290]$ | $(1.285, 2.120)\ \mu\text{m}$ |
| **Y** | `metal1` | Output / Signal | $[2.620, 2.950]$ | $[1.950, 2.290]$ | $(2.785, 2.120)\ \mu\text{m}$ |
| **D1** | `metal1` | Input / Signal | $[4.100, 4.430]$ | $[1.950, 2.290]$ | $(4.265, 2.120)\ \mu\text{m}$ |
| **S** | `metal1` | Input / Signal | $[1.625, 1.925]$ | $[2.680, 2.980]$ | $(1.775, 2.830)\ \mu\text{m}$ |
| **SB** | `metal2` | Input / Signal | $[3.615, 3.935]$ | $[2.640, 2.980]$ | $(3.775, 2.810)\ \mu\text{m}$ |

*Ghi chú cho T37:* Các pin ngõ vào/ra D0, Y, D1 đều nằm ở cao độ $Y \approx 2.120\ \mu\text{m}$ trên `metal1`, rất thoáng và dễ tiếp cận từ 2 phía; pin điều khiển `S` trên `metal1` và `SB` trên `metal2` ở dải trên ($Y \approx 2.820\ \mu\text{m}$) cho phép đi dây bus chọn mà không bị xung đột tầng kim loại.

## 4. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L427-L447):
```
=== ĐÃ SINH THÀNH CÔNG layout/cell/cell_mux2.mag ===
GEN_EXIT: 0
--> [2/3] Chay xac minh DRC (drc(full)) va LVS (Netgen batch)...
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: cell_mux2
Thời gian: Sun Nov 29 01:44:02 PM CET 2026
File layout: layout/cell/cell_mux2.mag
File schematic LVS: verification/lvs/cell_mux2_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/cell_mux2_lay.spice (463 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/cell_mux2_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_mux2
  - DRC (PASS): 0 errors  -> verification/drc/cell_mux2_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_mux2_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
```

Trích từ [verification/drc/cell_mux2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_mux2_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: cell_mux2
File layout: layout/cell/cell_mux2.mag
Thời gian kiểm tra: Sun Nov 29 01:44:02 PM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/cell_mux2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lay.spice#L1-L10):
```spice
* NGSPICE file created from cell_mux2.ext - technology: sky130A

.subckt cell_mux2 GND VDD D0 Y D1 S SB
X0 D1 SB Y VDD sky130_fd_pr__pfet_01v8 ad=0.6048 pd=3.12 as=0.777 ps=2.69 w=0.84 l=0.15
X1 D1 S Y GND sky130_fd_pr__nfet_01v8 ad=0.3024 pd=2.28 as=0.3885 ps=2.27 w=0.42 l=0.15
X2 Y S D0 VDD sky130_fd_pr__pfet_01v8 ad=0.777 pd=2.69 as=0.6048 ps=3.12 w=0.84 l=0.15
X3 Y SB D0 GND sky130_fd_pr__nfet_01v8 ad=0.3885 pd=2.27 as=0.3024 ps=2.28 w=0.42 l=0.15
.ends
```

Trích từ [verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L32-L59):
```
Subcircuit summary:
Circuit 1: cell_mux2                       |Circuit 2: cell_mux2                       
-------------------------------------------|-------------------------------------------
sky130_fd_pr__pfet_01v8 (2)                |sky130_fd_pr__pfet_01v8 (2)                
sky130_fd_pr__nfet_01v8 (2)                |sky130_fd_pr__nfet_01v8 (2)                
Number of devices: 4                       |Number of devices: 4                       
Number of nets: 7                          |Number of nets: 7                          
---------------------------------------------------------------------------------------
Resolving symmetries by property value.
Resolving symmetries by pin name.
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_mux2                       |Circuit 2: cell_mux2                       
-------------------------------------------|-------------------------------------------
Y                                          |Y                                          
VDD                                        |VDD                                        
S                                          |S                                          
SB                                         |SB                                         
GND                                        |GND                                        
D0                                         |D0                                         
D1                                         |D1                                         
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_mux2 and cell_mux2 are equivalent.

Final result: Circuits match uniquely.
.
```

Trích từ [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L501-L505):
```
CLEAN: No temporary .ext files found.
==============================================================================
Thoi gian ket thuc: Sun Nov 29 01:44:03 PM CET 2026
OVERALL VERDICT: PASS
==============================================================================
```

## 5. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Mã thoát tạo layout | `GEN_EXIT: 0` | [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L428) | `./scripts/run_eda.sh ./scripts/run_t35.sh` |
| Mã thoát xác minh DRC/LVS | `VERIFY_EXIT: 0` | [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L447) | `./scripts/run_eda.sh ./scripts/run_t35.sh` |
| Tổng số lỗi DRC (drc(full)) | `0` | [verification/drc/cell_mux2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_mux2_drc.rpt#L8) | `./scripts/run_drc_lvs.sh cell_mux2` |
| Kết quả LVS tổng thể | `Circuits match uniquely.` | [verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L58) | `netgen -batch lvs ...` |
| Số thiết bị mạch 1 vs 2 | 4 MOSFETs vs 4 MOSFETs (2 PMOS + 2 NMOS) | [verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L35-L37) | `netgen -batch lvs ...` |
| Số net mạch 1 vs 2 | 7 nets vs 7 nets | [verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L38) | `netgen -batch lvs ...` |
| Danh sách pin khớp LVS | `Y, VDD, S, SB, GND, D0, D1` (Cell pin lists are equivalent) | [verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L45-L55) | `netgen -batch lvs ...` |
| Chiều cao chuẩn tế bào | $H_{cell} = 3.600\ \mu\text{m}$ ($Y \in [0.000, 3.600]$) | [layout/cell/cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) | Magic layout coordinates |
| Chiều rộng tế bào | $W_{cell} = 4.900\ \mu\text{m}$ ($X \in [0.000, 4.900]$) | [layout/cell/cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) | Magic layout coordinates |
| Tọa độ ray nguồn GND | $Y \in [0.000, 0.480]\ \mu\text{m}$, phủ suốt $X \in [0.000, 4.900]$ | [scripts/gen_cell_mux2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl#L17), [cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) | `magic` |
| Tọa độ ray nguồn VDD | $Y \in [3.120, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 4.900]$ | [scripts/gen_cell_mux2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl#L25), [cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) | `magic` |
| Tọa độ vùng N-well | $Y \in [1.450, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 4.900]$ | [scripts/gen_cell_mux2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl#L36), [cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag) | `magic` |
| PMOS trích xuất từ layout | 2× `sky130_fd_pr__pfet_01v8 w=0.84 l=0.15`, bulk VDD | [verification/lvs/cell_mux2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lay.spice#L4-L6) | `ext2spice lvs` |
| NMOS trích xuất từ layout | 2× `sky130_fd_pr__nfet_01v8 w=0.42 l=0.15`, bulk GND | [verification/lvs/cell_mux2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lay.spice#L5-L7) | `ext2spice lvs` |
| Kích thước ảnh trực quan | `572314 bytes` (> 0 B) | [reports/t35_cell_mux2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t35_cell_mux2_layout.png) | `python3 scripts/plot_layout_cell_mux2.py` |
| Rác file `.ext` trong workspace | `0` (Clean) | [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L501) | `find . -name "*.ext"` |

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/cell/cell_mux2.mag` tuân thủ đúng chuẩn $H_{cell} = 3.600\ \mu\text{m}$ và bảng tọa độ Y trong `docs/layout_rules.md` §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment) | CÓ ([layout/cell/cell_mux2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_mux2.mag), [scripts/gen_cell_mux2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_mux2.tcl), [reports/t35_cell_mux2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t35_cell_mux2_layout.png)) | $H_{cell} = 3.600\ \mu\text{m}, W_{cell} = 4.900\ \mu\text{m}$; VDD $[3.12, 3.60]$, GND $[0.00, 0.48]$, N-well $[1.45, 3.60]$ phủ suốt $X \in [0, 4.900]\ \mu\text{m}$. Khoảng cách tới biên phải: diff $0.330\ \mu\text{m} \ge 0.135\ \mu\text{m}$, poly $1.050\ \mu\text{m} \ge 0.105\ \mu\text{m}$, metal1 $0.470\ \mu\text{m} \ge 0.070\ \mu\text{m}$ |
| `verification/drc/cell_mux2_drc.rpt` báo 0 lỗi DRC ở chế độ `drc(full)` | CÓ ([verification/drc/cell_mux2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_mux2_drc.rpt#L8-L10), [logs/T35_cell_mux2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T35_cell_mux2.log#L437)) | Báo cáo ghi nhận: `TỔNG SỐ LỖI DRC: 0`, `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/cell_mux2_lay.spice` trích đúng 4 MOSFET (2× `pfet_01v8` W=0.84 L=0.15 bulk VDD, 2× `nfet_01v8` W=0.42 L=0.15 bulk GND) | CÓ ([verification/lvs/cell_mux2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lay.spice#L4-L7)) | Khớp 100% cấu hình mạch TG, kích thước và chân nối cực thân |
| `verification/lvs/cell_mux2_lvs.rpt` báo `Circuits match uniquely.` với 0 property error và đủ 7 pin tương đương (`D0, D1, S, SB, Y, VDD, GND`) | CÓ ([verification/lvs/cell_mux2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L42), [L55](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L55), [L58](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_mux2_lvs.rpt#L58)) | Khớp duy nhất cả netlist thiết bị lẫn 7 chân con `Y, VDD, S, SB, GND, D0, D1` |
| `reports/t35_cell_mux2_layout.png` tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan; không còn file .ext tạm | CÓ ([reports/t35_cell_mux2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t35_cell_mux2_layout.png) kích thước 572,314 bytes) | Thể hiện đầy đủ 10 lớp, kích thước cell, 4 MOSFET TG, nhãn 7 pin và các đường đi dây S/SB |
| Đã gắn tag `pass-T34`, cập nhật `TASKS.md` (T34 → [x], T35 → [R]), `STATE.md`, `CHANGELOG.md`, `reports/RR_T35.md` và commit Git sạch | CÓ (`git tag -l pass-T34`, [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md), [reports/RR_T35.md](file:///home/hanyuihanawa/VLSI/alu4/reports/RR_T35.md)) | Không có file rác `.ext`, commit sạch mốc T35 |

## 7. Lỗi / cảnh báo (nguyên văn)
Trong quá trình hoàn thiện layout:
1. Ban đầu xuất hiện 3 lỗi DRC:
   - `Metal1 overlap of local interconnect contact < 0.03um (met1.4)` tại pad PMOS Right Gate do đỉnh metal1 đặt ở $Y = 2.975\ \mu\text{m}$ (overlap chỉ đạt $0.025\ \mu\text{m}$). Khắc phục: Nâng lên $Y = 2.980\ \mu\text{m}$ (overlap đạt $0.030\ \mu\text{m}$ thỏa `met1.4`, khoảng cách tới ray VDD đạt $0.140\ \mu\text{m}$ thỏa `met1.2`).
   - 2 lỗi `Metal1 spacing < 0.14um (met1.2)` giữa pad NMOS Left Gate ($Y_{max} = 1.540\ \mu\text{m}$) và đường ngang Net S ($Y_{min} = 1.650\ \mu\text{m}$) có khoảng hở chỉ $0.110\ \mu\text{m}$. Khắc phục: Hạ đỉnh pad metal1 NMOS Left Gate xuống $Y = 1.510\ \mu\text{m}$ và nâng đường ngang Net S lên $Y \in [1.660, 1.800]\ \mu\text{m}$ (khoảng hở mở rộng lên $0.150\ \mu\text{m} > 0.140\ \mu\text{m}$).
   - Kết quả: Đạt 0 lỗi DRC trên `drc(full)`.
2. Trong `cell_mux2_lvs.rpt` có cảnh báo chuẩn của Netgen đối với linh kiện cơ sở PDK (`placeholder, treated as a black box`), hoàn toàn bình thường.

## 8. Điều chưa chắc / cần hỏi
Không có. Toàn bộ hình học, DRC và LVS đều đạt 100% yêu cầu.
*(Không tự phán quyết PASS. Phán quyết do Gemini.)*
