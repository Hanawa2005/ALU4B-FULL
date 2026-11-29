# RUN REPORT – RR_T34

- Task ID: T34
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 18:33:03 +07 2026 – Sun Nov 29 18:46:00 +07 2026
- Commit git: `1077f676451a660a9f5d1eeb2260ff2e4b370e5b` ("T34: layout cell_xor2 dat DRC 0 loi va Netgen LVS match uniquely", 15 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Ghi nhận chỉ thị và phán quyết `VERDICT | T33 | PASS` cùng Task Card T34 vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md).
2. Gắn tag Git `pass-T33` trên commit T33:
   `git tag pass-T33 ce7a237d7874a201909d798b5d17e7853122e974`
3. Cập nhật nhẹ hàm `cleanup()` trong [scripts/run_drc_lvs.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/run_drc_lvs.sh) để dọn sạch toàn bộ file `.ext` tạm của cả cell cha lẫn các subcell (`rm -f ./*.ext layout/cell/*.ext layout/slice/*.ext layout/top/*.ext`) khi xác minh layout phân cấp.
4. Đọc kiểm tra netlist schematic LVS [verification/lvs/cell_xor2_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_sch.spice) xác định chính xác cấu trúc kết nối 4 cổng `cell_nand2`:
   - `X1 A B net1 VDD GND cell_nand2` (Inst 0 tại $X=0.000\ \mu\text{m}$)
   - `X2 A net1 net2 VDD GND cell_nand2` (Inst 1 tại $X=3.000\ \mu\text{m}$)
   - `X3 net1 B net3 VDD GND cell_nand2` (Inst 2 tại $X=6.000\ \mu\text{m}$)
   - `X4 net2 net3 Y VDD GND cell_nand2` (Inst 3 tại $X=9.000\ \mu\text{m}$)
5. Thiết kế quy hoạch mặt bằng phân cấp (hierarchical floorplan) & phân tầng kim loại cho `cell_xor2`:
   - Đặt 4 instance `cell_nand2` liền kề (abutment) trên 1 hàng chuẩn $H_{cell} = 3.600\ \mu\text{m}$, tổng kích thước $W_{cell} = 12.000\ \mu\text{m} \times H_{cell} = 3.600\ \mu\text{m}$.
   - Ray `GND` ($Y \in [0.000, 0.480]\ \mu\text{m}$), `VDD` ($Y \in [3.120, 3.600]\ \mu\text{m}$) và `nwell` ($Y \in [1.450, 3.600]\ \mu\text{m}$) tự động liền mạch suốt $X \in [0.000, 12.000]\ \mu\text{m}$.
   - Khắc phục bài toán không phẳng (non-planar graph crossing) bằng phân tầng kim loại chuẩn công nghiệp:
     * **Metal1**: Các đường feeder thẳng đứng (vertical stubs) dẫn tín hiệu từ các pad pin của 4 subcell `cell_nand2` lên/xuống các track ngang tương ứng. Các stub này nằm ở các tọa độ X tách biệt (khoảng cách tối thiểu giữa 2 stub kim loại 1 lân cận đạt $\ge 0.410\ \mu\text{m} \gg 0.140\ \mu\text{m}$ `met1.2`).
     * **Via1**: Kích thước $0.260 \times 0.260\ \mu\text{m}$ (`via.1a`) đặt tại giao điểm của stub Metal1 và track Metal2, bao quanh bởi Metal1 và Metal2 đạt $\ge 0.030\ \mu\text{m}$ (`v1/m1`, `v1/m2`).
     * **Metal2**: Các track ngang (horizontal tracks) độc lập trong khoảng $Y \in [0.600, 3.000]\ \mu\text{m}$:
       - Track 1 (Net B): $Y \in [2.620, 2.940]\ \mu\text{m}$ (chiều rộng $0.320\ \mu\text{m} \ge 0.140\ \mu\text{m}$, diện tích $2.022\ \mu\text{m}^2 \gg 0.0676\ \mu\text{m}^2$).
       - Track 2 (Net net1): $Y \in [2.140, 2.460]\ \mu\text{m}$ (chiều rộng $0.320\ \mu\text{m}$, diện tích $2.254\ \mu\text{m}^2$).
       - Track 3 (Net net2): $Y \in [1.660, 1.980]\ \mu\text{m}$ (chiều rộng $0.320\ \mu\text{m}$, diện tích $2.254\ \mu\text{m}^2$).
       - Track 4 (Net A): $Y \in [0.700, 1.020]\ \mu\text{m}$, $X \in [2.440, 5.760]\ \mu\text{m}$ (chiều rộng $0.320\ \mu\text{m}$, diện tích $1.062\ \mu\text{m}^2$).
       - Track 5 (Net net3): $Y \in [0.700, 1.020]\ \mu\text{m}$, $X \in [7.700, 10.220]\ \mu\text{m}$ (cùng cao độ Y với Track 4 nhưng cách xa $1.940\ \mu\text{m} \gg 0.140\ \mu\text{m}$ theo trục X, diện tích $0.806\ \mu\text{m}^2$).
       - Khoảng cách giữa các track Metal2 liền kề theo trục Y đạt $\ge 0.160\ \mu\text{m} \ge 0.140\ \mu\text{m}$ (`met2.2`).
     * Khoảng cách từ dây Metal2 trong cùng đến biên trái ($0.905\ \mu\text{m}$) và biên phải ($0.245\ \mu\text{m}$) đều $\ge 0.140\ \mu\text{m}$, đảm bảo an toàn tuyệt đối khi ghép abutment tiếp theo ở T36/T37.
