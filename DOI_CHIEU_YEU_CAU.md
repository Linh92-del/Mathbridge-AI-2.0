# Đối chiếu với đề án MathBridge AI 2.0 của Mỹ Linh

Ngày bàn giao: 11/12/2026. Đối chiếu tài liệu “Kế hoạch xây dựng web THCS”, phiên bản đề xuất tháng 12/2026. Đây là bản triển khai **giai đoạn thử nghiệm**, có kiến trúc mở rộng theo toàn bộ khung đề án. Chưa phải toàn bộ chương trình đã được giáo viên duyệt.

## 1. Quy mô thực tế

| Nội dung | Đã có trong bản này | Phần tiếp tục biên soạn |
| --- | --- | --- |
| Khung chương trình | 61 chuyên đề: lớp 6 có 15, lớp 7 có 16, lớp 8 có 14, lớp 9 có 16 | Đối chiếu yêu cầu cần đạt với giáo viên; tách từng chuyên đề thành bài nhỏ |
| Bài học số | 16 bài, 4 bài mỗi lớp; mỗi bài có 9 phần | Mục tiêu dài hạn 120–160 bài; không hiển thị các bài chưa có như đã hoàn thành |
| Mô hình | 16 hoạt động; các công cụ tái sử dụng theo nhóm số/đại số, hình học, dữ liệu | Mục tiêu 40–60 hoạt động; cây thừa số, thước góc, Thalès, tứ giác… chưa triển khai |
| Ngân hàng câu hỏi | 128 câu có lời giải, cùng nội dung ở VI/EN | Mục tiêu 1.200–2.000; thêm câu tương đương để kiểm tra lại và tránh học thuộc đáp án |
| Học liệu | 16 bộ × hai ngôn ngữ, gồm kế hoạch/phiếu/đáp án; 96 DOCX + 96 PDF; PPTX tạo khi tải | Chưa phải 120–160 bộ; cần giáo viên chỉnh và duyệt |
| Ứng dụng thực tế | 6 tình huống Thanh Hóa/STEM có giả định rõ | Mục tiêu 20–30, bổ sung số liệu thực có nguồn |
| Đề kiểm tra | Bộ luyện theo lớp/kỹ năng/mức, tạo phiếu có ma trận thống kê | Chưa có ngân hàng 40–60 đề kiểm tra chính thức hay đề thi theo tỉnh |

## 2. Chức năng theo 8 phân hệ

| Phân hệ | Chức năng chạy được | Giới hạn hiện tại |
| --- | --- | --- |
| Math Learn | Tìm mã/tên, lọc lớp/mạch; mục tiêu, khởi động, khám phá, lý thuyết/điều kiện, 2 ví dụ, luyện, vận dụng, tổng kết/3 câu kiểm tra, học liệu | Danh mục 61 chuyên đề nhưng 16 bài đã biên soạn; các chuyên đề khác ghi rõ theo kế hoạch |
| Math Lab | Mô hình có tham số, hướng dẫn, đặt lại, hình tĩnh và tải SVG; giữ điều kiện hợp lệ; xoay khối bằng kéo hoặc thanh trượt | Khai triển hiện có hộp chữ nhật; các khối khác ghi rõ chưa có; mặt cầu không có hình trải chính xác. Không phải phần mềm dựng hình tổng quát |
| Math Practice | Số/phân số, trắc nghiệm, biểu thức một biến, ghép cặp; 3 mức; chấm, giải thích, thử lại; lưu tiến độ | Chấm biểu thức giới hạn đa thức một biến bậc ≤4, chia hằng khác 0; không chấm lời giải tự luận |
| Math Challenge | Thám tử lỗi, bài nhiều cách giải, thử thách số 01, bộ luyện lớp 9; 3 bài Math Proof | Thử thách chưa tự thay theo tuần; phần ôn thi không đại diện một đề thi hoàn chỉnh |
| Math Proof (trong Challenge) | Chọn giả thiết, chọn lập luận theo bước và sắp xếp bằng kéo hoặc nút, mở gợi ý, kiểm tra quan hệ phụ thuộc, viết mở rộng | Ba mẫu: c.c.c, hằng đẳng thức, Pythagore. Không tự chấm chứng minh tự do |
| Math Teacher | Lọc/tải PDF/DOCX, đáp án riêng, web trình chiếu 8 bước, ẩn/hiện đáp án, fullscreen, xuất PPTX 8 slide, hình SVG; công cụ tạo phiếu | PPTX là hình/tài liệu tĩnh có thể chỉnh chữ; mô hình tương tác và ẩn/hiện dùng trên web. Phiếu tự tạo xuất HTML chỉnh sửa được và in PDF, chưa xuất DOCX động |
| Math AI | Mã nhóm lỗi/kỹ năng cần kiểm tra, xem câu sai kèm giải thích, bản đồ tiên quyết, gợi ý lộ trình, ngưỡng cấu hình | Thuật toán quy tắc minh bạch, không dùng mô hình AI; chỉ gợi ý xem lại kỹ năng, không kết luận nguyên nhân sai cá nhân |
| Math Journey | 6 bối cảnh: thổ cẩm, chợ, Pù Luông, Thành Nhà Hồ, miền biển, sân trường; nhiệm vụ, hướng dẫn, mô hình liên quan | Dữ liệu giả định, chưa phải khảo sát thực địa hoặc giáo án STEM dài |
| Math Connect | Giới thiệu đúng người khởi xướng, mục tiêu, kế hoạch 2027, nhật ký phiên bản, MathBridge Day, góp ý lưu thành tệp | Chưa có địa chỉ nhận liên hệ được xác nhận nên không bịa email/đối tác. Góp ý chưa tự gửi; chưa có số liệu tác động để báo cáo |

