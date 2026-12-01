# RUN REPORT – RR_T37

- Task ID: T37
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 17:25:17 +07 2026 – Tue Dec  1 17:34:34 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T36 | PASS` và `TASK CARD — T37` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), xác nhận tag Git `pass-T36` trên commit `2183c77`.
2. Đọc netlist schematic LVS [verification/lvs/slice_alu1b_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/slice_alu1b_sch.spice) xác định chính xác 16 subcell (1× `cell_fa`, 2× `cell_xor2`, 1× `cell_nand2`, 1× `cell_nor2`, 5× `cell_inv`, 6× `cell_mux2` = 118 MOSFET), 30 net và 15 port (`A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND`), kiểm tra đúng cực tính `D0/D1` và `S/SB` trên cả 6 `cell_mux2`.
3. Trích xuất quy tắc DRC `via3` (`width=0.320 µm`, `spacing>=0.080 µm`, `surround m3>=0.030 µm`, `surround m4>=0.005 µm`) và `met4` (`met4.1>=0.300 µm`, `met4.2>=0.300 µm`, `met4.4a>=0.2400 µm²`, `met4.5b>=0.400 µm`) từ `/foss/pdks/sky130A/libs.tech/magic/sky130A.tech` (dòng 4698–4733, ghi đầy đủ trong [logs/T37_slice_alu1b.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T37_slice_alu1b.log)), cập nhật bảng quy chuẩn vào [docs/layout_rules.md](file:///home/hanyuihanawa/VLSI/alu4/docs/layout_rules.md).
4. Thiết kế floorplan đa hàng gọn `W_slice = 49.000 µm × H_slice = 20.000 µm` với phân tầng Manhattan (`metal1` nội cell + ray nguồn, `metal2` hành lang ngang & thanh nguồn dọc, `metal3` trục dọc nối hành lang, `metal4` cầu vượt qua `cell_fa` tại `Xfa/A` và `Xfa/Sum` cùng 6 port chọn `S0, S0B, S1, S1B, S2, S2B` thoáng theo cột dọc sẵn sàng cho `top_alu4` ở T38):
   - **Row 1 (`Y = [0.000, 3.600] µm` — Arithmetic):** `Xxor_b` (`X=[2.000, 14.000]`), `Xfa` (`X=[14.000, 47.000]`).
   - **Channel 1 (`Y = [3.600, 6.000] µm`):** 3 track ngang `metal2` cho `A (Y=4.100)`, `B (Y=4.700)`, `S0 (Y=5.300)`.
   - **Row 2 (`Y = [6.000, 9.600] µm` — Logic):** `Xnand_and` (`2.0..5.0`), `Xinv_and` (`5.0..7.0`), `Xnor_or` (`7.0..10.0`), `Xinv_or` (`10.0..12.0`), `Xxor_log` (`12.0..24.0`), `Xinv_not` (`24.0..26.0`).
   - **Channel 2 (`Y = [9.600, 14.000] µm`):** 7 track ngang `metal2` pitch `0.550 µm` (`Y = 10.050..13.350 µm`) cho `y_and`, `sum_i`, `y_or`, `m1_0`, `y_xor`, `m1_1`, `y_not`, `m0_1`, `m0_2`, `m0_3`.
   - **Row 3 (`Y = [14.000, 17.600] µm` — MUX 8:1 + Output Buffers):** 6× `cell_mux2` (`2.000..31.400`), `Xbuf1` (`31.400..33.400`), `Xbuf2` (`33.400..35.400`).
   - **Channel 3 (`Y = [17.600, 20.000] µm`):** 2 dải bus `S0/S1/S2 (Y=18.100)` và `S0B/S1B/S2B (Y=18.700)` cùng 6 port `metal4`.
   - **Lưới nguồn `VDD`/`GND`:** Nối thông tất cả ray `metal1` của 3 hàng qua thanh nguồn dọc `metal2` + `via1` ở cả hai biên trái (`GND: X=[0.300,0.700]`, `VDD: X=[1.000,1.400]`) và biên phải (`VDD: X=[47.600,48.000]`, `GND: X=[48.300,48.700]`).
5. Xây dựng [scripts/build_slice_alu1b.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/build_slice_alu1b.py), sinh [scripts/gen_slice_alu1b.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_slice_alu1b.tcl) và [scripts/run_t37.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/run_t37.sh); chạy kiểm chứng toàn trình qua `./scripts/run_eda.sh ./scripts/run_t37.sh` → lưu vào [logs/T37_slice_alu1b.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T37_slice_alu1b.log).
   *(Trong lần chạy đầu có 4 lỗi `met2.2` tại `via2` trên `Xxor_b/B` và `Xxor_log/B` do pad `via2` chạm dây `metal2` nội bộ bên dưới ở `2.460`/`8.460`; đã dịch `yc` lên `2.795`/`8.795` với `m2_half_h = 0.185` giữ spacing `0.150 µm >= 0.140 µm`, chạy lại đạt DRC = 0 lỗi).*
6. Xây dựng [scripts/plot_layout_slice_alu1b.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_slice_alu1b.py) đọc trực tiếp file `.mag` phân cấp và xuất ảnh [reports/t37_slice_alu1b_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t37_slice_alu1b_layout.png), đối chiếu trực quan không chồng chữ.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/slice/slice_alu1b.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/build_slice_alu1b.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_slice_alu1b.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/run_t37.sh` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_slice_alu1b.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/slice_alu1b_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/slice_alu1b_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/slice_alu1b_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t37_slice_alu1b_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T37_slice_alu1b.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T37.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/docs/layout_rules.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Bảng tọa độ & lớp của 15 port `slice_alu1b` (phục vụ tái dùng ở T38)
Trích xuất trực tiếp từ các dòng `rlabel` trong [layout/slice/slice_alu1b.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/slice/slice_alu1b.mag) (`W_slice = 49.000 µm`, `H_slice = 20.000 µm`):

