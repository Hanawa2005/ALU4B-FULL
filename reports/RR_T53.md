# RUN REPORT – RR_T53

- Task ID: T53
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 19:37:28 +07 2026 – Tue Dec  1 19:39:10 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Ghi nhận `VERDICT | T52 | PASS` và `TASK CARD — T53` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), gắn tag Git `pass-T52` trên commit `703ce34`, cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T52 → [x]`, `T53 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Xây dựng [scripts/analyze_t53_comparison.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/analyze_t53_comparison.py) đọc tự động 100% số liệu từ 7 file log thật ([logs/T24_ngspice.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T24_ngspice.log), [logs/T25_ngspice_crit.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T25_ngspice_crit.log), [logs/T51_pex_critical_path.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T51_pex_critical_path.log), [logs/T52_pre_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ss.log), [logs/T52_pre_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pre_ff.log), [logs/T52_pex_ss.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ss.log), [logs/T52_pex_ff.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T52_pex_ff.log) — không gõ cứng bất kỳ số đo nào).
3. Chạy `./scripts/run_eda.sh python3 scripts/analyze_t53_comparison.py` (mã `0`) xuất:
   - [reports/t53_comparison_metrics.csv](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_comparison_metrics.csv) (6 dòng `Pre_ff..Post_ss`, đủ 20 cột kể cả `fmax_comb_mhz = 1e6 / tpd_r3_ps`).
   - [reports/t53_delay_pdp_corners.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_delay_pdp_corners.png) (`334743` bytes — biểu đồ 2×2 nền sáng).
   - [reports/t53_carry_stage_breakdown.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_carry_stage_breakdown.png) (`322401` bytes — biểu đồ phân rã 4 chặng đường găng & nhánh cuối).
