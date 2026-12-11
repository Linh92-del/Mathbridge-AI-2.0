# Báo cáo kiểm thử bản bàn giao

Ngày: 11/12/2026. Môi trường: Node.js 24, Chromium headless 158 qua Playwright, Python cho phép tính và kiểm tra tài liệu. Đây là kết quả kiểm thử kỹ thuật trong môi trường phát triển; chưa phải thử nghiệm thực địa tại trường.

## Kết quả đã chạy

| Nhóm | Kết quả |
| --- | --- |
| `npm run check` | Cú pháp 5 module JavaScript chính: đạt |
| `npm test` | 11/11 kiểm thử đạt, không có kiểm thử bị bỏ qua |
| Cấu trúc dữ liệu | 61 chuyên đề, 16 bài, 128 ID câu duy nhất, liên kết bài/câu/tiên quyết hợp lệ; không có vòng lặp tiên quyết |
| Bộ chấm | 128 đáp án mẫu được nhận; kiểm tra số/phân số, dấu âm, mẫu 0, nhập không hợp lệ, biểu thức và ghép cặp |
| Tính lại đáp án độc lập | `python scripts/audit_math.py`: 95 công thức đáp án số tính lại bằng Python, khớp khóa đáp án JavaScript/JSON |
| Điều kiện biên | Tam giác 2–3–5 bị từ chối; phương trình hệ số 0; bậc hai không nghiệm thực; đường thẳng song song/trùng nhau; dữ liệu âm/tổng 0; xác suất chưa có lần thử |
| Lộ trình/tiến độ | Dùng đáp án gần nhất theo câu khác nhau; làm lại một câu không làm tăng số bằng chứng; đủ ngưỡng mới có chỉ báo |
| Sao lưu | Từ chối câu không tồn tại, điểm bị sửa sai so với đáp án và bản ghi không hợp lệ |
| Tạo phiếu | Mặc định không dùng câu chưa duyệt; chế độ thử lấy đúng lớp, không lặp; phải xác nhận đã xem trước khi xuất |
| HTTP đường dẫn | Phục vụ gốc `/` và thư mục `/mathbridge-thcs/`; kiểm tra nội dung tải được cho cả 192 PDF/DOCX, mã nguồn, JSON, font và thư viện; tệp không tồn tại trả 404 |
| Bài học trên trình duyệt | Mở đủ 16 bài: mỗi bài 9 phần, mô hình SVG hiển thị; không có lỗi hiển thị KaTeX |
| Anh–Việt và nhập liệu | Giữ ghi chú, câu trả lời và kết quả khi đổi ngôn ngữ/tải lại; chuỗi chứa thẻ HTML trong ghi chú không được thực thi |
| Mô hình | Kéo khối và điểm đối xứng làm đổi tham số; tham số biên được báo; đặt lại, hình tĩnh và thí nghiệm 100 lần hoạt động |
| Math Proof | Sắp xếp chuỗi c.c.c hợp lệ, kiểm tra kết quả; có nút sắp xếp thay cho kéo |
| Giáo viên | Xuất phiếu HTML, tải PDF, tải PPTX thực; trình chiếu chuyển bằng mũi tên, ẩn/hiện lời giải và có mô hình |
| Bố cục điện thoại | 31 route × 2 ngôn ngữ ở 390×844 px: không tràn ngang trang; ảnh chụp trang chủ/mô hình/trình chiếu đã xem |
| Ngoại tuyến | Sau khi cache sẵn: mở lại bài hằng đẳng thức, công thức và PDF đã tải khi chặn mạng thành công |
| Lỗi JavaScript trình duyệt | 0 `pageerror` trong phiên kiểm thử tích hợp cuối |
| Học liệu | 96 DOCX chuyển sang 96 PDF thành công, mỗi tệp một trang; rà ảnh của cả 96 trang và kiểm tra khung chữ không vượt trang |
| PowerPoint | Tệp mẫu hằng đẳng thức tải qua trình duyệt, mở/chuyển PDF bằng LibreOffice thành công; đủ 8 slide, kiểm tra ảnh render không thấy cắt chữ/mất hình |

## Lệnh tái kiểm tra

Trong thư mục dự án:

```sh
npm run check
npm test
python scripts/audit_math.py
```

Hai lệnh npm chỉ cần Node. Lệnh audit cần Python và chỉ dùng thư viện chuẩn. Kiểm thử trình duyệt cần Playwright/Chromium riêng, xem README; người dùng thông thường không cần cài công cụ kiểm thử này để chạy web.

## Giới hạn của bằng chứng

- Điện thoại được kiểm thử bằng kích thước màn hình mô phỏng trong Chromium, chưa thử trên thiết bị Android/iPhone thật hoặc Safari/Firefox.
- Chưa xuất bản lên GitHub Pages hay Render; đường dẫn thư mục Pages được mô phỏng bằng local server.
- Đã kiểm tra một tệp PPTX mẫu bằng render; chưa kiểm tra mọi bài/ngôn ngữ bằng mọi phiên bản Microsoft PowerPoint.
- Kiểm tra công thức số không tự xác nhận tính phù hợp sư phạm, chất lượng bản dịch hoặc toàn bộ kiến thức chương trình. Giáo viên vẫn cần duyệt bài.
- Không có thử nghiệm với học sinh, số liệu cải thiện học tập, chứng nhận của trường hay kết quả tác động cộng đồng.
- Cache ngoại tuyến phụ thuộc dung lượng/chính sách trình duyệt; chỉ các học liệu đã tải được thử offline.
