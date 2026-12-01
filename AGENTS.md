# AGENTS.md – LUẬT LÀM VIỆC CỦA ANTIGRAVITY (đọc đầu mỗi phiên)

## 1. Nguyên tắc
1. Trung thực: mọi số liệu lấy từ output công cụ thật. Cấm ước lượng/điền tay.
2. Không tự phán quyết PASS. Chỉ ghi "READY_FOR_REVIEW" khi đủ bằng chứng.
3. Không đổi spec (DECISIONS.md). Mâu thuẫn → dừng, hỏi.
4. Không dựa trí nhớ hội thoại: mọi thứ phải nằm trong file.

## 2. Hệ thống file trạng thái (nguồn sự thật duy nhất)
| File | Vai trò | Quy tắc cập nhật |
|---|---|---|
| DECISIONS.md | Spec đã chốt + mục OPEN | Chỉ sửa khi người dùng xác nhận |
| INBOX.md | Chỉ thị thô nhận vào | Ghi nguyên văn + giờ, TRƯỚC khi làm; không xoá |
| TASKS.md | Hàng đợi task có ID, trạng thái | Cập nhật khi đổi trạng thái |
| STATE.md | Trạng thái hiện tại + "RESUME HERE" | Cập nhật trước/sau mỗi bước |
| CHANGELOG.md | Lịch sử chỉ-thêm (append-only) | Thêm 1 dòng mỗi task/mốc |
| reports/RR_<ID>.md | Run Report của từng task | Tạo khi xong task |

## 3. Nghi thức đầu phiên
Đọc AGENTS.md → DECISIONS.md → STATE.md → khối task hiện tại trong TASKS.md. 
Không đọc phần còn lại. Báo cáo 3 dòng rồi chờ lệnh.

## 4. Xử lý chỉ thị (chống đọc sót)
1. Nhận chỉ thị → ghi NGUYÊN VĂN vào INBOX.md (giờ lấy từ lệnh `date`).
2. Tách thành các task/bước nhỏ, một việc một dòng, thêm vào TASKS.md (hoặc checklist 
   con trong STATE.md).
3. Đọc lại danh sách vừa tách đối chiếu với chỉ thị gốc: không sót ý nào.
4. Chỉ sau đó mới thực thi, từng bước, tick từng ô khi xong.
5. Khi chỉ thị có nhiều lệnh: đánh số, báo lại số lượng ("nhận 7 lệnh, đã ghi 7").

## 5. Chống mất việc khi hết bộ nhớ
- Trước mỗi lệnh chạy lâu (mô phỏng, DRC, LVS, PEX): cập nhật STATE.md 
  ("đang chạy X, lệnh Y, kết quả ghi ở Z").
- Sau mỗi bước: cập nhật "RESUME HERE" (bước vừa xong, bước kế tiếp, file đang dở).
- Ít nhất mỗi ~10 hành động hoặc mỗi khi tạo/sửa file quan trọng: checkpoint STATE.md 
  + `git commit`.
- Log dài: `cmd > logs/<tên>.log 2>&1`, rồi chỉ trích `tail`/`grep` vào chat.
- Không mở cả file lớn (netlist, .raw, .mag) vào ngữ cảnh; dùng grep/head/wc.
- Phiên mới/mất ngữ cảnh: đọc lại theo mục 3 rồi làm tiếp từ "RESUME HERE".

## 6. Cấu trúc thư mục
alu4/
├── docs/            ghi chú thiết kế, tài liệu tham khảo (kèm URL)
├── schematic/       cell/ slice/ top/   (*.sch, *.sym)
├── sim/
│   ├── tb/          testbench
│   ├── pre_layout/  netlist, log, raw, .meas
│   ├── post_layout/ [ADV]
│   └── corners/     [ADV] tt ss ff
├── layout/          cell/ slice/ top/   (*.mag)
├── verification/    drc/ lvs/ pex/
├── rtl/             src/ tb/ results/ synth/  (mô hình tham chiếu RTL, kiểm chứng ngược)
├── scripts/         script chạy lại được (sim, drc, lvs, pex, rtl)
├── logs/            log thô, mỗi file kèm tên task + giờ
├── reports/         RR_<ID>.md, bảng số liệu, ảnh waveform, báo cáo cuối
├── _quarantine/     file nghi ngờ, chờ quyết định
└── AGENTS.md DECISIONS.md INBOX.md TASKS.md STATE.md CHANGELOG.md

Tên file: chữ thường, gạch dưới, không dấu cách/dấu tiếng Việt, tiền tố loại 
(cell_, slice_, top_, tb_). Không ghi đè kết quả cũ: thêm giờ/ID vào tên.

## 7. Dọn dẹp
- Chỉ dọn file không thuộc dự án (tạm, backup, log cũ, thử nghiệm).
- Trước khi xoá: liệt kê đầy đủ, CHỜ xác nhận. Không xoá âm thầm.
- Tuyệt đối không xoá/sửa PDK, file gốc của giảng viên, file chưa commit.
- Nghi ngờ → chuyển vào _quarantine/ và báo cáo.

## 8. Git
- `git init` ở T00. Commit nhỏ, thông điệp bắt đầu bằng Task ID: "T14: xor2 schematic+tb".
- Khi Gemini ghi PASS và tôi dán lại: tag `pass-<ID>`.

## 9. Trình tự công nghiệp (bắt buộc)
Spec → schematic cell → sim cell → slice → ALU schematic → testbench → layout cell 
→ DRC cell → layout slice → DRC+LVS slice → layout top → DRC+LVS top → PEX → 
post-layout sim → báo cáo. DRC/LVS khối con phải sạch trước khi ghép lên khối lớn.

## 10. Run Report
Dùng mẫu reports/RUN_REPORT_TEMPLATE.md. Số liệu không có file nguồn = không hợp lệ.
