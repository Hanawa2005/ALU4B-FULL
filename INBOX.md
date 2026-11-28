# INBOX.md – CHỈ THỊ THÔ (append-only, không xoá)
Quy tắc: ghi NGUYÊN VĂN chỉ thị + giờ + nguồn (USER/GEMINI) TRƯỚC khi làm. 
Sau khi tách thành task, ghi "→ đã chuyển thành T__" cạnh mục.

---
### [Sat Nov 28 19:51:11 +07 2026] Nguồn: USER → đã chuyển thành T901
```
Việc dọn dẹp ban đầu (task T901), thực hiện đúng theo AGENTS.md:
1. Liệt kê tất cả file có tên kết thúc bằng ":Zone.Identifier" trong dự án. 
   CHỜ tôi xác nhận rồi mới xoá.
2. Tạo reports/ và docs/ nếu chưa có. Chuyển RUN_REPORT_TEMPLATE.md vào reports/. 
   Chuyển 00_HUONG_DAN_QUY_TRINH.md và 02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md vào docs/.
3. Kiểm tra mọi tham chiếu đường dẫn trong các file .md vẫn đúng sau khi chuyển.
4. Ghi chỉ thị này vào INBOX.md, tạo T901 trong TASKS.md, cập nhật STATE.md và 
   CHANGELOG.md. Báo lại: "nhận N lệnh, đã ghi N".
Chưa làm T00 cho đến khi tôi gửi Task Card.
```


### [Sat Nov 28 19:54:35 +07 2026] Nguồn: USER → đã chuyển thành T901 (xác nhận & hoàn tất)
```
Xác nhận: xoá đúng 9 file :Zone.Identifier đã liệt kê, không xoá gì khác.
Sau khi xoá:
1. Chạy lại lệnh find để chứng minh còn 0 file :Zone.Identifier.
2. Chạy `ls -R` (sâu 2 cấp) để cho thấy đường dẫn MỚI của 3 file đã chuyển 
   (reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, 
   docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md).
3. Ghi vào CHANGELOG.md và STATE.md. Chưa commit git vì git init thuộc T00.
4. T901 là việc dọn dẹp, tôi tự duyệt: ghi "T901 hoàn thành theo xác nhận của 
   người dùng" vào TASKS.md. Chưa làm T00.
```


### [Sat Nov 28 19:54:35 +07 2026] Nguồn: USER → đã chuyển thành T901 (xác nhận & hoàn tất)
```
Xác nhận: xoá đúng 9 file :Zone.Identifier đã liệt kê, không xoá gì khác.
Sau khi xoá:
1. Chạy lại lệnh find để chứng minh còn 0 file :Zone.Identifier.
2. Chạy `ls -R` (sâu 2 cấp) để cho thấy đường dẫn MỚI của 3 file đã chuyển 
   (reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, 
   docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md).
3. Ghi vào CHANGELOG.md và STATE.md. Chưa commit git vì git init thuộc T00.
4. T901 là việc dọn dẹp, tôi tự duyệt: ghi "T901 hoàn thành theo xác nhận của 
   người dùng" vào TASKS.md. Chưa làm T00.
```