## 3. Bài học đã biên soạn

| Lớp | Bài |
| --- | --- |
| 6 | Số nguyên; Phân số; Đối xứng; Xác suất thực nghiệm |
| 7 | Tỉ lệ thức; Tam giác bằng nhau; Hộp chữ nhật; Dữ liệu và biểu đồ |
| 8 | Bình phương của tổng; Phương trình bậc nhất; Pythagore; Đồ thị bậc nhất |
| 9 | Hệ phương trình; Phương trình bậc hai; Lượng giác đo chiều cao; Góc và cung đường tròn |

Mỗi bài có 3 mục tiêu, 2 ví dụ từng bước, 8 câu đóng chia thành 5 luyện tập + 3 kiểm tra nhanh, một bài vận dụng mở và tiêu chí. Phiếu cố định có 8 câu đóng cùng vận dụng mở; câu dự đoán và thí nghiệm chi tiết ở bài web/kế hoạch dạy. Kế hoạch DOCX là bản tóm tắt 40 phút để chỉnh tiếp, không tự nhận là giáo án đã được trường phê duyệt.

## 4. Hạ tầng và trải nghiệm

| Yêu cầu | Kết quả |
| --- | --- |
| Static / GitHub Pages | HTML/CSS/JS + JSON; có `.nojekyll`; đường dẫn tương đối và hash route; không cần build |
| Anh–Việt | Giao diện, bài/câu hỏi, mô hình, học liệu ở VI/EN. Chi tiết khung kế hoạch chuyên đề giữ bản Việt để bảo toàn nội dung gốc, tên chuyên đề có bản Anh |
| Font | Nunito đóng gói trong mã nguồn; không phụ thuộc font hiển thị trên máy hoặc Google Fonts |
| Công thức | KaTeX cục bộ; SVG nhãn và ký hiệu; Word/PPTX dùng font phổ biến hỗ trợ tiếng Việt |
| Điện thoại | Bố cục responsive, menu thu gọn, nút và form; đã kiểm thử viewport 390 px trên Chromium |
| Bàn phím | Nút và form chuẩn, focus rõ, thanh trượt bằng phím, nút sắp xếp proof; mũi tên chuyển slide |
| Mạng yếu / ngoại tuyến | App, dữ liệu, font và thư viện được lưu đệm; học liệu PDF/DOCX lưu khi tải. Không cam kết các tệp chưa tải hoạt động offline |
| Tiến độ | LocalStorage, xuất/nhập JSON có kiểm tra, xóa dữ liệu; không đồng bộ giữa máy; giữ dữ liệu cũ riêng |
| Quản trị nội dung | Metadata và trường trạng thái duyệt; chỉnh qua mã nguồn/JSON, không có CMS đăng nhập |
| AI / backend | Chưa cần API, server hoặc tài khoản; không gửi thông tin học sinh ra ngoài |

## 5. Trước khi dùng chính thức tại trường

Giáo viên cần đối chiếu mục tiêu chương trình, đọc ví dụ/lời giải, điều kiện và bản dịch, thử mô hình và phiếu. Chỉ đổi trạng thái khi đã có người duyệt thật. Cần bổ sung kênh liên hệ đã xác nhận và phương án lấy phản hồi theo sự đồng ý của trường nếu triển khai cộng đồng. Báo cáo tác động chỉ điền sau khi có dữ liệu được phép sử dụng, kèm số mẫu và hạn chế.

Các kiểm tra kỹ thuật trong `TEST_REPORT.md` giúp giảm lỗi phần mềm; không thay thế việc thẩm định sư phạm hoặc xác nhận hiệu quả học tập.