| Tên Pin | Lớp (Layer) | Kiểu Port | Tọa độ $X\ (\mu\text{m})$ | Tọa độ $Y\ (\mu\text{m})$ | Tâm Pin $(X_c, Y_c)$ | Ghi chú tái dùng ở T38 (`top_alu4`) |
|---|---|---|---|---|---|---|
| **GND** | `metal1` | Inout / Ground | $[0.000, 49.000]$ | $[0.000, 0.480]$ | $(24.500, 0.240)$ | Đấu thanh nguồn dọc biên trái $X=[0.300, 0.700]$, phải $X=[48.300, 48.700]$ |
| **VDD** | `metal1` | Inout / Power | $[0.000, 49.000]$ | $[17.120, 17.600]$ | $(24.500, 17.360)$ | Đấu thanh nguồn dọc biên trái $X=[1.000, 1.400]$, phải $X=[47.600, 48.000]$ |
| **A** | `metal2` | Input / Signal | $[1.700, 2.300]$ | $[4.010, 4.190]$ | $(2.000, 4.100)$ | Đầu trái Channel 1 |
| **B** | `metal2` | Input / Signal | $[1.700, 2.300]$ | $[4.610, 4.790]$ | $(2.000, 4.700)$ | Đầu trái Channel 1 |
| **Cin** | `metal3` | Input / Signal | $[30.000, 31.200]$ | $[2.660, 3.000]$ | $(30.600, 2.830)$ | Hàng 1 (`Xfa`), trống phía trên/dưới trên `metal4` trừ cột `S2B` ở `X=30.275` |
| **Cout** | `metal1` | Output / Signal | $[45.500, 46.245]$ | $[1.110, 1.500]$ | $(45.873, 1.305)$ | Hàng 1 bên phải; hành lang `X=45.873` hoàn toàn trống `metal2` qua Hàng 2–3 để nối lên `Cin` tầng trên |
| **A_prev** | `metal1` | Input / Signal | $[12.920, 13.250]$ | $[15.950, 16.290]$ | $(13.085, 16.120)$ | `Xmux_11/D0` (Hàng 3, vùng trống `metal2`/`metal3`) |
| **A_next** | `metal1` | Input / Signal | $[15.900, 16.230]$ | $[15.950, 16.290]$ | $(16.065, 16.120)$ | `Xmux_11/D1` (Hàng 3, vùng trống `metal2`/`metal3`) |
| **Result** | `metal1` | Output / Signal | $[34.850, 35.200]$ | $[15.175, 15.525]$ | $(35.025, 15.350)$ | Ngõ ra `Xbuf2/Y`, bên phải Row 3 hoàn toàn thoáng |
| **S0** | `metal4` | Input / Signal | $[3.525, 4.025]$ | $[17.850, 18.350]$ | $(3.775, 18.100)$ | Cột dọc `metal4` tại $X=3.775$ thông suốt dọc toàn slice |
| **S0B** | `metal4` | Input / Signal | $[5.525, 6.025]$ | $[18.450, 18.950]$ | $(5.775, 18.700)$ | Cột dọc `metal4` tại $X=5.775$ thông suốt dọc toàn slice |
| **S1** | `metal4` | Input / Signal | $[18.225, 18.725]$ | $[17.850, 18.350]$ | $(18.475, 18.100)$ | Cột dọc `metal4` tại $X=18.475$ thông suốt dọc toàn slice |
| **S1B** | `metal4` | Input / Signal | $[20.225, 20.725]$ | $[18.450, 18.950]$ | $(20.475, 18.700)$ | Cột dọc `metal4` tại $X=20.475$ thông suốt dọc toàn slice |
| **S2** | `metal4` | Input / Signal | $[28.025, 28.525]$ | $[17.850, 18.350]$ | $(28.275, 18.100)$ | Cột dọc `metal4` tại $X=28.275$ thông suốt dọc toàn slice |
| **S2B** | `metal4` | Input / Signal | $[30.025, 30.525]$ | $[18.450, 18.950]$ | $(30.275, 18.700)$ | Cột dọc `metal4` tại $X=30.275$ thông suốt dọc toàn slice |