### [Sat Nov 28 20:09:47 +07 2026] Nguồn: USER (Task Card từ Gemini) → đã chuyển thành T00
```
TASK CARD — T00 
Task ID: T00
Bước: P0 — Khởi tạo & kiểm tra môi trường công cụ, PDK sky130A, cây thư mục và Git
Mục tiêu: Kiểm tra (chỉ đọc) sự sẵn có và phiên bản của 4 công cụ (xschem, ngspice, magic, netgen), xác minh PDK_ROOT và các file cốt lõi của sky130A, chuẩn hóa 9 thư mục dự án theo AGENTS.md mục 6 (kèm .gitkeep), khởi tạo Git, cập nhật STATE.md, TASKS.md, CHANGELOG.md và tạo commit mốc T00.
Đầu vào: DECISIONS.md, TASKS.md, AGENTS.md, STATE.md, CHANGELOG.md (hiện có trong thư mục dự án) và môi trường hệ điều hành hiện tại.
Hành động yêu cầu:
Ràng buộc an toàn bắt buộc: Chỉ ĐỌC và KIỂM TRA môi trường; cấm cài đặt phần mềm, cấm sửa PDK, cấm dùng sudo. Mọi lệnh kiểm tra/tìm kiếm/git đều chạy kèm timeout 30 và ghi nguyên văn lệnh, exit code, stdout/stderr vào logs/T00_env_check.log.
Kiểm tra đường dẫn và phiên bản 4 công cụ:
timeout 30 which xschem ngspice magic netgen
timeout 30 xschem --version — [TỪ TÀI LIỆU] Cờ -v / --version ("Print version information and exit") xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html).
timeout 30 netgen -batch — [TỪ TÀI LIỆU] Chạy netgen -batch không kèm command_line sẽ in phiên bản và thoát, xác minh tại [Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html).
echo "version; quit" | timeout 30 magic -d NULL -noconsole — [TỪ TÀI LIỆU] Tùy chọn -d NULL và -noconsole xác minh tại [Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html); lệnh nội bộ version và quit có trong [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html).
timeout 30 ngspice --version — [CHƯA XÁC MINH] Chưa trích được nguyên văn dòng mô tả cờ --version trực tiếp từ [Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml); chạy với timeout 30 và ghi nhận nguyên văn stdout/stderr + exit code thực tế (nếu không hỗ trợ thì chạy thêm timeout 30 ngspice -v và ghi log).
Lưu ý xử lý exit code: Nếu lệnh trả về exit code khác 0 hoặc 124 (timeout), ghi nguyên văn exit code + stdout/stderr vào log để bước review đánh giá, không tự suy diễn.
Kiểm tra PDK_ROOT và tìm PDK sky130A:
In biến môi trường: timeout 30 env | grep -E '^(PDK|PDK_ROOT)='
Kiểm tra trực tiếp thư mục mặc định của Volare (chỉ đọc): timeout 30 ls -la ~/.volare 2>/dev/null — [TỪ TÀI LIỆU] Vị trí PDK_ROOT mặc định của Volare là ~/.volare ([chipfoundry/volare – Readme.md](https://github.com/chipfoundry/volare/blob/main/Readme.md)).
Nếu PDK_ROOT chưa đặt hoặc không thấy $PDK_ROOT/sky130A: không đoán, chạy tìm kiếm có giới hạn độ sâu:
timeout 30 find "$HOME" -maxdepth 7 -name "sky130A" -type d 2>/dev/null
timeout 30 find /usr /opt -maxdepth 5 -name "sky130A" -type d 2>/dev/null — [TỪ TÀI LIỆU] Vị trí cài đặt mặc định của open_pdks là /usr/local/share/pdk/ (hoặc /usr/share/pdk/ khi dùng --prefix=/usr) ([Installing Open_PDKs 1.0](https://opencircuitdesign.com/open_pdks/install.html); [Open_PDKs-1.0 Reference Page](https://opencircuitdesign.com/open_pdks/reference.html)).
Khi xác định được sky130A, kiểm tra tồn tại và kích thước (timeout 30 ls -la) của 4 file:
libs.tech/xschem/xschemrc
libs.tech/magic/sky130A.magicrc
libs.tech/netgen/sky130A_setup.tcl
libs.tech/ngspice/sky130.lib.spice
Trích các dòng khai báo .lib trong sky130.lib.spice (timeout 30 grep -nE '^\s*\.lib\b' ...) để xác minh sự có mặt của 3 corner tt, ss, ff.
Điều kiện dừng khi thiếu: Nếu thiếu bất kỳ công cụ nào hoặc không tìm thấy sky130A / 1 trong 4 file cốt lõi → ghi rõ "THIẾU" kèm nguyên văn bằng chứng vào logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, dừng lại và chờ quyết định của người dùng.
Chuẩn hóa cây thư mục đúng AGENTS.md mục 6:
Tạo đủ 9 thư mục: schematic/, sim/, layout/, verification/, scripts/, logs/, reports/, docs/, _quarantine/.
Tạo file .gitkeep trong các thư mục đang rỗng thuộc 9 thư mục trên để chúng nằm trong commit.
Ghi nhận cây thư mục (timeout 30 find . -maxdepth 2 -not -path '*/.git*' | sort) vào logs/T00_env_check.log.
Cập nhật tài liệu trạng thái & khởi tạo Git:
Điền mục "Công cụ & đường dẫn môi trường" trong STATE.md theo đúng dữ liệu đo được từ logs/T00_env_check.log (mục nào thiếu ghi THIẾU).
Viết reports/env_check.md và reports/RR_T00.md (trích dẫn lệnh, file log, số dòng và kết quả).
Cập nhật TASKS.md (chuyển trạng thái T00 → [R]) và thêm mục mốc T00 vào CHANGELOG.md.
Chạy timeout 30 git init (nếu chưa khởi tạo).
Kiểm tra danh tính Git: timeout 30 git config user.name và timeout 30 git config user.email.
Nếu thiếu user.name hoặc user.email: DỪNG trước bước git commit, không tự đặt giá trị bịa, báo rõ trong reports/RR_T00.md để người dùng cung cấp giá trị đặt ở mức repo (git config user.name ... / git config user.email ..., không dùng --global).
Nếu đã có đủ cả hai: stage các file/thư mục hợp lệ và chạy timeout 30 git commit -m "T00: kiểm tra môi trường", ghi timeout 30 git log -n 1 --stat vào log/report.
Đầu ra bắt buộc (đường dẫn file):
logs/T00_env_check.log
reports/env_check.md
reports/RR_T00.md
STATE.md (đã điền mục "Công cụ & đường dẫn môi trường")
TASKS.md (đã cập nhật T00 → [R])
CHANGELOG.md (đã ghi mốc T00)
.gitkeep trong các thư mục rỗng thuộc 9 thư mục của AGENTS.md mục 6
Tiêu chí PASS (đo được):
Không có lệnh cài đặt phần mềm, sửa PDK hay sudo nào được thực thi.
Mọi lệnh đều chạy kèm timeout 30 và có log nguyên văn (lệnh, exit code, stdout/stderr) trong logs/T00_env_check.log.
Cả 4 công cụ (xschem, ngspice, magic, netgen) đều có đường dẫn thực thi hợp lệ và in ra chuỗi phiên bản cụ thể trong logs/T00_env_check.log (nếu có exit code khác 0 hoặc 124, log phải ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL).
Xác định được sky130A hợp lệ; 4 file (xschemrc, sky130A.magicrc, sky130A_setup.tcl, sky130.lib.spice) tồn tại, đọc được, kích thước > 0 byte; sky130.lib.spice xác nhận đủ 3 corner tt, ss, ff.
Cây thư mục khớp đúng 9 thư mục của AGENTS.md mục 6, các thư mục rỗng có .gitkeep.
Git repo đã khởi tạo; nếu đã có user.name/user.email thì đã có commit "T00: kiểm tra môi trường" (chứa đủ 9 thư mục); nếu thiếu danh tính Git thì dừng đúng quy trình để hỏi người dùng và không tự bịa giá trị.
STATE.md (mục "Công cụ & đường dẫn môi trường"), TASKS.md (T00 → [R]), CHANGELOG.md, reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)
[Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html)
[Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml)
[chipfoundry/volare – Readme.md](https://github.com/chipfoundry/volare/blob/main/Readme.md)
[Installing Open_PDKs version 1.0 – Open Circuit Design](https://opencircuitdesign.com/open_pdks/install.html)
[Open_PDKs-1.0 Reference Page](https://opencircuitdesign.com/open_pdks/reference.html)
```


