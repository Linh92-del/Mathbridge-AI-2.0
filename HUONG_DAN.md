# MathBridge AI 2.0 — Hướng dẫn bàn giao cho người mới

Bản THCS 6–9, ngày 11/12/2026. Đọc phần A để chạy thử; chỉ thực hiện phần C khi bạn muốn công khai website.

## A. Chạy thử trên máy Windows chưa cài công cụ

1. Tải và cài **Node.js bản LTS** từ https://nodejs.org/en/download — chọn Windows Installer, giữ các lựa chọn mặc định. Không cần cài Python, cơ sở dữ liệu hay Visual Studio để chạy web.
2. Giải nén ZIP vào một thư mục mới. Không chạy trực tiếp bên trong ZIP. Mở thư mục `mathbridge-thcs`; bạn phải nhìn thấy `index.html`, `package.json` và `server.mjs`.
3. Trong File Explorer, bấm thanh địa chỉ phía trên, gõ `cmd`, nhấn Enter. Cửa sổ Terminal sẽ mở đúng thư mục.
4. Gõ từng dòng sau, nhấn Enter sau mỗi dòng:

```bat
node --version
npm.cmd start
```

5. Mở Chrome hoặc Edge, truy cập **http://localhost:4173**. Giữ cửa sổ Terminal đang chạy trong lúc thử. Dừng máy chủ bằng **Ctrl+C**.

Dự án không cần `npm install`, không có bước build. `server.mjs` chỉ giúp mở các tệp web trên máy của bạn; GitHub Pages sẽ phục vụ các tệp này thay cho nó.

**macOS/Linux:** cài Node.js LTS, mở Terminal trong thư mục code, chạy `npm start`, rồi mở cùng địa chỉ.

Nếu bản cũ đang chạy: dừng Terminal cũ bằng Ctrl+C, mở Terminal trong thư mục mới rồi chạy lại. Bản THCS lưu dữ liệu riêng; không chuyển điểm tiểu học cũ thành điểm THCS. Trong **Dữ liệu & quyền riêng tư** có nút xuất sao lưu, nhập và xóa dữ liệu THCS. Đổi cổng, trình duyệt, máy hoặc địa chỉ website sẽ tạo vùng dữ liệu khác; hãy xuất/nhập nếu cần mang tiến độ theo.

## B. Những thao tác nên thử trước khi đưa lên mạng

- Đổi **VI / EN**, vào **Math Learn**, lọc lớp 6–9 và tìm mã `8A02`.
- Mở bài hằng đẳng thức: dự đoán, kéo hai thanh a/b, mở từng bước ví dụ, làm 5 câu luyện và 3 câu kiểm tra nhanh.
- Vào **Math Lab**: thử ba cạnh 2, 3, 5; mô hình phải báo không tạo được tam giác. Thử xoay khối, khai triển hộp chữ nhật, tung đồng xu.
- Vào **Math Challenge → Math Proof**: chọn giả thiết, sắp xếp bước và kiểm tra. Có nút lên/xuống thay cho kéo thả.
- Vào **Math Teacher**: tải kế hoạch, phiếu và đáp án bằng PDF/DOCX; tải PPTX; mở trình chiếu web, chuyển bước và ẩn/hiện lời giải.
- Công cụ **Tạo phiếu** mặc định chỉ lấy câu đã duyệt. Vì hiện chưa có giáo viên duyệt, kết quả mặc định là 0. Để thử, tích cho phép bản chờ duyệt, tạo phiếu, đọc bản xem trước, xác nhận đã rà soát rồi in/tải. Xác nhận này không đổi trạng thái nội dung thành “đã được giáo viên duyệt”.
- Làm sai vài câu, mở **Math AI** để xem kỹ năng cần kiểm tra và gợi ý ôn tập. Dưới 5 câu khác nhau/kỹ năng sẽ báo chưa đủ dữ liệu; có thể đổi ngưỡng trong cài đặt.
- Thu nhỏ trình duyệt hoặc thử điện thoại sau khi có link online. Các trang lưu dữ liệu ở máy đang sử dụng.
- Ngoại tuyến: mở web khi có mạng, đợi tải xong. Những tệp học liệu đã tải qua web sẽ có bản lưu đệm; tệp chưa từng tải vẫn cần mạng. Trình duyệt có thể xóa bộ nhớ đệm khi thiếu dung lượng. Muốn giữ tài liệu chắc chắn, tải về ổ đĩa.

## C. Đưa code lên GitHub bằng GitHub Desktop

Cách này không yêu cầu biết lệnh Git.

1. Tạo tài khoản tại https://github.com nếu chưa có.
2. Cài **GitHub Desktop** từ https://desktop.github.com và đăng nhập.
3. Chọn **File → New repository**. Đặt tên `mathbridge-thcs`, chọn vị trí lưu dễ tìm, bấm **Create repository**.
4. Chọn **Repository → Show in Explorer**. Chép **nội dung bên trong** thư mục code đã giải nén vào thư mục repository vừa tạo: `index.html` phải nằm ngay ở thư mục gốc. Đừng chép cả thư mục lồng thêm một cấp.
5. Quay lại GitHub Desktop. Điền Summary: `Add MathBridge THCS 2.0`, bấm **Commit to main**.
6. Bấm **Publish repository**. Bỏ chọn **Keep this code private** để tạo repository public theo cách hướng dẫn GitHub Pages miễn phí này, rồi bấm **Publish repository**. Code và học liệu sẽ công khai.
7. Chọn **Repository → View on GitHub**. Kiểm tra trang danh sách tệp có `index.html`, `assets`, `data`, `models`, `resources`, `app.mjs`, `sw.js` và tệp `.nojekyll`.

