# RUN REPORT – RR_T41

- Task ID: T41
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 18:54:41 +07 2026 – Tue Dec  1 18:55:30 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T40 | PASS` và `TASK CARD — T41` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T40` lên commit `0a749e2`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T40 → [x]`, `T41 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Ghi nhận `sha256sum` trước khi chạy của [layout/top/top_alu4.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag) (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`) và netlist schematic chuẩn từ T18 [verification/lvs/top_alu4_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_sch.spice) (`00f979d2932cc02992fc2e84f01321d2d886a0cebeaf98e21c7615044f9a9d4d`).
3. Chạy LVS chính thức toàn chip qua `./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only`, sinh/cập nhật [verification/lvs/top_alu4_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lay.spice) (`4144` bytes) và [verification/lvs/top_alu4_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt) (`16674` bytes, `242` dòng), ghi log vào [logs/T41_lvs_top.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T41_lvs_top.log).
4. Chạy đối chiếu đếm thiết bị phân cấp & phẳng bằng [scripts/count_devices.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/count_devices.py) (`python3 scripts/count_devices.py verification/lvs/top_alu4_lay.spice verification/lvs/top_alu4_sch.spice`) và ghi đầy đủ vào [logs/T41_lvs_top.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T41_lvs_top.log).
5. Kiểm tra hậu điều kiện: xác nhận `sha256sum` của `layout/top/top_alu4.mag` và `verification/lvs/top_alu4_sch.spice` bất biến 100%, `0` property errors, và `find . -name "*.ext" | wc -l` bằng `0`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T41_lvs_top.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T41.md` |
| Cập nhật (chạy LVS sign-off) | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lay.spice` |
| Cập nhật (chạy LVS sign-off) | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Tổng hợp đối chiếu 5 cấp phân cấp & 18 External Pins (`top_alu4_lvs.rpt`)
Trích từ [verification/lvs/top_alu4_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt#L32-L242):

| Cấp | Khối (Subcircuit) | Số thiết bị (Circuit 1 vs 2) | Số nets | Pin tương đương | Kết luận Netgen | Dòng nguồn |
|---|---|---|---|---|---|---|
| 1 | `cell_nand2` | `4 vs 4` (`2P + 2N`) | `6 vs 6` | `VDD, A, B, Y, GND` (`5`) | `Netlists match uniquely.` | L32–52 |
| 1 | `cell_nor2` | `4 vs 4` (`2P + 2N`) | `6 vs 6` | `GND, VDD, Y, B, A` (`5`) | `Netlists match uniquely.` | L75–95 |
| 1 | `cell_inv` | `2 vs 2` (`1P + 1N`) | `4 vs 4` | `Y, A, VDD, GND` (`4`) | `Netlists match uniquely.` | L97–116 |
| 1 | `cell_mux2` | `4 vs 4` (`2P + 2N`) | `7 vs 7` | `Y, VDD, S, SB, GND, D0, D1` (`7`) | `Netlists match uniquely.` | L118–142 |
| 2 | `cell_xor2` | `4 vs 4` (`4× cell_nand2`) | `8 vs 8` | `Y, A, B, VDD, GND` (`5`) | `Netlists match uniquely.` | L54–73 |
| 3 | `cell_fa` | `5 vs 5` (`2× cell_xor2 + 3× cell_nand2`) | `10 vs 10` | `Sum, Cout, VDD, GND, A, B, Cin` (`7`) | `Netlists match uniquely.` | L144–166 |
| 4 | `slice_alu1b` | `16 vs 16` (`1×FA, 2×XOR2, 1×NAND2, 1×NOR2, 5×INV, 6×MUX2`) | `30 vs 30` | `15 pins` | `Netlists match uniquely.` | L168–202 |
| 5 | `top_alu4` | `10 vs 10` (`4× slice_alu1b, 4× cell_inv, 1× cell_nor2, 1× cell_nand2`) | `27 vs 27` | `18 pins` (`A0..3, B0..3, S0..2, Result0..3, Cout, VDD, GND`) | `Final result: Circuits match uniquely.` | L204–242 |

## 4. Kết quả thô (trích nguyên văn từ log & báo cáo LVS)
Trích từ [logs/T41_lvs_top.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T41_lvs_top.log#L1-L104):
```
=== SHA256 BEFORE ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
00f979d2932cc02992fc2e84f01321d2d886a0cebeaf98e21c7615044f9a9d4d  verification/lvs/top_alu4_sch.spice
=== [1/2] ./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only ===
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: top_alu4
Thời gian: Tue Dec  1 12:55:22 PM CET 2026
File layout: layout/top/top_alu4.mag
File schematic LVS: verification/lvs/top_alu4_sch.spice
==============================================================================
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/top_alu4_lay.spice (4144 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/top_alu4_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: top_alu4
  - DRC (SKIPPED): 0 errors  -> verification/drc/top_alu4_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/top_alu4_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
LVS_EXIT: 0
```
```
Tong so instance tung loai subcircuit (sau trai phang phan cap):
  - cell_fa         :    4 instances
  - cell_inv        :   24 instances
  - cell_mux2       :   24 instances
  - cell_nand2      :   81 instances
  - cell_nor2       :    5 instances
  - cell_xor2       :   16 instances
  - slice_alu1b     :    4 instances

Tong so linh kien MOSFET (trai phang):
  - sky130_fd_pr__pfet_01v8 (PMOS):  244
  - sky130_fd_pr__nfet_01v8 (NMOS):  244
  - TONG SO MOSFET               :  488
...
XAC MINH DOI CHIEU SO LIEU:
1. Pre-layout PMOS = 244 (ky vong 244): PASS
2. Pre-layout NMOS = 244 (ky vong 244): PASS
3. Pre-layout TONG = 488 (ky vong 488): PASS
4. LVS PMOS        = 244 (ky vong 244): PASS
5. LVS NMOS        = 244 (ky vong 244): PASS
6. LVS TONG        = 488 (ky vong 488): PASS
7. Khop 100% giua Pre-layout va LVS: PASS
######################################################################
KET QUA: TAT CA DIEU KIEN KIEM DEM DEU DAT (EXIT_CODE: 0)
COUNT_EXIT: 0
=== SHA256 AFTER & .EXT CHECK ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
00f979d2932cc02992fc2e84f01321d2d886a0cebeaf98e21c7615044f9a9d4d  verification/lvs/top_alu4_sch.spice
a216fcb2d25b50f2df2e7544158f5a3192210af42b43c487faabfbe809e8cd80  verification/lvs/top_alu4_lay.spice
7ce36106bb7cc427d8538fab73ba4e443e690d0e52a43066725fa0a7c735d2f4  verification/lvs/top_alu4_lvs.rpt
-rw-r--r-- 1 hanyuihanawa hanyuihanawa  4144 Dec  1 18:55 verification/lvs/top_alu4_lay.spice
-rw-r--r-- 1 hanyuihanawa hanyuihanawa 16674 Dec  1 18:55 verification/lvs/top_alu4_lvs.rpt
-rw-r--r-- 1 hanyuihanawa hanyuihanawa  4494 Nov 29 13:04 verification/lvs/top_alu4_sch.spice
EXT_FILES_REMAINING: 0
```

Trích phần tổng hợp cấp `top_alu4` từ [verification/lvs/top_alu4_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt#L204-L242):
```
Subcircuit summary:
Circuit 1: top_alu4                        |Circuit 2: top_alu4                        
-------------------------------------------|-------------------------------------------
cell_nor2 (1)                              |cell_nor2 (1)                              
cell_inv (4)                               |cell_inv (4)                               
cell_nand2 (1)                             |cell_nand2 (1)                             
slice_alu1b (4)                            |slice_alu1b (4)                            
Number of devices: 10                      |Number of devices: 10                      
Number of nets: 27                         |Number of nets: 27                         
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
Circuit 1: top_alu4                        |Circuit 2: top_alu4                        
-------------------------------------------|-------------------------------------------
A1                                         |A1                                         
A2                                         |A2                                         
B0                                         |B0                                         
Result0                                    |Result0                                    
B1                                         |B1                                         
Result1                                    |Result1                                    
B2                                         |B2                                         
Result2                                    |Result2                                    
B3                                         |B3                                         
Result3                                    |Result3                                    
Cout                                       |Cout                                       
A0                                         |A0                                         
A3                                         |A3                                         
S0                                         |S0                                         
S1                                         |S1                                         
S2                                         |S2                                         
VDD                                        |VDD                                        
GND                                        |GND                                        
---------------------------------------------------------------------------------------
Cell pin lists are equivalent.
Device classes top_alu4 and top_alu4 are equivalent.

Final result: Circuits match uniquely.
```

## 5. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Netgen LVS toàn chip (`top_alu4`) | `Netlists match uniquely.`, `Cell pin lists are equivalent.`, `Final result: Circuits match uniquely.` (`LVS_EXIT: 0`, `0` property error) | `verification/lvs/top_alu4_lvs.rpt`, `logs/T41_lvs_top.log` | `./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only` |
| Số cấp phân cấp & số net cấp top | `5` cấp (`cell_* → cell_xor2 → cell_fa → slice_alu1b → top_alu4`); cấp top: `10` devices, `27` nets, `18` pins | `verification/lvs/top_alu4_lvs.rpt` | `./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only` |
| Kiểm đếm MOSFET phẳng (`_lay.spice` vs `_sch.spice`) | Cả 2 đều: `244 PMOS + 244 NMOS = 488 MOSFET`, khớp từng loại subcell (`4× slice_alu1b`, `4× cell_fa`, `16× cell_xor2`, `24× cell_mux2`, `24× cell_inv`, `81× cell_nand2`, `5× cell_nor2`), `COUNT_EXIT: 0` | `logs/T41_lvs_top.log`, `verification/lvs/top_alu4_lay.spice`, `verification/lvs/top_alu4_sch.spice` | `python3 scripts/count_devices.py verification/lvs/top_alu4_lay.spice verification/lvs/top_alu4_sch.spice` |
| Bất biến `layout/top/top_alu4.mag` (`sha256sum` trước/sau) | `cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362` | `logs/T41_lvs_top.log` | `sha256sum layout/top/top_alu4.mag` |
| Bất biến `verification/lvs/top_alu4_sch.spice` (`sha256sum` trước/sau) | `00f979d2932cc02992fc2e84f01321d2d886a0cebeaf98e21c7615044f9a9d4d` (`4494` bytes) | `logs/T41_lvs_top.log` | `sha256sum verification/lvs/top_alu4_sch.spice` |
| `verification/lvs/top_alu4_lay.spice` (`sha256sum` & kích thước) | `a216fcb2d25b50f2df2e7544158f5a3192210af42b43c487faabfbe809e8cd80` (`4144` bytes) | `logs/T41_lvs_top.log` | `sha256sum` + `ls -la` |
| `verification/lvs/top_alu4_lvs.rpt` (`sha256sum` & kích thước) | `7ce36106bb7cc427d8538fab73ba4e443e690d0e52a43066725fa0a7c735d2f4` (`16674` bytes) | `logs/T41_lvs_top.log` | `sha256sum` + `ls -la` |
| Số file `.ext` tạm còn sót | `0` file | `logs/T41_lvs_top.log` | `find . -name "*.ext" \| wc -l` |

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `top_alu4_lvs.rpt` & `T41_lvs_top.log` exit code 0, `Circuits match uniquely.` trên đủ 5 cấp, đủ 18 pins, 0 property error | Có (`verification/lvs/top_alu4_lvs.rpt` L32–242, `logs/T41_lvs_top.log` L4–22) | Đầy đủ `cell_* → cell_xor2 → cell_fa → slice_alu1b → top_alu4` |
| Kiểm đếm MOSFET phẳng cả `_lay.spice` & `_sch.spice` đúng `244P + 244N = 488` | Có (`logs/T41_lvs_top.log` L23–91) | `COUNT_EXIT: 0`, khớp 7/7 khẳng định |
| `sha256sum` `.mag` & `_sch.spice` bất biến 100%; `0` `.ext` tạm | Có (`logs/T41_lvs_top.log` L1–3, L92–103) | `EXT_FILES_REMAINING: 0` |
| Tag `pass-T40`, cập nhật `INBOX.md`, `TASKS.md` (`T40 → [x]`, `T41 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T41.md`, commit sạch | Có | Tag `pass-T40` trên `0a749e2`; giữ P5/P6 `[ ]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi LVS hay property error (`0` property mismatch). Báo cáo Netgen chỉ có cảnh báo placeholder tiêu chuẩn cho black-box MOSFET `sky130_fd_pr__pfet_01v8` / `nfet_01v8` ở đầu file (L3–4, L18–19).

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