### [Sat Nov 28 20:17:16 +07 2026] Nguồn: USER → ghi nhận cho T00 (chờ Task Card T00 bản mới)
```
Quyết định của người dùng: chọn HƯỚNG 1 (dùng Docker hpretl/iic-osic-tools). 
Từ giờ cho tới khi có Task Card T00 bản mới từ bên giám sát:
- Không cài đặt gì trên host WSL, không sudo, không docker pull/rm/update.
- Chưa tạo 9 thư mục, chưa git init (sẽ nằm trong card mới).
- Ghi chỉ thị này vào INBOX.md; giữ T00 ở trạng thái [!] chờ card mới.
- Báo lại "nhận N lệnh, đã ghi N". Ở lần này, các việc khám phá ngoài Task Card 
  (như chạy thử trong Docker) phải hỏi tôi trước.
```


### [Sat Nov 28 20:20:00 +07 2026] Nguồn: USER (Task Card từ Gemini) → đã chuyển thành T00 (Bản Docker iic-osic-tools)
```
TASK CARD — T00 (Bản Docker iic-osic-tools)
Task ID: T00
Bước: P0 — Khởi tạo & kiểm tra môi trường Docker (hpretl/iic-osic-tools), PDK sky130A trong container, cây thư mục và Git
Mục tiêu: Khóa cố định Docker image hpretl/iic-osic-tools bằng Image ID/Digest cục bộ; xây dựng wrapper script scripts/run_eda.sh dùng chung cho toàn dự án; xác minh bên trong container 4 công cụ (xschem, ngspice, magic, netgen), khả năng chạy magic không GUI, PDK sky130A nội bộ (bỏ qua hoàn toàn ~/.ciel trên host) cùng 4 file cốt lõi và 3 corner tt/ss/ff; kiểm tra tiền đề WSLg (chỉ đọc); chuẩn hóa 9 thư mục + .gitkeep, khởi tạo Git và cập nhật STATE.md, TASKS.md, CHANGELOG.md.
Đầu vào: DECISIONS.md, TASKS.md, AGENTS.md, STATE.md, CHANGELOG.md và Docker daemon cùng image hpretl/iic-osic-tools đã có sẵn trên máy.
Hành động yêu cầu:
Ràng buộc an toàn bắt buộc: Chỉ ĐỌC và KIỂM TRA môi trường; cấm docker pull, cấm docker rm/docker rmi, cấm docker update, cấm cài đặt phần mềm trên host hay trong container, cấm sửa PDK, cấm dùng sudo. Bỏ qua hoàn toàn PDK ~/.ciel trên host (không mount, không tham chiếu). Mọi lệnh chạy kèm timeout 30 và ghi nguyên văn lệnh, exit code, stdout/stderr vào logs/T00_env_check.log.
Khóa Docker image cục bộ & kiểm tra metadata image (trên host WSL):
timeout 30 docker --version
timeout 30 docker images --digests --no-trunc hpretl/iic-osic-tools — [TỪ TÀI LIỆU] Cờ --digests và --no-trunc xác minh tại [docker image ls – Docker Docs](https://docs.docker.com/reference/cli/docker/image/ls/).
Lấy chính xác Image ID và RepoDigest (nếu không phải <none>) của bản image đang có sẵn để khóa cứng.
Kiểm tra Entrypoint, Cmd, Env mặc định của image bằng lệnh chỉ đọc: timeout 30 docker image inspect --format 'Entrypoint={{json .Config.Entrypoint}} Cmd={{json .Config.Cmd}} Env={{json .Config.Env}}' <IMAGE_ID> — [CHƯA XÁC MINH] Cấu trúc ENTRYPOINT cụ thể của bản image đang lưu cục bộ trên máy chưa được xác minh từ README, nên bắt buộc inspect trước khi viết wrapper.
Nếu không tìm thấy image hpretl/iic-osic-tools cục bộ hoặc Docker daemon lỗi → ghi rõ "THIẾU" kèm bằng chứng, dừng và chờ quyết định của người dùng.
Tạo wrapper script dùng chung scripts/run_eda.sh:
[TỪ TÀI LIỆU] Theo(https://github.com/iic-jku/IIC-OSIC-TOOLS):
Mount thư mục gốc dự án trên host vào /foss/designs trong container (-v "$PROJ_ROOT:/foss/designs", -w /foss/designs).
Đặt biến môi trường chuyển sang sky130A: PDK=sky130A, PDKPATH=$PDK_ROOT/$PDK, STD_CELL_LIBRARY=sky130_fd_sc_hd, SPICE_USERINIT_DIR=$PDKPATH/libs.tech/ngspice, KLAYOUT_PATH=$PDKPATH/libs.tech/klayout (giữ đúng PDK_ROOT nội bộ đọc được từ docker image inspect ở bước 1; không trỏ ra host).
Giữ quyền file đồng bộ với user host qua UID/GID ($(id -u):$(id -g) hoặc biến CONTAINER_USER/CONTAINER_GROUP tùy kết quả inspect entrypoint).
Script scripts/run_eda.sh phải:
Khóa cứng biến IMAGE_REF bằng Image ID hoặc RepoDigest thu được ở bước 1 (không dùng tag trôi :latest).
Chạy chế độ không GUI mặc định (docker run --rm ...), nhận lệnh cần chạy làm tham số (./scripts/run_eda.sh "<cmd>"), và cấp quyền thực thi chmod +x scripts/run_eda.sh.
(Tùy chọn mở rộng) Có thể chừa chế độ --gui (chưa cần test cửa sổ trong T00, dành cho T02).
Kiểm tra TRONG container thông qua scripts/run_eda.sh:
Kiểm tra môi trường PDK và mount: timeout 30 ./scripts/run_eda.sh 'pwd && id && env | grep -E "^(PDK|PDK_ROOT|PDKPATH|STD_CELL_LIBRARY|SPICE_USERINIT_DIR|IIC_OSIC_TOOLS_VERSION)="'
Kiểm tra đường dẫn và phiên bản 4 công cụ:
timeout 30 ./scripts/run_eda.sh 'which xschem ngspice magic netgen'
timeout 30 ./scripts/run_eda.sh 'xschem --version' — [TỪ TÀI LIỆU] Cờ -v/--version xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html).
timeout 30 ./scripts/run_eda.sh 'netgen -batch' — [TỪ TÀI LIỆU] Chạy không kèm command_line sẽ in phiên bản và thoát ([Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)).
timeout 30 ./scripts/run_eda.sh 'ngspice --version' — [CHƯA XÁC MINH] Chưa trích nguyên văn mô tả cờ từ [Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml); ghi nguyên văn kết quả (nếu lỗi thử ngspice -v).
Kiểm tra magic chạy không GUI: timeout 30 ./scripts/run_eda.sh 'echo "version; quit" | magic -d NULL -noconsole' — [TỪ TÀI LIỆU] Cờ -d NULL -noconsole xác minh tại [Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html) và lệnh version/quit tại [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html). Nếu magic báo lỗi liên quan DISPLAY/Tcl/Tk, ghi nguyên văn lỗi và thử nghiệm 1 phương án xử lý trong container (ví dụ đặt DISPLAY= rỗng hoặc kiểm tra xem có xvfb-run hay không — [CHƯA XÁC MINH], chỉ kiểm tra đọc, không cài thêm), ghi rõ kết quả vào log.
Kiểm tra sky130A trong container ($PDK_ROOT/sky130A):
timeout 30 ./scripts/run_eda.sh 'ls -la "$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc" "$PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc" "$PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'
Kiểm tra 3 corner tt, ss, ff: timeout 30 ./scripts/run_eda.sh 'grep -nE "^[[:space:]]*\.lib\b" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'
Xử lý exit code & thiếu dữ liệu: Nếu bất kỳ công cụ/file PDK cốt lõi nào thiếu → ghi "THIẾU" kèm bằng chứng, dừng và chờ quyết định người dùng. Nếu lệnh in phiên bản trả về exit code khác 0 hoặc 124 (timeout), ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL.
Kiểm tra điều kiện tiền đề GUI trên host WSL2 (chỉ đọc, chưa mở cửa sổ):
timeout 30 env | grep -E '^(DISPLAY|WAYLAND_DISPLAY|WSL_DISTRO_NAME|XDG_RUNTIME_DIR)='
timeout 30 ls -la /tmp/.X11-unix /mnt/wslg 2>&1
Ghi nhận hiện trạng vào reports/env_check.md để chuẩn bị cho task T02 (kiểm chứng mở GUI xschem và magic qua WSLg hoặc dự phòng noVNC).
Chuẩn hóa 9 thư mục (AGENTS.md mục 6) + .gitkeep:
Đảm bảo tồn tại đủ 9 thư mục: schematic/, sim/, layout/, verification/, scripts/, logs/, reports/, docs/, _quarantine/.
Tạo .gitkeep trong các thư mục rỗng thuộc 9 thư mục trên để nằm trong commit.
Chụp cây thư mục vào log: timeout 30 find . -maxdepth 2 -not -path '*/.git*' | sort.
Cập nhật tài liệu & khởi tạo Git:
Điền mục "Công cụ & đường dẫn môi trường" trong STATE.md (ghi rõ: Docker Image ID/Digest đã khóa, đường dẫn wrapper scripts/run_eda.sh, phiên bản 4 công cụ, PDK_ROOT và đường dẫn 4 file sky130A trong container, ghi chú bỏ qua ~/.ciel trên host, hiện trạng tiền đề WSLg).
Viết reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Cập nhật TASKS.md: chuyển T00 → [R] và thêm mục T02 (P0 — Kiểm chứng mở GUI xschem và magic từ container iic-osic-tools trên WSL2 qua WSLg hoặc dự phòng noVNC).
Cập nhật CHANGELOG.md ghi mốc T00.
Chạy timeout 30 git init (nếu chưa có .git/).
Kiểm tra timeout 30 git config user.name và timeout 30 git config user.email.
Nếu thiếu 1 trong 2: DỪNG trước bước git commit, không tự đặt giá trị bịa, báo rõ trong reports/RR_T00.md để người dùng cung cấp (đặt ở mức repo, không --global).
Nếu đã có đủ cả hai: stage các file/thư mục hợp lệ và chạy timeout 30 git commit -m "T00: kiểm tra môi trường", ghi timeout 30 git log -n 1 --stat vào log/report.
Đầu ra bắt buộc (đường dẫn file):
scripts/run_eda.sh (wrapper khóa cứng Image ID/Digest, mount /foss/designs, thiết lập PDK=sky130A)
logs/T00_env_check.log
reports/env_check.md
reports/RR_T00.md
STATE.md (đã điền mục "Công cụ & đường dẫn môi trường")
TASKS.md (T00 → [R], đã bổ sung T02)
CHANGELOG.md (đã ghi mốc T00)
.gitkeep trong các thư mục rỗng thuộc 9 thư mục của AGENTS.md mục 6
Tiêu chí PASS (đo được):
Không có lệnh docker pull/rm/rmi/update, cài đặt phần mềm, sửa PDK hay sudo nào được thực thi; không dùng PDK ~/.ciel trên host.
Mọi lệnh đều chạy qua timeout 30 và có log nguyên văn (lệnh, exit code, stdout/stderr) trong logs/T00_env_check.log.
Image hpretl/iic-osic-tools đã được khóa bằng Image ID hoặc RepoDigest cụ thể trích từ docker images --digests --no-trunc trong cả scripts/run_eda.sh và STATE.md.
Chạy qua scripts/run_eda.sh xác nhận được mount /foss/designs đọc/ghi đúng thư mục dự án, PDK=sky130A, PDK_ROOT nội bộ container hợp lệ.
Cả 4 công cụ (xschem, ngspice, magic, netgen) trong container đều có đường dẫn thực thi hợp lệ và in được chuỗi phiên bản cụ thể trong logs/T00_env_check.log; xác nhận rõ kết quả chạy magic không GUI (nếu có exit code khác 0 hoặc 124, log ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL).
Cả 4 file cốt lõi của sky130A trong container (xschemrc, sky130A.magicrc, sky130A_setup.tcl, sky130.lib.spice) tồn tại, đọc được, > 0 byte; sky130.lib.spice xác nhận đủ 3 corner tt, ss, ff.
Hiện trạng tiền đề GUI WSL2 (DISPLAY, /tmp/.X11-unix, /mnt/wslg) đã được ghi nhận trong reports/env_check.md.
Cây thư mục khớp đúng 9 thư mục của AGENTS.md mục 6 kèm .gitkeep ở các thư mục rỗng.
Git repo đã khởi tạo; đã có commit "T00: kiểm tra môi trường" (hoặc dừng đúng quy trình hỏi user.name/user.email nếu thiếu); STATE.md, TASKS.md (T00 → [R] + T02), CHANGELOG.md, reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Nguồn tài liệu tham chiếu:
[iic-jku/IIC-OSIC-TOOLS – README (mục 1.3, 2, 4.1–4.3)](https://github.com/iic-jku/IIC-OSIC-TOOLS)
[Docker Docs – docker image ls (--digests, --no-trunc)](https://docs.docker.com/reference/cli/docker/image/ls/)
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)
[Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html)
[Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml)
```


### [Sat Nov 28 20:30:33 +07 2026] Nguồn: USER → bổ sung cho T00 (cấu hình Git & commit)
```
Thông tin git do người dùng cung cấp, đặt ở mức repo, KHÔNG dùng --global:
user.name = Hanyui Hanawa
user.email = 182212565+Hanawa2005@users.noreply.github.com
Thực hiện: đặt hai giá trị này bằng git config (có timeout 30), chạy lại git config 
để xác nhận, rồi stage và commit "T00: kiểm tra môi trường" như Task Card. 
Ghi git log -n 1 --stat vào reports/RR_T00.md, cập nhật STATE.md và CHANGELOG.md. 
Báo "nhận N lệnh, đã ghi N". Chưa làm T02.
```