Nếu tiếp tục dùng repository cũ, trước tiên commit/sao lưu bản cũ; chép bản mới vào đúng thư mục gốc rồi commit và push. Không cần xóa repository cũ. Dùng repository mới ở lần đầu sẽ dễ đối chiếu hai bản hơn.

## D. Bật GitHub Pages để có link github.io

Trong repository trên github.com:

1. Vào **Settings → Pages**.
2. Ở **Build and deployment → Source**, chọn **Deploy from a branch**.
3. Ở **Branch**, chọn **main**, thư mục **/(root)**, bấm **Save**.
4. Mở tab **Actions** để xem lần xuất bản hoàn tất. Sau đó trở lại **Settings → Pages**, mở link **Visit site**.
5. Địa chỉ thường có dạng `https://TEN_GITHUB.github.io/mathbridge-thcs/`, trong đó `TEN_GITHUB` là tài khoản của người sở hữu repository. Nếu đặt tên repository khác, phần cuối link cũng đổi.

**ZIP này đã có đầy đủ tệp để chạy static trên GitHub Pages.** Không cần Render, không cần server Node chạy online, không cần API key. Chỉ đưa ZIP lên GitHub sẽ không chạy: cần đưa **các tệp đã giải nén** lên repository. Các đường dẫn tương đối và định tuyến `#...` đã được dùng để hỗ trợ đường dẫn thư mục của Pages.

Chúng tôi chưa publish repository hay website thay bạn. Phần này là hướng dẫn để bạn chủ động xuất bản khi đã kiểm tra nội dung.

## E. Nếu muốn push bằng Terminal

Cài Git từ https://git-scm.com/downloads, tạo repository **trống** tên `mathbridge-thcs` trên GitHub (không tạo sẵn README), rồi mở Terminal trong thư mục code:

```bash
git init
git config user.name "Ten cua ban"
git config user.email "EMAIL_GITHUB_CUA_BAN"
git add .
git commit -m "Add MathBridge THCS 2.0"
git branch -M main
git remote add origin https://github.com/TEN_GITHUB/mathbridge-thcs.git
git push -u origin main
```

Thay tên, email và `TEN_GITHUB` bằng thông tin của bạn trước khi chạy. Nếu Git yêu cầu đăng nhập, hoàn thành cửa sổ đăng nhập của Git Credential Manager. GitHub không nhận mật khẩu tài khoản làm mật khẩu Git qua HTTPS; dùng GitHub Desktop nếu bạn chưa quen xác thực. Nếu repository đã có code, dùng luồng clone/cập nhật thay vì các lệnh khởi tạo trên; không dùng force push để xử lý lỗi.

Sau khi push, thực hiện phần D để bật Pages.

## F. Cập nhật web sau này

Sửa tệp trong repository trên máy, chạy thử lại. Trong GitHub Desktop: ghi Summary → **Commit to main → Push origin**. GitHub Pages sẽ chạy xuất bản lại. Mở Actions để kiểm tra kết quả rồi tải lại trang web.

Khi thêm tệp cần dùng ngoại tuyến, cập nhật mảng `CORE` và tăng phiên bản `CACHE` trong `sw.js`. Khi thay học liệu, cũng tăng phiên bản bộ đệm `FILES`. Không xóa dữ liệu LocalStorage của người dùng chỉ để cập nhật giao diện.

## G. Lỗi thường gặp

| Hiện tượng | Cách xử lý |
| --- | --- |
| `node is not recognized` | Cài Node.js LTS, đóng Terminal cũ, mở cửa sổ mới. |
| PowerShell chặn `npm.ps1` | Dùng `npm.cmd start` hoặc mở Command Prompt; không cần đổi chính sách bảo mật. |
| Không tìm thấy `package.json` | Terminal mở sai thư mục; chuyển đến thư mục có tệp này. |
| Cổng 4173 đã dùng | Dừng server cũ bằng Ctrl+C. Hoặc trong CMD chạy `set PORT=4174`, rồi `npm.cmd start`, mở localhost:4174. |
| Bấm đúp `index.html` không hoạt động đầy đủ | Chạy qua localhost theo phần A; ứng dụng tải dữ liệu JSON bằng HTTP. |
| GitHub Pages báo 404 | Kiểm tra repository public, Pages `main / (root)`, `index.html` ngay gốc, Actions đã thành công và URL đúng tên repository. |
| Có giao diện nhưng thiếu mô hình/tài liệu | Đảm bảo đã push cả `models`, `assets`, `data`, `resources`, không chỉ tệp HTML. |
| Thấy bản cũ sau cập nhật | Kiểm tra Actions đã xong, tải lại trang khi có mạng. Nếu cần, mở DevTools → Application → Service Workers → Update/Unregister, tải lại; không chọn xóa Local Storage khi chưa sao lưu tiến độ. |
| Tạo phiếu không có câu | Chưa có câu được giáo viên duyệt. Chọn rõ chế độ bản chờ duyệt để thử, hoặc hoàn thành quy trình duyệt dữ liệu. |
| Không nhận được góp ý ở máy khác | Bản static chỉ xuất tệp góp ý; chưa có máy chủ nhận/gửi biểu mẫu. |

## H. Tệp nên đọc khi bàn giao

- `DOI_CHIEU_YEU_CAU.md`: phần nào đã làm, giới hạn và phần còn trong kế hoạch.
- `README.md`: cấu trúc mã nguồn, cách thêm bài và thư viện.
- `TEST_REPORT.md`: những kiểm tra đã thực sự chạy.

Tài liệu chính thức: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
