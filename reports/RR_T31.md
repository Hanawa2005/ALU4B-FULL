# RUN REPORT – RR_T31

- Task ID: T31
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Sun Nov 29 15:18:02 +07 2026 – Sun Nov 29 17:35:00 +07 2026
- Commit git: `79badc48528e476454515bf70bb0a88b60c3790f` ("T31: layout cell_inv dat DRC 0 loi va Netgen LVS match uniquely", 14 files)

## 1. Việc đã làm (lệnh nguyên văn, theo thứ tự)
1. Cập nhật `INBOX.md` ghi nhận phán quyết `VERDICT | T30 | PASS` và `TASK CARD — T31`.
2. Gắn tag Git `pass-T30` trên commit T30: `git tag pass-T30 3c15e1dd8135c7589e9255c132fdfa9ac086ee81`.
3. Tối ưu hàm dọn rác trong `scripts/run_drc_lvs.sh`: bổ sung dọn sạch `${MAG_DIR}/${CELL}.ext` và `${MAG_DIR}/${CELL}.spice` trong trap `cleanup()` để không để lại file trích xuất tạm thời.
4. Xây dựng script Tcl `scripts/gen_cell_inv.tcl` tạo hình học leaf cell `cell_inv` chuẩn $H_{cell} = 3.600\ \mu\text{m}$, ray GND/VDD $0.480\ \mu\text{m}$, N-well, PMOS ($W_p=0.84\ \mu\text{m}, L_p=0.15\ \mu\text{m}$), NMOS ($W_n=0.42\ \mu\text{m}, L_n=0.15\ \mu\text{m}$), P-tap và N-tap thỏa `licon.7`, 4 chân `A, Y, VDD, GND` trên `metal1`.
5. Phân tích hình học DRC: phát hiện và xử lý triệt để quy tắc `li.5` (locali bao quanh contact $\ge 0.080\ \mu\text{m}$ theo hai phía đối diện của một phương) và `li.3` (khoảng cách locali $\ge 0.170\ \mu\text{m}$) tại các cực Source/Drain và ngõ vào cổng A.
6. Chạy Magic sinh layout và xác minh DRC/LVS qua `./scripts/run_drc_lvs.sh cell_inv`:
   `./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" scripts/gen_cell_inv.tcl < /dev/null'`
   `./scripts/run_drc_lvs.sh cell_inv`
   Lưu toàn bộ quy trình vào `logs/T31_cell_inv.log`.