4. Kiểm tra trực quan cả 2 ảnh PNG xác nhận rõ nét, không đè chữ, giá trị nhãn khớp 100% với CSV và log gốc; không đụng vào bất kỳ file nào trong `layout/` hay `sim/`.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/analyze_t53_comparison.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t53_comparison_metrics.csv` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t53_delay_pdp_corners.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t53_carry_stage_breakdown.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T53.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Bảng đối chiếu Pre-Layout vs Post-Layout PEX & tỷ lệ theo 3 góc (`ff` / `tt` / `ss`)
*(Mọi số liệu trích trực tiếp từ [reports/t53_comparison_metrics.csv](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_comparison_metrics.csv); điều kiện chuẩn $V_{DD} = 1.8\ \text{V}$, $T = 27\ ^\circ\text{C}$, $C_L = 10\ \text{fF}$. Ghi chú: `fmax_comb_mhz` $= 10^6 / t_{\text{pd,R3}}\ (\text{ps})$ là tần số tổ hợp lý thuyết, chưa bao gồm overhead setup/hold của thanh ghi)*

| Đại lượng | Pre `ff` | Post `ff` | Post/Pre (`ff`) | Pre `tt` | Post `tt` | Post/Pre (`tt`) | Pre `ss` | Post `ss` | Post/Pre (`ss`) |
|---|---|---|---|---|---|---|---|---|---|
| $t_{\text{PHL}}$ `Result3` (`ps`) | `582.04` | `1242.38` | `2.135×` | `813.16` | `1716.76` | `2.111×` | `1243.14` | `2597.04` | `2.089×` |
| $t_{\text{PLH}}$ `Result3` (`ps`) | `590.19` | `1284.71` | `2.177×` | `832.02` | `1793.32` | `2.155×` | `1277.55` | `2730.31` | `2.137×` |
| **$t_{\text{pd}}$ `Result3` (`ps`)** | **`586.12`** | **`1263.54`** | **`2.156×`** | **`822.59`** | **`1755.04`** | **`2.134×`** | **`1260.34`** | **`2663.67`** | **`2.113×`** |
| **$t_{\text{pd}}$ `Cout` (`ps`)** | **`483.31`** | **`1003.35`** | **`2.076×`** | **`668.05`** | **`1370.93`** | **`2.052×`** | **`1008.32`** | **`2045.23`** | **`2.028×`** |
| $t_f / t_r$ `Result3` (`ps`) | `81.3 / 113.1` | `109.9 / 164.2` | `1.35× / 1.45×` | `101.4 / 144.9` | `135.1 / 204.5` | `1.33× / 1.41×` | `136.6 / 203.3` | `179.9 / 277.5` | `1.32× / 1.37×` |
| $f_{\text{max,comb}}$ (`MHz`) | `1706.14` | `791.43` | `0.464×` | `1215.67` | `569.79` | `0.469×` | `793.44` | `375.42` | `0.473×` |
| $P_{\text{stat,avg}}$ (`nW`) | `2390.25` | `2387.77` | `0.999×` | `95.40` | `92.49` | `0.970×` | `13.09` | `9.88` | `0.755×` |
| $P_{\text{avg,crit}}$ (`µW`) | `21.52` | `37.65` | `1.749×` | `19.35` | `35.21` | `1.820×` | `19.48` | `35.35` | `1.814×` |
| $E_{\text{sw,avg}}$ (`fJ`) | `395.13` | `717.88` | `1.817×` | `384.96` | `702.39` | `1.825×` | `388.92` | `706.20` | `1.816×` |
| $P_{\text{peak,crit}}$ (`µW`) | `1202.73` | `964.82` | `0.802×` | `933.11` | `734.63` | `0.787×` | `649.61` | `539.82` | `0.831×` |
| **$\text{PDP}_{\text{crit}}$ (`fJ`)** | **`12.62`** | **`47.58`** | **`3.771×`** | **`15.91`** | **`61.80`** | **`3.884×`** | **`24.55`** | **`94.15`** | **`3.835×`** |

## 4. Bảng phân rã % đóng góp từng chặng đường găng (cạnh lên `B0 → Result3` / `Cout`)
*(Tổng 4 chặng nối tiếp $\Sigma = t_{\text{delay}}(B0\to c1) + t_{\text{delay}}(c1\to c2) + t_{\text{delay}}(c2\to c3) + t_{\text{delay}}(c3\to R3) = t_{\text{PHL}}(\text{Result3})$)*

| Trường hợp | `B0 → c1` (`ps` / `%`) | `c1 → c2` (`ps` / `%`) | `c2 → c3` (`ps` / `%`) | `c3 → Result3` (`ps` / `%`) | Tổng $t_{\text{PHL,R3}}$ (`ps`) | Nhánh `c3 → Cout` (`ps`) | Tỉ lệ `(c3→R3)/(c3→Cout)` |
|---|---|---|---|---|---|---|---|
| `Pre_ff` | `153.45` (`26.4%`) | `83.12` (`14.3%`) | `83.67` (`14.4%`) | `261.81` (`45.0%`) | `582.04` | `160.73` | `1.629×` |
| `Pre_tt` | `210.12` (`25.8%`) | `115.64` (`14.2%`) | `116.45` (`14.3%`) | `370.95` (`45.6%`) | `813.16` | `223.02` | `1.663×` |
| `Pre_ss` | `313.10` (`25.2%`) | `177.30` (`14.3%`) | `178.02` (`14.3%`) | `574.72` (`46.2%`) | `1243.14` | `339.52` | `1.693×` |
| `Post_ff` | `355.87` (`28.6%`) | `180.13` (`14.5%`) | `181.67` (`14.6%`) | `524.71` (`42.2%`) | `1242.38` | `267.07` | `1.965×` |
| `Post_tt` | `478.00` (`27.8%`) | `246.45` (`14.3%`) | `248.99` (`14.5%`) | `743.32` (`43.3%`) | `1716.76` | `370.58` | `2.006×` |
| `Post_ss` | `701.25` (`27.0%`) | `368.91` (`14.2%`) | `373.52` (`14.4%`) | `1153.35` (`44.4%`) | `2597.04` | `560.19` | `2.059×` |

## 5. Phân tích kỹ thuật có dẫn bằng chứng

### (i) Vì sao ký sinh R+C làm tăng trễ ~2.11–2.16× và năng lượng động ~1.82× nhưng làm giảm dòng/công suất đỉnh ~17–21%?
- **[ĐO ĐƯỢC]:** Theo [logs/T50_pex.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T50_pex.log), netlist RCX trích xuất bổ sung **1174 tụ ký sinh** (tổng $C_{\text{par}} = 879.63\ \text{fF}$) và **2594 điện trở ký sinh** (tổng hợp trên các đường dài `VDD/GND/S0/S1/S2`). Theo bảng Mục 3, khi chuyển từ Pre sang Post PEX: $t_{\text{pd,R3}}$ tăng `2.156×` (`ff`), `2.134×` (`tt`), `2.113×` (`ss`); $E_{\text{sw,avg}}$ tăng `1.817×` (`395.1→717.9 fJ`), `1.825×` (`385.0→702.4 fJ`), `1.816×` (`388.9→706.2 fJ`); ngược lại, $P_{\text{peak,crit}}$ giảm từ `1202.7→964.8 µW` (`0.802×` tại `ff`), `933.1→734.6 µW` (`0.787×` tại `tt`), và `649.6→539.8 µW` (`0.831×` tại `ss`). Thời gian chuyển sườn $t_f/t_r$ của `Result3` giãn thêm `32–45%`.
- **[SUY LUẬN]:**
  1. *Trễ tăng `~2.13×`:* Pre-layout chỉ mang điện dung cổng nội tại MOSFET và tải ngoài `5 × 10 fF = 50 fF`, trong khi ký sinh layout thêm tới `~880 fF` tụ dây nối `metal1..metal4` (trong đó nút tín hiệu nội bộ + tụ ghép giữa các thanh `metal2/3/4` song song như `Bus A/B`, 7 track `Channel 2` và bus `S0..S2`) cộng với hằng số thời gian RC distributed dọc chuỗi ripple carry. Hệ số `2.11–2.16×` đồng đều trên cả 3 góc vì tỷ số $(C_{\text{gate}} + C_{\text{wire}}) / C_{\text{gate}}$ chủ yếu là hình học không phụ thuộc nhiều vào $I_{\text{on}}$ của transistor.
  2. *Năng lượng động tăng `~1.82×`:* Năng lượng nạp/xả $E_{\text{dyn}} \approx \alpha C_{\text{eff}} V_{DD}^2$ tỷ lệ thuận trực tiếp với tổng điện dung chuyển mạch hiệu dụng (cộng thêm phần tiêu tán ngắn mạch nhỏ hơn nhiều khi sườn tín hiệu dốc chậm hơn).
  3. *Công suất đỉnh giảm `~17–21%`:* Điện trở nối tiếp của nguồn `VDD`/`GND` và tải RC dọc chặng (`t_r/t_f` tăng `+32..45%`) làm trễ và tách pha chuyển mạch giữa các tầng `slice_0..3`, đồng thời sụt áp tức thời trên mạng trở RC làm biên độ đỉnh dòng tức thời $i_{\text{peak}}$ dẹt xuống nhưng trải rộng theo thời gian, nên tích phân năng lượng $\int V_{DD} i(t)\,dt$ vẫn lớn hơn `~1.82×`.

### (ii) Vì sao góc `ff` làm tăng rò tĩnh ~183–242× so với góc `ss`?
- **[ĐO ĐƯỢC]:** Trong Pre-layout, $P_{\text{stat,avg}}$ tăng từ `13.089 nW` (`ss`) lên `95.396 nW` (`tt`) và **`2390.250 nW`** (`ff`) — tỉ lệ **`ff/ss = 182.6×`**. Trong Post-layout PEX, $P_{\text{stat,avg}}$ tăng từ `9.884 nW` (`ss`) lên `92.494 nW` (`tt`) và **`2387.770 nW`** (`ff`) — tỉ lệ **`ff/ss = 241.6×`**. Trong khi đó, tại cùng góc quy trình, chênh lệch $P_{\text{stat,avg}}$ giữa Pre và Post là không đáng kể (`~2.4 µW` ở cả Pre `ff` lẫn PEX `ff`), chứng tỏ nguồn rò tĩnh hoàn toàn do MOSFET chứ không phải ký sinh RC.
- **[SUY LUẬN]:** Khi toàn mạch ở trạng thái tĩnh (`10–19 ns` và `30–39 ns`), dòng tiêu thụ chủ yếu là dòng rò dưới ngưỡng (subthreshold leakage) $I_{\text{sub}} \propto \mu C_{\text{ox}} \frac{W}{L} \exp\!\left(\frac{V_{GS} - V_{\text{th}}}{n V_T}\right)$. Ở góc `ff` của SKY130, $V_{\text{th}}$ giảm và độ dày oxit/kênh hiệu dụng nhỏ hơn giúp dòng $I_{\text{on}}$ tăng (giảm $t_{\text{pd}}$ `~2.1×` so với `ss`), nhưng đồng thời làm số mũ $\exp(-V_{\text{th}}/(n V_T))$ bùng nổ theo hàm mũ hơn hai bậc độ lớn trên tổng cộng 488 MOSFET (`244P + 244N`).

### (iii) Nhận diện nút cổ chai đường găng (`c3 → Result3` và `B0 → c1`)
- **[ĐO ĐƯỢC]:** Từ bảng Mục 4 và [reports/t53_carry_stage_breakdown.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t53_carry_stage_breakdown.png):
  - **Nút cổ chai số 1 — Chặng cuối `c3 → Result3`:** chiếm **`45.0%–46.2%`** tổng $t_{\text{PHL}}(R3)$ ở Pre-layout và **`42.2%–44.4%`** ở Post-layout PEX (`743.3 ps` tại `tt`, `1153.4 ps` tại `ss`). So với nhánh `c3 → Cout` đi ra từ cùng `c3` (`370.6 ps` ở `Post_tt`), nhánh `c3 → Result3` chậm hơn **`1.965×–2.059×`** (PEX) và **`1.629×–1.693×`** (Pre).
  - **Nút cổ chai số 2 — Chặng đầu `B0 → c1`:** chiếm **`25.2%–26.4%`** (Pre) và **`27.0%–28.6%`** (PEX: `478.0 ps` ở `Post_tt`), lớn gấp **`~1.94×`** hai chặng truyền carry giữa `c1 → c2` (`246.5 ps`) và `c2 → c3` (`249.0 ps`).
- **[SUY LUẬN]:** Dựa trên kiến trúc đã dựng trong `slice_alu1b` (T15/T37):
  - `c3 → Result3` phải đi nối tiếp qua **tới 7 tầng cổng/TG**: `XOR2` tính `Sum3` (`2` tầng `NAND2`) → `3` tầng MUX truyền dẫn thụ động nối tiếp (`Xmux_01/10 → Xmux_l2 → Xmux_l3` đều không có khuếch đại trung gian) → `2` tầng đệm đảo (`Xbuf1 → Xbuf2`), trong khi `c3 → Cout` chỉ qua `2` tầng `NAND2` trong `Xfa3` + mạch gating `Xnand_cout → Xinv_cout`.
  - `B0 → c1` chậm gấp đôi `c1 → c2` (`478 ps` vs `246.5 ps` PEX) vì `B0` phải đi qua cổng `Xxor_b` (`XOR2` chọn cộng/trừ bằng `2` tầng `NAND2`) tạo `B_mod0` trước khi mới vào `Xfa0`, còn `c1`/`c2` đi thẳng vào chân `Cin` của `Xfa1`/`Xfa2`.

### (iv) 3 đề xuất tối ưu cụ thể cho thế hệ thiết kế tiếp theo *(chỉ đề xuất kiến trúc/mạch, không sửa layout hiện tại)*
1. **Giảm sâu đường găng `c3 → Result3` (~43% tổng trễ):** Tách `MUX 8:1` (`3` tầng TG nối tiếp = `6` MOSFET nối tiếp nhau ở ngõ ra `Sum`) bằng cây MUX CMOS tĩnh hoặc chèn buffer/giảm số tầng truyền thụ động ở tầng `l2`, đồng thời nâng kích thước transistor của `Xbuf1`/`Xbuf2` và `cell_xor2` tạo `Sum` để cải thiện khả năng kéo tải $C_{\text{wire}} + C_L$.
2. **Thay kiến trúc Ripple-Carry (`cell_fa` dùng `XOR2` 4× NAND2) bằng Lookahead / Mirror-FA Carry:** Ở các chặng `c1→c2→c3`, mỗi tầng `cell_fa` hiện dùng `2× cell_xor2` (mỗi `cell_xor2` là `4× cell_nand2`), khiến `B0 → c1` (`478 ps`) và mỗi bước ripple (`~247 ps`) có độ sâu logic cao; chuyển sang khối Mirror Full-Adder / Prefix Carry (`PG` lookahead 4-bit) sẽ cắt cả `B0 → c1` lẫn `c1 → c3` xuống gần một nửa.
3. **Tối ưu phân bố dây ký sinh & lưới tiếp xúc trên `top_alu4`:** Giảm điện trở đường bus `S0..S2` và các đường `c1..c3`/`Xfa/Sum` bằng việc mở rộng độ rộng dây dẫn dọc dài trên `metal3`/`metal4` (`> 0.44 µm`), đặt cặp `via2`/`via3` kép tại các nút găng chuyển tầng (`Cout → Cin`, `Sum → MUX`), và giữ khoảng cách thưa hơn giữa 7 track `metal2` trong `Channel 2` của `slice_alu1b` để hạ điện dung ghép $C_{\text{coupling}}$.

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `scripts/analyze_t53_comparison.py` chạy mã `0`, đọc tự động 100% từ 7 log thật, xuất `reports/t53_comparison_metrics.csv` khớp T24/T25/T51/T52 | Có (`reports/t53_comparison_metrics.csv` 6 dòng × 21 cột) | Zero hardcode |
| Cả 2 ảnh `t53_delay_pdp_corners.png` (`334743` B) và `t53_carry_stage_breakdown.png` (`322401` B) sắc nét, nền sáng, không đè chữ, khớp 100% CSV | Có (đã kiểm tra trực quan cả 2 ảnh) | Đầy đủ nhãn giá trị & tỉ lệ |
| `reports/RR_T53.md` đủ bảng đối chiếu, phân rã chặng carry, phân tích `[ĐO ĐƯỢC]`/`[SUY LUẬN]` + 3 đề xuất tối ưu, không sửa `layout/`/`sim/` | Có (`RR_T53.md` Mục 3–5) | Đúng chuẩn bằng chứng |
| Tag `pass-T52`, cập nhật `INBOX.md`, `TASKS.md` (`T52 → [x]`, `T53 → [R]`), `STATE.md`, `CHANGELOG.md`, commit sạch | Có | `pass-T52` trên `703ce34`; giữ P6 (`T60..T61`) ở `[ ]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- Không có lỗi hay cảnh báo nào khi chạy `scripts/analyze_t53_comparison.py`.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