6. Xây dựng script Tcl tái lập [scripts/gen_cell_xor2.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_xor2.tcl) và sinh layout [layout/cell/cell_xor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_xor2.mag).
7. Tạo script thực thi tổng thể [scripts/run_t34.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/run_t34.sh) và chạy quy trình xác minh toàn diện trong Docker container:
   `./scripts/run_eda.sh ./scripts/run_t34.sh`
   Lưu toàn bộ log thực thi vào [logs/T34_cell_xor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T34_cell_xor2.log).
8. Xây dựng script [scripts/plot_layout_cell_xor2.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_xor2.py) vẽ trực quan layout phân cấp cả 4 subcell và mạng dây kim loại, xuất ảnh [reports/t34_cell_xor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t34_cell_xor2_layout.png).
9. Xác nhận dọn sạch toàn bộ file rác `.ext`, cập nhật [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md), [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md), [CHANGELOG.md](file:///home/hanyuihanawa/VLSI/alu4/CHANGELOG.md) và commit Git sạch.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_xor2.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_xor2.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/run_t34.sh` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_xor2.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_xor2_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t34_cell_xor2_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T34_cell_xor2.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T34.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/scripts/run_drc_lvs.sh` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T34_cell_xor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T34_cell_xor2.log#L252-L258):
```
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_xor2
  - DRC (PASS): 0 errors  -> verification/drc/cell_xor2_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_xor2_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
```

Trích từ [verification/drc/cell_xor2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_xor2_drc.rpt#L8-L10):
```
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ netlist layout trích xuất [verification/lvs/cell_xor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lay.spice#L10-L15):
```spice
.subckt cell_xor2 B A Y GND VDD
Xcell_nand2_0 GND VDD B A cell_nand2_2/A cell_nand2
Xcell_nand2_1 GND VDD cell_nand2_2/A A cell_nand2_3/A cell_nand2
Xcell_nand2_2 GND VDD B cell_nand2_2/A cell_nand2_3/B cell_nand2
Xcell_nand2_3 GND VDD cell_nand2_3/B cell_nand2_3/A Y cell_nand2
.ends
```

Trích từ báo cáo LVS Netgen [verification/lvs/cell_xor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lvs.rpt#L54-L76):
```
Subcircuit summary:
Circuit 1: cell_xor2                       |Circuit 2: cell_xor2                       
-------------------------------------------|-------------------------------------------
cell_nand2 (4)                             |cell_nand2 (4)                             
Number of devices: 4                       |Number of devices: 4                       
Number of nets: 8                          |Number of nets: 8                          
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_xor2                       |Circuit 2: cell_xor2                       
-------------------------------------------|-------------------------------------------
Y                                          |Y                                          
A                                          |A                                          
B                                          |B                                          
VDD                                        |VDD                                        
GND                                        |GND                                        
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_xor2 and cell_xor2 are equivalent.

Final result: Circuits match uniquely.
.
```

Trích kiểm tra dọn sạch file tạm từ [logs/T34_cell_xor2.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T34_cell_xor2.log#L338):
```
CLEAN: No temporary .ext files found.
```

## 4. Đối chiếu tiêu chí PASS
| Tiêu chí | Kỳ vọng | Thực tế đạt được | Kết luận |
|---|---|---|---|
| Cấu trúc layout phân cấp | 4× `cell_nand2` abutment trên 1 hàng, $12.000 \times 3.600\ \mu\text{m}$, ray VDD/GND/N-well liền mạch | [layout/cell/cell_xor2.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/cell/cell_xor2.mag) chứa đúng 4 instance `cell_nand2` tại $X=0, 3, 6, 9\ \mu\text{m}$, $W=12.000\ \mu\text{m}$, $H=3.600\ \mu\text{m}$, ray nguồn & N-well phủ kín | ĐẠT |
| Xác minh Magic DRC (drc(full)) | 0 lỗi DRC | [verification/drc/cell_xor2_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/cell_xor2_drc.rpt) báo cáo 0 lỗi (`CLEAN (0 errors)`) | ĐẠT |
| Trích xuất netlist SPICE | Đúng 4 subcell `cell_nand2` (tương đương 16 MOSFETs), các net liên kết nội bộ `net1, net2, net3` chuẩn xác | [verification/lvs/cell_xor2_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lay.spice) thể hiện 4 instance `cell_nand2` ghép đúng logic XOR | ĐẠT |
| Xác minh Netgen LVS | Khớp 100% với schematic T14, 0 property error, 5 chân tương đương (A, B, Y, VDD, GND) | [verification/lvs/cell_xor2_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_xor2_lvs.rpt) báo `Netlists match uniquely.`, `Cell pin lists are equivalent.`, `Circuits match uniquely.` | ĐẠT |
| Ảnh trực quan layout | File ảnh PNG tồn tại (> 0 B), rõ nét các lớp, 4 khối subcell, 5 track dây và 5 port | [reports/t34_cell_xor2_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t34_cell_xor2_layout.png) tồn tại (523575 bytes), thể hiện sắc nét toàn bộ chi tiết | ĐẠT |
| Không còn file .ext tạm | Không sót `.ext` trong workspace | `find . -name "*.ext"` trả về rỗng, log ghi nhận `CLEAN: No temporary .ext files found.` | ĐẠT |
| Quản lý Git & Trạng thái | Gắn tag `pass-T33`, cập nhật `INBOX.md`, `STATE.md`, `TASKS.md`, `CHANGELOG.md` | Đã gắn tag `pass-T33`, chuẩn bị commit sạch | ĐẠT |

## 5. Phát hiện / Khuyến nghị cho task kế tiếp
- **Hiệu quả của chiến lược định tuyến Metal1 Vertical Feeder + Metal2 Horizontal Track**: Việc chia đôi vùng định tuyến (Track A & net3 ở dải dưới $Y \in [0.700, 1.020]\ \mu\text{m}$, Track net2, net1, B ở dải trên $Y \in [1.660, 2.940]\ \mu\text{m}$) đã giải quyết triệt để bài toán crossing mà không cần đến tầng kim loại thứ 3 (`metal3`).
- **Tái sử dụng vị trí chân Port cho T36 (Full Adder) và T37 (ALU bit-slice)**:
  - Port `A`: Metal2 tại $(X=4.100\ \mu\text{m}, Y=0.860\ \mu\text{m})$
  - Port `B`: Metal2 tại $(X=4.065\ \mu\text{m}, Y=2.780\ \mu\text{m})$
  - Port `Y`: Metal1 tại $(X=10.872\ \mu\text{m}, Y=1.305\ \mu\text{m})$
  - Cả 3 port đều nằm thoáng, không bị che chắn và cách xa biên, cực kỳ thuận lợi cho việc kết nối tầng trên khi thiết kế `cell_fa` (T36) và ghép `slice_alu1b` (T37).
- Task tiếp theo: **T35 — Layout cell_mux2 (Transmission Gate) trong Magic + DRC + LVS**.
