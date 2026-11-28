# HƯỚNG DẪN QUY TRÌNH – VLSI FINAL LAB: 4-bit ALU (8 phép)

## 1. Ba bên và vai trò
| Bên | Vai trò | KHÔNG được làm |
|---|---|---|
| Bạn (người duyệt) | Chuyển Task Card/Run Report giữa hai AI, quyết định cuối, tự kiểm tra file gốc ở các mốc quan trọng | – |
| Gemini | Giám sát: ra Task Card, review bằng chứng, phán quyết PASS/FAIL | Chạy lệnh, tự đưa số liệu |
| Antigravity | Thực thi lệnh, tổ chức file, ghi tiến độ | Tự phán quyết PASS, tự đổi spec |

## 2. Thứ tự dùng file
1. Copy thư mục `alu4/` vào máy (đặt làm gốc dự án, ví dụ `~/VLSI/alu4/`).
2. Dán `docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md` vào Antigravity (mở đúng thư mục `alu4/`).
3. Dán `01_GEMINI_PROMPT.md` vào Gemini.
4. Mở `alu4/DECISIONS.md`, điền các mục OPEN (chủ yếu tụ tải, độ rộng xung...). Xong mới bắt đầu task T10 trở đi.

## 3. Vòng lặp mỗi task
1. Gemini ra Task Card (1 task).
2. Bạn dán Task Card vào Antigravity (Antigravity ghi vào `INBOX.md` → `TASKS.md` trước khi làm).
3. Antigravity làm, cập nhật `STATE.md`, trả Run Report (theo mẫu `reports/RUN_REPORT_TEMPLATE.md`).
4. Bạn dán Run Report (và trích đoạn log nếu Gemini đòi) cho Gemini.
5. Gemini trả phán quyết. Bạn dán phán quyết vào Antigravity để ghi vào `TASKS.md`/`CHANGELOG.md`.
6. Ở mốc quan trọng (DRC, LVS, delay, bảng chức năng): bạn tự mở file gốc kiểm lại.

## 4. Vì sao chống mất việc được
- Mọi chỉ thị đều được GHI RA FILE trước khi làm (INBOX → TASKS), không dựa vào trí nhớ hội thoại.
- `STATE.md` luôn có mục "RESUME HERE": phiên mới hoặc sau khi hết bộ nhớ chỉ cần đọc 3 file nhỏ là làm tiếp được.
- Log dài đưa vào file, không dán vào chat.
- Mỗi task nhỏ, một việc một lúc, có commit git riêng để quay lại được.

## 5. Giới hạn cần nhớ
Prompt không đảm bảo AI không sai. Bắt buộc có log gốc làm bằng chứng và bạn kiểm chéo mẫu ngẫu nhiên.