7. Viết script `scripts/plot_layout_cell_inv.py` bóc tách từng lớp từ `layout/cell/cell_inv.mag` và xuất ảnh trực quan chất lượng cao `reports/t31_cell_inv_layout.png`.
8. Kiểm tra dọn dẹp thư mục: xác nhận không còn tồn tại file `.ext` tạm nào trong workspace.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/cell/cell_inv.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_cell_inv.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_cell_inv.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/cell_inv_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_inv_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/cell_inv_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t31_cell_inv_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T31_cell_inv.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T31.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/scripts/run_drc_lvs.sh` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ `logs/T31_cell_inv.log` (L226–250):
```
COMMAND 2: ./scripts/run_drc_lvs.sh cell_inv
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: cell_inv
Thời gian: Sun Nov 29 11:32:35 AM CET 2026
File layout: layout/cell/cell_inv.mag
File schematic LVS: verification/lvs/cell_inv_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/cell_inv_lay.spice (274 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/cell_inv_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: cell_inv
  - DRC (PASS): 0 errors  -> verification/drc/cell_inv_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/cell_inv_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
COMMAND 3: ls -la cell_inv.ext layout/cell/cell_inv.ext
ls: cannot access 'cell_inv.ext': No such file or directory
ls: cannot access 'layout/cell/cell_inv.ext': No such file or directory
CLEAN: No temporary .ext files found
=== SUMMARY ===
GEN_EXIT=0, VERIFY_EXIT=0
```

Trích từ `verification/drc/cell_inv_drc.rpt` (L1–10):
```
==============================================================================
BÁO CÁO DRC: cell_inv
File layout: layout/cell/cell_inv.mag
Thời gian kiểm tra: Sun Nov 29 11:32:36 AM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ `verification/lvs/cell_inv_lay.spice` (L1–7):
```
* NGSPICE file created from cell_inv.ext - technology: sky130A

.subckt cell_inv GND VDD A Y
X0 Y A VDD VDD sky130_fd_pr__pfet_01v8 ad=0.294 pd=2.38 as=0.294 ps=2.38 w=0.84 l=0.15
X1 Y A GND GND sky130_fd_pr__nfet_01v8 ad=0.147 pd=1.54 as=0.147 ps=1.54 w=0.42 l=0.15
.ends
```

Trích từ `verification/lvs/cell_inv_lvs.rpt` (L32–54):
```
Subcircuit summary:
Circuit 1: cell_inv                        |Circuit 2: cell_inv                        
-------------------------------------------|-------------------------------------------
sky130_fd_pr__pfet_01v8 (1)                |sky130_fd_pr__pfet_01v8 (1)                
sky130_fd_pr__nfet_01v8 (1)                |sky130_fd_pr__nfet_01v8 (1)                
Number of devices: 2                       |Number of devices: 2                       
Number of nets: 4                          |Number of nets: 4                          
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: cell_inv                        |Circuit 2: cell_inv                        
-------------------------------------------|-------------------------------------------
Y                                          |Y                                          
A                                          |A                                          
VDD                                        |VDD                                        
GND                                        |GND                                        
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes cell_inv and cell_inv are equivalent.

Final result: Circuits match uniquely.
.
```

## 4. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Mã thoát tạo layout | `GEN_EXIT: 0` | `logs/T31_cell_inv.log` (L225) | `./scripts/run_eda.sh 'magic ... scripts/gen_cell_inv.tcl'` |
| Mã thoát xác minh DRC/LVS | `VERIFY_EXIT: 0` | `logs/T31_cell_inv.log` (L244) | `./scripts/run_drc_lvs.sh cell_inv` |
| Tổng số lỗi DRC (drc(full)) | `0` | `verification/drc/cell_inv_drc.rpt` (L8) | `./scripts/run_drc_lvs.sh cell_inv` |
| Kết quả LVS tổng thể | `Circuits match uniquely.` | `verification/lvs/cell_inv_lvs.rpt` (L53) | `netgen -batch lvs ...` |
| Số thiết bị mạch 1 vs 2 | 2 MOSFETs vs 2 MOSFETs | `verification/lvs/cell_inv_lvs.rpt` (L37) | `netgen -batch lvs ...` |
| Số net mạch 1 vs 2 | 4 nets vs 4 nets | `verification/lvs/cell_inv_lvs.rpt` (L38) | `netgen -batch lvs ...` |
| Danh sách pin khớp LVS | `Y, A, VDD, GND` (Cell pin lists are equivalent) | `verification/lvs/cell_inv_lvs.rpt` (L45–50) | `netgen -batch lvs ...` |
| Chiều cao chuẩn tế bào | $H_{cell} = 3.600\ \mu\text{m}$ ($Y \in [0.000, 3.600]$) | `layout/cell/cell_inv.mag` (L8, 91, 110) | Magic layout coordinates |
| Chiều rộng tế bào | $W_{cell} = 2.000\ \mu\text{m}$ ($X \in [0.000, 2.000]$) | `layout/cell/cell_inv.mag` (L8, 91, 110) | Magic layout coordinates |
| Tọa độ ray nguồn GND | $Y \in [0.000, 0.480]\ \mu\text{m}$, phủ suốt $X \in [0.000, 2.000]$ | `scripts/gen_cell_inv.tcl` (L11), `cell_inv.mag` | `magic` |
| Tọa độ ray nguồn VDD | $Y \in [3.120, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 2.000]$ | `scripts/gen_cell_inv.tcl` (L19), `cell_inv.mag` | `magic` |
| Tọa độ vùng N-well | $Y \in [1.450, 3.600]\ \mu\text{m}$, phủ suốt $X \in [0.000, 2.000]$ | `scripts/gen_cell_inv.tcl` (L27), `cell_inv.mag` | `magic` |
| PMOS trích xuất từ layout | `sky130_fd_pr__pfet_01v8 w=0.84 l=0.15`, bulk VDD | `verification/lvs/cell_inv_lay.spice` (L4) | `ext2spice lvs` |
| NMOS trích xuất từ layout | `sky130_fd_pr__nfet_01v8 w=0.42 l=0.15`, bulk GND | `verification/lvs/cell_inv_lay.spice` (L5) | `ext2spice lvs` |
| Ảnh layout trực quan | `472754 bytes` (> 0 B) | `reports/t31_cell_inv_layout.png` | `python3 scripts/plot_layout_cell_inv.py` |
| Rác file `.ext` trong workspace | `0` (ls không tìm thấy) | `logs/T31_cell_inv.log` (L246–248) | `ls -la cell_inv.ext layout/cell/cell_inv.ext` |

## 5. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/cell/cell_inv.mag` tuân thủ đúng chuẩn $H_{cell} = 3.600\ \mu\text{m}$ và bảng tọa độ Y trong `docs/layout_rules.md` §3.2 (ray VDD/GND và N-well chạy suốt chiều rộng cell) | CÓ (`layout/cell/cell_inv.mag`, `scripts/gen_cell_inv.tcl`, `reports/t31_cell_inv_layout.png`) | $H_{cell} = 3.600\ \mu\text{m}, W_{cell} = 2.000\ \mu\text{m}$; VDD $[3.12, 3.60]$, GND $[0.00, 0.48]$, N-well $[1.45, 3.60]$ chạy suốt $X \in [0, 2.000]\ \mu\text{m}$ |
| `verification/drc/cell_inv_drc.rpt` báo 0 lỗi DRC ở chế độ `drc(full)` | CÓ (`verification/drc/cell_inv_drc.rpt` L8–10, `logs/T31_cell_inv.log` L234) | Báo cáo ghi nhận: `TỔNG SỐ LỖI DRC: 0`, `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/cell_inv_lay.spice` trích đúng 2 MOSFET (`pfet_01v8` W=0.84u L=0.15u bulk VDD, `nfet_01v8` W=0.42u L=0.15u bulk GND) | CÓ (`verification/lvs/cell_inv_lay.spice` L4–5) | Khớp 100% về loại thiết bị, kích thước và chân nối cực thân |
| `verification/lvs/cell_inv_lvs.rpt` báo `Circuits match uniquely.` với 0 property error | CÓ (`verification/lvs/cell_inv_lvs.rpt` L40, L50, L53) | Khớp duy nhất cả netlist thiết bị lẫn 4 chân con `A, Y, VDD, GND` |
| `reports/t31_cell_inv_layout.png` tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan các lớp và pin | CÓ (`reports/t31_cell_inv_layout.png` kích thước 472,754 bytes) | Thể hiện đầy đủ 9 lớp, kích thước cell, linh kiện và nhãn 4 pin |
| Đã gắn tag `pass-T30`, cập nhật `TASKS.md` (T30 → [x], T31 → [R]), `STATE.md`, `CHANGELOG.md`, `reports/RR_T31.md` và commit Git sạch | CÓ (`git tag -l pass-T30`, `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `reports/RR_T31.md`) | Không có file rác `.ext`, commit sạch mốc T31 |

## 6. Lỗi / cảnh báo (nguyên văn)
Trong quá trình xác minh ban đầu:
1. Ban đầu Magic báo 8 lỗi `Local interconnect overlap of diffusion contact < 0.08um in one direction (li.5)` do locali tại các cực D/S chỉ nhô ra 1 phía theo phương Y.
   → Đã sửa: mở rộng locali theo phương Y ở cả 2 phía đối diện đạt $\ge 0.080\ \mu\text{m}$ cho mỗi tiếp xúc khuếch tán, triệt tiêu toàn bộ lỗi `li.5`.
2. Sau khi mở rộng Y, phát sinh 2 lỗi `Local interconnect spacing < 0.17um (li.3)` do khoảng cách giữa locali ngõ vào Pin A ($Y=1.200$) và locali cực Source NMOS ($Y=1.050$) chỉ đạt $0.150\ \mu\text{m} < 0.170\ \mu\text{m}$.
   → Đã sửa: điều chỉnh tọa độ Y locali cực Source NMOS về $Y=[0.200, 1.025]\ \mu\text{m}$ (vừa vặn giữ overlap $0.080\ \mu\text{m}$) và locali ngõ vào Pin A về $Y=[1.225, 1.475]\ \mu\text{m}$, nâng khoảng cách giữa 2 mảng locali lên $1.225 - 1.025 = 0.200\ \mu\text{m} \ge 0.170\ \mu\text{m}$, đưa số lỗi DRC về đúng 0.
3. Trong `cell_inv_lvs.rpt` có cảnh báo chuẩn của Netgen:
   `Warning: Equate pins: cell sky130_fd_pr__pfet_01v8 is a placeholder, treated as a black box.`
   Đây là ứng xử tiêu chuẩn của Netgen đối với linh kiện cơ sở PDK, không ảnh hưởng kết quả match.

## 7. Điều chưa chắc / cần hỏi
Không có. Toàn bộ hình học, DRC và LVS đều đạt 100% yêu cầu.
(Không tự phán quyết PASS. Phán quyết do Gemini.)
