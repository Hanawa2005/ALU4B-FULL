# RUN REPORT – RR_T36

- Task ID: T36
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Mon Nov 30 07:50:34 +07 2026 – Mon Nov 30 08:05:00 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận chỉ thị và phán quyết `VERDICT | T35 | PASS` cùng Task Card T36 vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md).
2. Gắn tag Git `pass-T35` trên commit T35: `git tag pass-T35 8f812dbb86994d408364caeae77f2cf46db13f8e`.
3. Đọc trước netlist schematic LVS [verification/lvs/cell_fa_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_fa_sch.spice) xác định chính xác sơ đồ kết nối 5 subcell:
   - **Xxor1 (cell_xor2)**: Ngõ vào `A, B`, ngõ ra `p` (p = A ⊕ B, tương đương 4× cell_nand2 = 16 MOSFET).
   - **Xxor2 (cell_xor2)**: Ngõ vào `p, Cin`, ngõ ra `Sum` (Sum = p ⊕ Cin = A ⊕ B ⊕ Cin, tương đương 4× cell_nand2 = 16 MOSFET).
   - **Xnand1 (cell_nand2)**: Ngõ vào `A, B`, ngõ ra `n1` (n1 = NAND(A, B), 4 MOSFET).
   - **Xnand2 (cell_nand2)**: Ngõ vào `p, Cin`, ngõ ra `n2` (n2 = NAND(p, Cin), 4 MOSFET).
   - **Xnand3 (cell_nand2)**: Ngõ vào `n1, n2`, ngõ ra `Cout` (Cout = NAND(n1, n2) = AB + (A ⊕ B)Cin, 4 MOSFET). Lưu ý cực tính: Pin 1 là Net n1, Pin 2 là Net n2 để khớp chính xác chuỗi NMOS nối tiếp trong `cell_nand2`.
   - Tổng cộng: 2× cell_xor2 (32 MOSFET) + 3× cell_nand2 (12 MOSFET) = **44 MOSFET**.
4. Phân tích hình học và thiết kế floorplan 1 hàng abutment chuẩn:
   - Chiều cao chuẩn pitch-matched: $H_{cell} = 3.600\ \mu\text{m}$.
   - Chiều rộng tổng: $W_{cell} = 12.000 + 3.000 + 12.000 + 3.000 + 3.000 = 33.000\ \mu\text{m}$.
   - Thứ tự bố trí 5 subcell:
     - $X \in [0.000, 12.000]\ \mu\text{m}$: `Xxor1` (12.000 µm)
     - $X \in [12.000, 15.000]\ \mu\text{m}$: `Xnand1` (3.000 µm)
     - $X \in [15.000, 27.000]\ \mu\text{m}$: `Xxor2` (12.000 µm)
     - $X \in [27.000, 30.000]\ \mu\text{m}$: `Xnand2` (3.000 µm)
     - $X \in [30.000, 33.000]\ \mu\text{m}$: `Xnand3` (3.000 µm)
   - Ray GND ($Y \in [0.000, 0.480]\ \mu\text{m}$), ray VDD ($Y \in [3.120, 3.600]\ \mu\text{m}$) và N-well ($Y \in [1.450, 3.600]\ \mu\text{m}$) nối liền mạch suốt $33.000\ \mu\text{m}$.