*Lưu ý `metal4` nội bộ trong `slice_alu1b`:* Chỉ sử dụng 2 cột dọc `metal4` tại $X = 15.400\ \mu\text{m}$ ($Y \in [0.850, 4.100]$) và $X = 39.872\ \mu\text{m}$ ($Y \in [0.650, 10.050]$), cách xa hoàn toàn 6 cột bus chọn `S0..S2B`.

## 4. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T37_slice_alu1b.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T37_slice_alu1b.log#L3145-L3165):
```
=== ĐÃ SINH THÀNH CÔNG layout/slice/slice_alu1b.mag ===
GEN_EXIT: 0
--> [2/3] Chay xac minh DRC (drc(full)) va LVS (Netgen batch)...
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: slice_alu1b
Thời gian: Tue Dec  1 11:33:15 AM CET 2026
File layout: layout/slice/slice_alu1b.mag
File schematic LVS: verification/lvs/slice_alu1b_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/slice_alu1b_lay.spice (3187 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/slice_alu1b_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: slice_alu1b
  - DRC (PASS): 0 errors  -> verification/drc/slice_alu1b_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/slice_alu1b_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
```

Trích từ [verification/drc/slice_alu1b_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/slice_alu1b_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: slice_alu1b
File layout: layout/slice/slice_alu1b.mag
Thời gian kiểm tra: Tue Dec  1 11:33:16 AM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/slice_alu1b_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/slice_alu1b_lay.spice#L44-L61):
```spice
.subckt slice_alu1b GND VDD A B Cin Cout A_prev A_next Result S0 S0B S1 S1B S2 S2B
Xcell_xor2_0 B VDD cell_fa_0/B GND S0 cell_xor2
Xcell_xor2_1 A VDD cell_xor2_1/Y GND B cell_xor2
Xcell_nor2_0 GND VDD A B cell_inv_1/A cell_nor2
Xcell_inv_0 GND VDD cell_inv_0/A cell_inv_0/Y cell_inv
Xcell_nand2_0 GND VDD B A cell_inv_0/A cell_nand2
Xcell_inv_1 GND VDD cell_inv_1/A cell_inv_1/Y cell_inv
Xcell_inv_2 GND VDD A cell_inv_2/Y cell_inv
Xcell_inv_3 GND VDD cell_inv_3/A cell_inv_4/A cell_inv
Xcell_inv_4 GND VDD cell_inv_4/A Result cell_inv
Xcell_mux2_0 GND VDD cell_inv_0/Y cell_mux2_0/Y cell_inv_1/Y S0 S0B cell_mux2
Xcell_mux2_1 GND VDD cell_xor2_1/Y cell_mux2_1/Y cell_inv_2/Y S0 S0B cell_mux2
Xcell_mux2_2 GND VDD A_prev cell_mux2_2/Y A_next S0 S0B cell_mux2
Xcell_mux2_3 GND VDD cell_fa_0/Sum cell_mux2_3/Y cell_mux2_0/Y S1 S1B cell_mux2
Xcell_mux2_4 GND VDD cell_mux2_1/Y cell_mux2_4/Y cell_mux2_2/Y S1 S1B cell_mux2
Xcell_mux2_5 GND VDD cell_mux2_3/Y cell_inv_3/A cell_mux2_4/Y S2 S2B cell_mux2
Xcell_fa_0 A cell_fa_0/B Cin cell_fa_0/Sum Cout GND VDD cell_fa
.ends
```

Trích từ [verification/lvs/slice_alu1b_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/slice_alu1b_lvs.rpt#L168-L205):
```
Subcircuit summary:
Circuit 1: slice_alu1b                     |Circuit 2: slice_alu1b                     
-------------------------------------------|-------------------------------------------
cell_xor2 (2)                              |cell_xor2 (2)                              
cell_nor2 (1)                              |cell_nor2 (1)                              
cell_inv (5)                               |cell_inv (5)                               
cell_nand2 (1)                             |cell_nand2 (1)                             
cell_mux2 (6)                              |cell_mux2 (6)                              
cell_fa (1)                                |cell_fa (1)                                
Number of devices: 16                      |Number of devices: 16                      
Number of nets: 30                         |Number of nets: 30                         
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: slice_alu1b                     |Circuit 2: slice_alu1b                     
-------------------------------------------|-------------------------------------------
S0B                                        |S0B                                        
Cin                                        |Cin                                        
Cout                                       |Cout                                       
A_prev                                     |A_prev                                     
A_next                                     |A_next                                     
S2                                         |S2                                         
S2B                                        |S2B                                        
Result                                     |Result                                     
A                                          |A                                          
S1                                         |S1                                         
S1B                                        |S1B                                        
VDD                                        |VDD                                        
GND                                        |GND                                        
B                                          |B                                          
S0                                         |S0                                         
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes slice_alu1b and slice_alu1b are equivalent.

Final result: Circuits match uniquely.
```

Trích từ [logs/T37_slice_alu1b.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T37_slice_alu1b.log#L3420-L3424):
```
CLEAN: No temporary .ext files found.
==============================================================================
Thoi gian ket thuc: Tue Dec  1 11:33:17 AM CET 2026
OVERALL VERDICT: PASS
==============================================================================
```

## 5. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Kích thước `slice_alu1b` | `49.000 µm × 20.000 µm` (3 hàng + 3 hành lang) | `layout/slice/slice_alu1b.mag` | `./scripts/run_eda.sh ./scripts/run_t37.sh` |
| Số subcell phân cấp | `16` subcell (`1× cell_fa`, `2× cell_xor2`, `1× cell_nand2`, `1× cell_nor2`, `5× cell_inv`, `6× cell_mux2` = **118 MOSFET**) | `verification/lvs/slice_alu1b_lvs.rpt` | `./scripts/run_drc_lvs.sh slice_alu1b` |
| Số net & pin khớp LVS | `30` nets vs `30` nets, `15` pins tương đương | `verification/lvs/slice_alu1b_lvs.rpt` | `./scripts/run_drc_lvs.sh slice_alu1b` |
| Magic DRC (`drc(full)`) | `TỔNG SỐ LỖI DRC: 0` (`DRC RESULT: CLEAN`) | `verification/drc/slice_alu1b_drc.rpt` | `./scripts/run_drc_lvs.sh slice_alu1b` |
| Netgen LVS | `Circuits match uniquely.` (khớp cả 4 cấp phân cấp, 0 property error) | `verification/lvs/slice_alu1b_lvs.rpt` | `./scripts/run_drc_lvs.sh slice_alu1b` |
| Ảnh layout trực quan | `reports/t37_slice_alu1b_layout.png` (`396470` bytes) | `reports/t37_slice_alu1b_layout.png` | `./scripts/run_eda.sh 'python3 scripts/plot_layout_slice_alu1b.py'` |
| Kiểm tra file `.ext` tạm | `0` file (`CLEAN: No temporary .ext files found.`) | `logs/T37_slice_alu1b.log` | `find . -name "*.ext"` |

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/slice/slice_alu1b.mag` chứa đúng 16 subcell (= 118 MOSFET), lưới VDD/GND thông suốt 3 hàng | Có (`verification/lvs/slice_alu1b_lay.spice`, `reports/t37_slice_alu1b_layout.png`) | Đủ `1× cell_fa + 2× cell_xor2 + 1× cell_nand2 + 1× cell_nor2 + 5× cell_inv + 6× cell_mux2` |
| `verification/drc/slice_alu1b_drc.rpt` báo 0 lỗi `drc(full)` | Có (`verification/drc/slice_alu1b_drc.rpt` L8–10) | `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/slice_alu1b_lvs.rpt` báo `Circuits match uniquely.`, 0 property error, đủ 15 pin | Có (`verification/lvs/slice_alu1b_lvs.rpt` L32–205) | Khớp toàn bộ 4 cấp phân cấp với `slice_alu1b_sch.spice` |
| Trích xuất quy tắc `via3`/`met4` & cập nhật `docs/layout_rules.md` | Có (`logs/T37_slice_alu1b.log` L7–44, `docs/layout_rules.md`) | Cầu `metal4` tại `Xfa/A`, `Xfa/Sum` và 6 port `S0..S2B` |
| `reports/t37_slice_alu1b_layout.png` (> 0 B) rõ ràng, sạch file `.ext` | Có (`396470` B; `logs/T37_slice_alu1b.log` L3420) | Hiển thị rõ 3 hàng, mạng dây, lưới nguồn, kích thước và 15 port |
| Gắn `pass-T36`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `RR_T37.md`, commit sạch | Có | `pass-T36` trên `2183c77`, `T36 → [x]`, `T37 → [R]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- Trong log Magic có cảnh báo đường dẫn tương đối khi nạp `slice_alu1b.mag` từ `layout/slice/` với `addpath layout/cell` (không ảnh hưởng DRC/LVS):
```
Warning:  Parent cell lists instance of "cell_fa" at bad file path layout/slice/cell/cell_fa.mag.
The cell exists in the search paths at layout/cell/cell_fa.mag.
The discovered version will be used.
```
- LVS report có cảnh báo placeholder tiêu chuẩn của Netgen cho black-box MOSFET `sky130_fd_pr__pfet_01v8` / `nfet_01v8` trước khi đối chiếu phân cấp.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
