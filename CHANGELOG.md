# CHANGELOG.md – LỊCH SỬ (append-only; mỗi dòng: giờ | Task | việc | file chính | kết quả)

---
Sat Nov 28 19:52:12 +07 2026 | T901 | Liệt kê 9 file :Zone.Identifier (chờ xác nhận xoá); tạo reports/ & docs/; chuyển 3 file .md; sửa tham chiếu docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md | INBOX.md, TASKS.md, STATE.md, reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md | Đang chờ xác nhận xoá :Zone.Identifier

Sat Nov 28 19:54:56 +07 2026 | T901 | Xoá đúng 9 file :Zone.Identifier theo xác nhận; find còn 0; kiểm tra ls -R (chưa git commit) | TASKS.md, STATE.md, CHANGELOG.md | T901 hoàn thành theo xác nhận của người dùng

Sat Nov 28 19:54:56 +07 2026 | T901 | Xoá đúng 9 file :Zone.Identifier theo xác nhận; find còn 0; kiểm tra ls -R (chưa git commit) | TASKS.md, STATE.md, CHANGELOG.md | T901 hoàn thành theo xác nhận của người dùng

Sat Nov 28 20:11:40 +07 2026 | T00 | Kiểm tra môi trường: 4 công cụ THIẾU trên host WSL (EXIT_CODE 127), phát hiện trong Docker hpretl/iic-osic-tools:latest; sky130A & 4 file cốt lõi & 3 corner tt/ss/ff ĐẠT tại ~/.ciel/.../sky130A; dừng theo Điều kiện dừng khi thiếu | logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, STATE.md, TASKS.md | Cần quyết định (bị chặn [!] — chờ người dùng)

Sat Nov 28 20:17:16 +07 2026 | T00 | Ghi nhận quyết định Hướng 1 (Docker hpretl/iic-osic-tools); giữ T00 ở [!] chờ Task Card T00 bản mới; không cài đặt/sudo/docker pull|rm|update; chưa tạo 9 thư mục và chưa git init | INBOX.md, STATE.md, TASKS.md, CHANGELOG.md | Đang chờ Task Card T00 bản mới

Sat Nov 28 20:22:36 +07 2026 | T00 | Khóa image hpretl/iic-osic-tools@sha256:2a37a0e0...; tạo scripts/run_eda.sh; xác minh 4 công cụ, magic qua xvfb-run, sky130A (4 file + tt/ff/ss), WSLg, 9 thư mục + 14 .gitkeep, git init; dừng trước commit do thiếu user.name/user.email | scripts/run_eda.sh, logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, STATE.md, TASKS.md | Cần quyết định / READY_FOR_REVIEW phần kiểm tra (T00 → [R], thêm T02)