5. Hoạch định 4 track Metal3 ngang ($W=0.340\ \mu\text{m}$, spacing $0.320\ \mu\text{m}$ thỏa mãn `met3.1 \ge 0.300\ \mu\text{m}` và `met3.2 \ge 0.300\ \mu\text{m}`):
   - **Track 4 ($Y \in [2.660, 3.000]\ \mu\text{m}$)**:
     - Đoạn trái ($X \in [0.800, 13.265]\ \mu\text{m}$): **Net B**, nối Port B của `Xxor1` và Port B của `Xnand1` qua via2.
     - Đoạn phải ($X \in [16.000, 28.265]\ \mu\text{m}$): **Net Cin**, nối Port B của `Xxor2` và Port B của `Xnand2` qua via2.
     - Khoảng hở giữa hai phân đoạn: $16.000 - 13.265 = 2.735\ \mu\text{m} \gg 0.300\ \mu\text{m}$ (`met3.2`).
   - **Track 3 ($Y \in [2.000, 2.340]\ \mu\text{m}$)**:
     - **Net n1** ($X \in [13.200, 32.795]\ \mu\text{m}$): Nối từ Port Y của `Xnand1` ($X \in [13.500, 14.245]$) sang Port A của `Xnand3` ($X \in [32.395, 32.795]$).
   - **Track 2 ($Y \in [1.340, 1.680]\ \mu\text{m}$)**:
     - **Net p** ($X \in [12.200, 27.795]\ \mu\text{m}$): Nối từ Port Y của `Xxor1` sang Port A của `Xxor2` ($X \in [16.865, 17.265]$) và Port A của `Xnand2` ($X \in [27.395, 27.795]$). Dẫn qua đoạn Metal2 ở $Y \in [1.210, 1.470]\ \mu\text{m}$ tại $X \in [12.200, 12.600]\ \mu\text{m}$ trước khi lên via2 để tránh vi phạm khoảng cách `met3.2` với Track 1.
   - **Track 1 ($Y \in [0.680, 1.020]\ \mu\text{m}$)**:
     - Đoạn trái ($X \in [0.800, 14.795]\ \mu\text{m}$): **Net A**, nối Port A của `Xxor1` và Port A của `Xnand1` qua via2.
     - Đoạn phải ($X \in [28.670, 31.265]\ \mu\text{m}$): **Net n2**, nối Port Y của `Xnand2` ($X \in [28.500, 29.245]$) sang Port B của `Xnand3` ($X \in [30.865, 31.265]$).
     - Khoảng hở giữa hai phân đoạn: $28.670 - 14.795 = 13.875\ \mu\text{m} \gg 0.300\ \mu\text{m}$ (`met3.2`).
6. Viết script Tcl [scripts/gen_cell_fa.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_fa.tcl) và script chạy tự động [scripts/run_t36.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/run_t36.sh).
7. Thực thi kiểm tra tự động DRC và LVS qua:
   `./scripts/run_eda.sh ./scripts/run_t36.sh`  
   Lưu toàn bộ log thực thi vào [logs/T36_cell_fa.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T36_cell_fa.log).
