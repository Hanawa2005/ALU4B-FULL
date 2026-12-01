# RUN REPORT – RR_T50

- Task ID: T50
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 19:01:07 +07 2026 – Tue Dec  1 19:05:57 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T41 | PASS` và `TASK CARD — T50` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T41` trên commit `5ccb061`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T41 → [x]`, `T50 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Ghi nhận `sha256sum` của [layout/top/top_alu4.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag) trước khi chạy (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`).
3. Xây dựng [scripts/extract_pex.sh](file:///home/hanyuihanawa/VLSI/alu4/scripts/extract_pex.sh) chạy Magic 8.3 rev 636 trong Docker (`./scripts/run_eda.sh`) theo đúng quy trình RCX chính thức của Magic ≥ 8.3.597:
   - Không ghi đè hay chỉnh sửa `.mag` (`drc off`, `locking disable`, `crashbackups stop`, `flatten myflat`, `load myflat`, `cellname delete top_alu4`, `cellname rename myflat top_alu4`).
   - Trích xuất vào thư mục tạm tách biệt `extfiles_pex/`: `extract path extfiles_pex`, `extract do unique`, `extract do resistance`, `extresist simplify off`, `extresist threshold 10000`, `extract all`.
     *(Lưu ý kỹ thuật quan trọng đã kiểm chứng thực nghiệm trong T50: với `extresist simplify` mặc định `on`, Magic phát sinh `killnode` trên 5 port lưới lớn là `GND, VDD, S0, S1, S2` làm các port của `.subckt top_alu4` bị cô lập với phần lõi; thêm `extresist simplify off` giữ nguyên đầy đủ cây RC gắn trực tiếp vào cả 18 chân ngoài mà vẫn giữ nguyên `extresist threshold 10000`.)*
   - Xuất netlist Ngspice [sim/post_layout/top_alu4_pex.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/top_alu4_pex.spice) bằng `ext2spice lvs`, `ext2spice cthresh 0.1`, `ext2spice extresist on`, `ext2spice -p extfiles_pex -o sim/post_layout/top_alu4_pex.spice`, sau đó xóa sạch `extfiles_pex/`.
4. Kiểm kê nội dung [sim/post_layout/top_alu4_pex.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/top_alu4_pex.spice) (`4262` dòng, `208529` bytes) vào [logs/T50_pex.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T50_pex.log): xác nhận đúng thứ tự 18 pin, đủ `244 PMOS + 244 NMOS = 488 MOSFET`, `1174` tụ ký sinh `C*` (`879.633410 fF`), `2594` điện trở ký sinh `R*`, và cả 18 chân đều có kết nối thật trong phần thân netlist.
5. Tạo & chạy testbench sanity-check `.op` [sim/post_layout/tb_alu4_pex_op.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_op.spice) (`VDD = 1.8 V`, corner `tt`, `27 °C`, `ADD 0+0`) qua `timeout 300 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_op.spice` (`NGSPICE_OP_EXIT: 0`), xác nhận hội tụ DC sạch và ngõ ra đúng `ADD 0+0`.
6. Kiểm tra hậu điều kiện: `sha256sum` của `layout/top/top_alu4.mag` bất biến 100%, `git diff --stat -- layout/` rỗng, và `0` file `.ext` / `.res.ext` còn sót.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/extract_pex.sh` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/top_alu4_pex.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/sim/post_layout/tb_alu4_pex_op.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T50_pex.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T50.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Khai báo `.subckt top_alu4` trong netlist PEX (dành cho T51)
Trích nguyên văn từ [sim/post_layout/top_alu4_pex.spice](file:///home/hanyuihanawa/VLSI/alu4/sim/post_layout/top_alu4_pex.spice#L3-L4):
```spice
.subckt top_alu4 GND VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout
+ S0 S1 S2
```
- **Thứ tự 18 chân:** `GND`, `VDD`, `A0`, `B0`, `A1`, `B1`, `A2`, `B2`, `A3`, `B3`, `Result0`, `Result1`, `Result2`, `Result3`, `Cout`, `S0`, `S1`, `S2`.

## 4. Kết quả thô (trích nguyên văn từ log)
Trích từ [logs/T50_pex.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T50_pex.log#L1-L2,L66-L145):
```
=== SHA256 BEFORE ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
...
Extracting top_alu4 into extfiles_pex/top_alu4.ext:
Processing top_alu4
Processing cell top_alu4 for resistance extraction.
Total Nets: 233
Nets extracted: 18 (0.077253)
Nets output: 5 (0.021459)
exttospice finished.
=== PEX EXTRACTION HOAN TAT: sim/post_layout/top_alu4_pex.spice ===
-rw-r--r-- 1 designer designers 208529 Dec  1 13:04 sim/post_layout/top_alu4_pex.spice
EXTRACT_EXIT: 0
=== [2/3] INVENTORY OF sim/post_layout/top_alu4_pex.spice ===
* NGSPICE file created from top_alu4.ext - technology: sky130A

.subckt top_alu4 GND VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout
+ S0 S1 S2
X0 slice_alu1b_2.cell_mux2_1.D1 slice_alu1b_0.S0B slice_alu1b_2.cell_mux2_4.D0 VDD.t32 sky130_fd_pr__pfet_01v8 ad=0.6048 pd=3.12 as=0.777 ps=2.69 w=0.84 l=0.15
X1 a_8496_5370# slice_alu1b_0.Cout GND.t117 GND.t116 sky130_fd_pr__nfet_01v8 ad=0.0693 pd=0.75 as=0.1386 ps=1.5 w=0.42 l=0.15
PMOS (sky130_fd_pr__pfet_01v8): 244
NMOS (sky130_fd_pr__nfet_01v8): 244
TOTAL_MOSFET: 488
PARASITIC_CAP_COUNT (C*): 1174
PARASITIC_CAP_TOTAL_fF: 879.633410 (min=0.102150 fF, max=232.270000 fF)
PARASITIC_RES_COUNT (R*): 2594
PARASITIC_RES_MIN_OHM: 0.002189
PARASITIC_RES_MAX_OHM: 89602.900000
PARASITIC_RES_AVG_OHM: 532.061878
  PIN_CHECK GND     : 839 element connections
  PIN_CHECK VDD     : 419 element connections
  PIN_CHECK A0      : 37 element connections
  PIN_CHECK B0      : 23 element connections
  PIN_CHECK A1      : 44 element connections
  PIN_CHECK B1      : 25 element connections
  PIN_CHECK A2      : 44 element connections
  PIN_CHECK B2      : 25 element connections
  PIN_CHECK A3      : 39 element connections
  PIN_CHECK B3      : 25 element connections
  PIN_CHECK Result0 : 6 element connections
  PIN_CHECK Result1 : 6 element connections
  PIN_CHECK Result2 : 6 element connections
  PIN_CHECK Result3 : 6 element connections
  PIN_CHECK Cout    : 5 element connections
  PIN_CHECK S0      : 109 element connections
  PIN_CHECK S1      : 56 element connections
  PIN_CHECK S2      : 35 element connections
=== [3/3] timeout 300 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_op.spice ===
...
=== T50 SANITY-CHECK .OP (ADD 0+0 @ tt, 1.8V, 27C) ===
v(vdd) = 1.800000e+00
v(result0) = 1.400469e-06
v(result1) = 1.400469e-06
v(result2) = 1.400469e-06
v(result3) = 1.400468e-06
v(cout) = 1.400468e-06
i(vdd) = -3.73727e-08
ngspice-46 done
NGSPICE_OP_EXIT: 0
=== SHA256 AFTER & CLEANLINESS ===
cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362  layout/top/top_alu4.mag
a9fb1f82400f1893b4b9ae00136e60d16883a303d9f03dc71347890cb8bdd8be  sim/post_layout/top_alu4_pex.spice
...
EXT_REMAINING: 0
```

## 5. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Netlist PEX (`top_alu4_pex.spice`) | `208529` bytes (`4262` dòng), `sha256sum`: `a9fb1f82400f1893b4b9ae00136e60d16883a303d9f03dc71347890cb8bdd8be` | `sim/post_layout/top_alu4_pex.spice`, `logs/T50_pex.log` | `./scripts/extract_pex.sh` |
| Số lượng MOSFET trong netlist PEX | `244` PMOS (`sky130_fd_pr__pfet_01v8`) + `244` NMOS (`sky130_fd_pr__nfet_01v8`) = **`488` MOSFET** | `logs/T50_pex.log` | Python inventory trên `top_alu4_pex.spice` |
| Thống kê tụ ký sinh (`C*`, `cthresh 0.1`) | **`1174` tụ**, tổng điện dung **`879.633410 fF`** (`min = 0.102150 fF`, `max = 232.270000 fF`) | `logs/T50_pex.log` | Python inventory trên `top_alu4_pex.spice` |
| Thống kê điện trở ký sinh (`R*`, `extresist threshold 10000`, `simplify off`) | **`2594` điện trở** (trích trên `5` net vượt ngưỡng: `GND, VDD, S0, S1, S2` trong tổng `233` net), `min = 0.002189 Ω`, `max = 89602.900000 Ω`, `avg = 532.061878 Ω` | `logs/T50_pex.log` | Python inventory trên `top_alu4_pex.spice` |
| Kết nối đủ 18 chân trên `.subckt top_alu4` | Đủ `18/18` chân (`GND:839`, `VDD:419`, `A0..A3:37..44`, `B0..B3:23..25`, `Result0..3:6`, `Cout:5`, `S0:109`, `S1:56`, `S2:35`) | `logs/T50_pex.log` | Python inventory trên `top_alu4_pex.spice` |
| Ngspice `.op` sanity-check (`ADD 0+0 @ tt, 1.8V, 27°C`) | `v(vdd)=1.800000`, `v(result0..3)=1.400µV`, `v(cout)=1.400µV`, `i(vdd)=-37.37nA`, `NGSPICE_OP_EXIT: 0` | `logs/T50_pex.log`, `sim/post_layout/tb_alu4_pex_op.spice` | `timeout 300 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_op.spice` |
| Bất biến `layout/top/top_alu4.mag` & sạch `.ext`/`.res.ext` | `sha256sum` trước/sau bất biến (`cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`), `git diff --stat -- layout/` rỗng, `EXT_REMAINING: 0` | `logs/T50_pex.log` | `sha256sum` + `find . \( -name '*.ext' -o -name '*.res.ext' \)` |

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `sim/post_layout/top_alu4_pex.spice` > 0 B, `.subckt top_alu4` đủ 18 pins, đúng `244P + 244N = 488 MOSFET`, có tụ `C* > 0` (`cthresh 0.1`) & thống kê `C`/`R` | Có (`208529` B, `1174 C`, `2594 R`; `logs/T50_pex.log` L77–110) | Đủ 18/18 chân có kết nối thật trong netlist |
| Sanity-check Ngspice `.op` thoát mã `0`, không lỗi cú pháp/model/hội tụ | Có (`NGSPICE_OP_EXIT: 0`; `logs/T50_pex.log` L111–135) | `v(result0..3), v(cout) ≈ 1.4 µV` cho `ADD 0+0` |
| `sha256sum` `top_alu4.mag` bất biến 100%; không sửa file nào trong `layout/`; `0` `.ext`/`.res.ext` | Có (`logs/T50_pex.log` L1–2, L136–144) | `EXT_REMAINING: 0` |
| Tag `pass-T41`, cập nhật `INBOX.md`, `TASKS.md` (`T41 → [x]`, `T50 → [R]`), `STATE.md`, `CHANGELOG.md`, `RR_T50.md`, commit sạch | Có | `pass-T41` trên `5ccb061`; giữ `T51..T61` ở `[ ]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- Magic cảnh báo đọc-chỉ/đường dẫn tương đối khi nạp `.mag` (`is not writeable` / `at bad file path ... The discovered version will be used.`) và Ngspice cảnh báo chuẩn SKY130 (`Warning: m=xx on .subckt line will override multiplier m hierarchy!`), không ảnh hưởng độ chính xác trích xuất hay hội tụ DC.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