8. Xây dựng script Python [scripts/plot_layout_cell_fa.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_fa.py) đọc [layout/cell/cell_fa.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_fa.mag) và xuất ảnh trực quan [reports/t36_cell_fa_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t36_cell_fa_layout.png).
9. Lập bảng tọa độ & lớp của 7 pin để tái dùng ở T37, dọn sạch workspace không còn file `.ext`, cập nhật [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git sạch.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_fa.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_fa.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/run_t36.sh` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_fa.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_fa_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_fa_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_fa_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t36_cell_fa_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T36_cell_fa.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T36.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Bảng tọa độ & lớp của các chân cell_fa (phục vụ tái dùng ở T37)
Tọa độ trích xuất trực tiếp từ [layout/cell/cell_fa.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_fa.mag):

| Tên Pin | Lớp (Layer) | Kiểu Port | Tọa độ X ($\mu\text{m}$) | Tọa độ Y ($\mu\text{m}$) | Tọa độ tâm Pin ($X_c, Y_c$) |
|---|---|---|---|---|---|
| **GND** | `metal1` | Inout / Ground | $[0.000, 33.000]$ | $[0.000, 0.480]$ | $(16.500, 0.240)\ \mu\text{m}$ |
| **VDD** | `metal1` | Inout / Power | $[0.000, 33.000]$ | $[3.120, 3.600]$ | $(16.500, 3.360)\ \mu\text{m}$ |
| **A** | `metal3` | Input / Signal | $[0.800, 2.000]$ | $[0.680, 1.020]$ | $(1.400, 0.850)\ \mu\text{m}$ |
| **B** | `metal3` | Input / Signal | $[0.800, 2.000]$ | $[2.660, 3.000]$ | $(1.400, 2.830)\ \mu\text{m}$ |
| **Cin** | `metal3` | Input / Signal | $[16.000, 17.200]$ | $[2.660, 3.000]$ | $(16.600, 2.830)\ \mu\text{m}$ |
| **Sum** | `metal1` | Output / Signal | $[25.500, 26.245]$ | $[1.110, 1.500]$ | $(25.872, 1.305)\ \mu\text{m}$ |
| **Cout** | `metal1` | Output / Signal | $[31.500, 32.245]$ | $[1.110, 1.500]$ | $(31.872, 1.305)\ \mu\text{m}$ |

*Ghi chú cho T37:*
- Các chân ngõ vào `A, B` nằm ở đầu trái cell ($X \approx 1.400\ \mu\text{m}$) trên Metal3 Track 1 và Track 4, cực kỳ thuận tiện để nối với bus A, B từ `cell_inv` hoặc bus ngoài.
- Chân carry vào `Cin` nằm ở giữa cell ($X \approx 16.600\ \mu\text{m}$) trên Metal3 Track 4, thuận tiện đấu với đường carry ripple từ bit trước.
- Hai chân ngõ ra `Sum` và `Cout` nằm trên Metal1 ở độ cao $Y \approx 1.305\ \mu\text{m}$, hoàn toàn không bị vướng Metal3, sẵn sàng đưa vào ngõ vào của MUX kết quả ở `slice_alu1b`.

## 4. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T36_cell_fa.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T36_cell_fa.log#L392-L411):
```
=== ĐÃ SINH THÀNH CÔNG layout/cell/cell_fa.mag ===
GEN_EXIT: 0
--> [2/3] Chay xac minh DRC (drc(full)) va LVS (Netgen batch)...
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: cell_fa
Thời gian: Mon Nov 30 02:00:56 AM CET 2026
File layout: layout/cell/cell_fa.mag
File schematic LVS: verification/lvs/cell_fa_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/cell_fa_lay.spice (1216 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/cell_fa_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_fa
  - DRC (PASS): 0 errors  -> verification/drc/cell_fa_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_fa_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
```

Trích từ [verification/drc/cell_fa_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_fa_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: cell_fa
File layout: layout/cell/cell_fa.mag
Thời gian kiểm tra: Mon Nov 30 02:00:56 AM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/cell_fa_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_fa_lay.spice#L1-L26):
```spice
* NGSPICE file created from cell_fa.ext - technology: sky130A

.subckt cell_nand2 GND VDD B A Y
X0 Y B VDD VDD sky130_fd_pr__pfet_01v8 ad=0.1386 pd=1.17 as=0.2772 ps=2.34 w=0.84 l=0.15
X1 VDD A Y VDD sky130_fd_pr__pfet_01v8 ad=0.2856 pd=2.36 as=0.1386 ps=1.17 w=0.84 l=0.15
X2 a_296_130# B GND GND sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1386 ps=1.5 w=0.42 l=0.15
X3 Y A a_296_130# GND sky130_fd_pr__nfet_01v8 ad=0.1428 pd=1.52 as=0.0693 ps=0.75 w=0.42 l=0.15
.ends

.subckt cell_xor2 A Y VDD GND B
Xcell_nand2_0 GND VDD B A cell_nand2_2/A cell_nand2
Xcell_nand2_1 GND VDD cell_nand2_2/A A cell_nand2_3/A cell_nand2
Xcell_nand2_2 GND VDD B cell_nand2_2/A cell_nand2_3/B cell_nand2
Xcell_nand2_3 GND VDD cell_nand2_3/B cell_nand2_3/A Y cell_nand2
.ends

.subckt cell_fa GND VDD A B Cin Sum Cout
Xcell_xor2_0 A cell_xor2_1/A VDD GND B cell_xor2
Xcell_xor2_1 cell_xor2_1/A Sum VDD GND Cin cell_xor2
Xcell_nand2_0 GND VDD B A cell_nand2_2/A cell_nand2
Xcell_nand2_1 GND VDD Cin cell_xor2_1/A cell_nand2_2/B cell_nand2
Xcell_nand2_2 GND VDD cell_nand2_2/B cell_nand2_2/A Cout cell_nand2
.ends
```

Trích từ [verification/lvs/cell_fa_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_fa_lvs.rpt#L65-L104):
```
Subcircuit summary:
Circuit 1: cell_fa                         |Circuit 2: cell_fa                         
-------------------------------------------|-------------------------------------------
cell_xor2 (2)                              |cell_xor2 (2)                              
cell_nand2 (3)                             |cell_nand2 (3)                             
Number of devices: 5                       |Number of devices: 5                       
Number of nets: 10                         |Number of nets: 10                         
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_fa                         |Circuit 2: cell_fa                         
-------------------------------------------|-------------------------------------------
Sum                                        |Sum                                        
Cout                                       |Cout                                       
VDD                                        |VDD                                        
GND                                        |GND                                        
A                                          |A                                          
B                                          |B                                          
Cin                                        |Cin                                        
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_fa and cell_fa are equivalent.

Final result: Circuits match uniquely.
.
```

Trích dòng kiểm tra dọn dẹp file .ext tạm từ [logs/T36_cell_fa.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T36_cell_fa.log#L523-L527):
```
CLEAN: No temporary .ext files found.
==============================================================================
Thoi gian ket thuc: Mon Nov 30 02:00:57 AM CET 2026
OVERALL VERDICT: PASS
==============================================================================
```

## 5. So sánh với spec & tiêu chí PASS
| Tiêu chí | Spec / Yêu cầu | Kết quả thực tế đo được | Đánh giá |
|---|---|---|---|
| Cấu trúc cell | Phân cấp từ 2× cell_xor2 + 3× cell_nand2 (44 MOSFET) | Đúng 2× cell_xor2 + 3× cell_nand2 (44 MOSFET) | ĐẠT |
| Chiều cao chuẩn ($H_{cell}$) | $3.600\ \mu\text{m}$ (đồng bộ với toàn bộ cell) | $Y \in [0.000, 3.600]\ \mu\text{m}$ ($H = 3.600\ \mu\text{m}$) | ĐẠT |
| Chiều rộng cell ($W_{cell}$) | Abutment 1 hàng gọn gàng | $X \in [0.000, 33.000]\ \mu\text{m}$ ($W = 33.000\ \mu\text{m}$) | ĐẠT |
| Liền mạch ray nguồn & well | Ray VDD/GND và N-well chạy suốt chiều rộng | Ray VDD ($0.480\ \mu\text{m}$), GND ($0.480\ \mu\text{m}$), N-well nối liền suốt 33.000 µm | ĐẠT |
| Magic DRC (drc(full)) | 0 lỗi DRC trên toàn bộ cell | `TỔNG SỐ LỖI DRC: 0` (`cell_fa_drc.rpt`) | ĐẠT |
| Netgen LVS | `Circuits match uniquely.`, 0 property error | `Final result: Circuits match uniquely.` (`cell_fa_lvs.rpt`) | ĐẠT |
| Danh sách pin LVS | Đủ 7 chân tương đương (Sum, Cout, VDD, GND, A, B, Cin) | Khớp hoàn toàn 7 chân tương đương | ĐẠT |
| Ảnh trực quan layout | `reports/t36_cell_fa_layout.png` (> 0 bytes) | 695,903 bytes, phân màu rõ 5 subcell, Metal3, Via2 và 7 port | ĐẠT |
| Dọn dẹp file tạm | Không còn file `.ext` trong workspace | `CLEAN: No temporary .ext files found.` | ĐẠT |

## 6. Nhận xét kỹ thuật & việc tiếp theo
- Thiết kế layout phân cấp `cell_fa` 44 MOSFET theo bố cục abutment 1 hàng đạt kích thước gọn gàng $33.000 \times 3.600\ \mu\text{m}$, bảo đảm tuyệt đối tính đồng bộ về chiều cao chuẩn $H_{cell} = 3.600\ \mu\text{m}$ với tất cả các tế bào khác trong thư viện (`cell_inv`, `cell_nand2`, `cell_nor2`, `cell_xor2`, `cell_mux2`).
- 4 track Metal3 ngang được hoạch định với khoảng cách an toàn $0.320\ \mu\text{m} > 0.300\ \mu\text{m}$ (`met3.2`), kết hợp chia đoạn (track-sharing) thông minh cho cặp Net B / Cin (Track 4) và Net A / n2 (Track 1) giúp tiết kiệm diện tích và không cần sử dụng đến lớp Metal4.
- Điểm tiếp cận các pin tín hiệu `A, B, Cin, Sum, Cout` rất thông thoáng, sẵn sàng cho việc tích hợp vào `slice_alu1b` ở T37.
- **Task tiếp theo**: Chờ Gemini phán quyết `VERDICT | T36 | PASS` để chuyển sang **T37** — Thiết kế layout cho `slice_alu1b` (1-bit ALU slice bao gồm Full Adder, MUX chọn ngõ ra, Logic AND/OR/XOR/NOT) và xác minh DRC & LVS.
