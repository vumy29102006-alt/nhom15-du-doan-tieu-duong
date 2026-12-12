# Khai báo sử dụng trí tuệ nhân tạo (AI Usage Declaration)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (BSDS)  
**Cập nhật:** 12/12/2026

---

## 1. Cam kết minh bạch và trách nhiệm học thuật

Nhóm sử dụng AI tạo sinh để hỗ trợ nghiên cứu, lập trình, rà soát phương pháp, soạn thảo tài liệu và quản lý kho mã nguồn. AI không được coi là nguồn bằng chứng khoa học độc lập hoặc tác giả chịu trách nhiệm về kết quả nghiên cứu.

Các kết luận thực nghiệm phải có căn cứ từ bộ dữ liệu, mã nguồn, đầu ra phân tích hoặc tài liệu tham khảo đã được kiểm chứng. Nhóm chịu trách nhiệm rà soát các nội dung do AI đề xuất trước khi đưa vào phiên bản nộp; không tự tạo số liệu, kết quả kiểm định, thời điểm thực hiện hoặc thông tin về việc rà soát chéo chưa xảy ra.

## 2. Chi tiết các công cụ AI đã sử dụng

| Công cụ AI | Mục đích sử dụng cụ thể | Phạm vi và mức độ can thiệp | Phương pháp kiểm chứng của nhóm |
| :--- | :--- | :--- | :--- |
| Google Gemini | Hỗ trợ cú pháp Python, tiền xử lý dữ liệu, cảnh báo statsmodels, trực quan hóa, Bootstrap, biên tập tiếng Việt và chuẩn hóa cấu trúc GitHub. | Hỗ trợ kỹ thuật, gợi ý phân tích và soạn thảo tài liệu; nội dung sử dụng được ghi nhận theo khai báo trước đó của nhóm. | Đối chiếu mã và kết quả với notebook; kiểm tra cách diễn giải OR và giới hạn của quasi-separation; rà soát văn bản. |
| OpenAI ChatGPT | Hỗ trợ tổng quan y văn, thiết kế và diễn giải phép đối chiếu ngưỡng, trọng số lớp và tập kiểm tra; kiểm tra tính nhất quán của các chỉ số, góp ý báo cáo và chỉnh sửa bản thảo Word/PDF. | Gợi ý phương pháp, rà soát số liệu và trích dẫn, soạn và sửa trực tiếp các bản nháp tài liệu nghiên cứu. | Đối chiếu báo cáo với bảng số liệu, ma trận nhầm lẫn và notebook; tra tài liệu gốc để xác minh tác giả, DOI và kết quả trích dẫn. Những nguồn chưa được xác minh cần tiếp tục kiểm tra. |
| OpenAI ChatGPT | Hỗ trợ sửa lỗi GitHub Actions, đề xuất mã tải/làm sạch dữ liệu, cập nhật đường dẫn notebook, thư viện, README, Data Dictionary, Manifest, Claim Register và các biểu mẫu dự án. | Gợi ý và tạo đoạn mã, bản nháp Markdown/CSV/YAML, hướng dẫn thao tác GitHub; sinh viên trực tiếp thực hiện commit, tạo Pull Request và phối hợp review. | Kiểm tra diff, chạy Actions và đối chiếu với bộ kiểm tra của học phần. PR #12 đã vượt qua kiểm tra tại M1 theo trạng thái được ghi nhận trong quá trình làm việc; điều này không thay thế việc rà soát nội dung và kiểm tra cuối kỳ M4. |

## 3. Phân định phần việc và trách nhiệm của nhóm

- Nhóm chịu trách nhiệm lựa chọn câu hỏi nghiên cứu, thiết kế các phép đối chiếu, lựa chọn dữ liệu, thực thi và đánh giá mô hình, giải thích kết quả và hoàn thiện sản phẩm nộp.
- Notebook `notebooks/PPTK_Diabetes.ipynb`, dữ liệu đầu vào và đầu ra phân tích là căn cứ để kiểm tra lại số liệu; bản thảo do AI hỗ trợ không thay thế các bằng chứng này.
- Các thành viên trực tiếp quản lý Issues, Milestones, Project, nhánh làm việc, commit và Pull Request. Người được phân công review phải thực sự đọc và kiểm tra nội dung trước khi phê duyệt.
- AI đã hỗ trợ soạn kế hoạch phân tích, đánh giá mô hình, tổng kết, báo cáo tiến độ và báo cáo cuối. Những phần được hoàn thiện sau phân tích cần được ghi rõ là bổ sung hồi cứu, không trình bày như kế hoạch được đăng ký trước.

## 4. Hạn chế và sai sót phát hiện trong quá trình sử dụng AI

- Một số biểu mẫu và nhật ký cũ sử dụng kết quả từ phiên bản phân tích trước. Ví dụ, Brier score 0,0358 và 0,0849 không thống nhất với bản thảo cuối (0,0312 và 0,0784 trên tập kiểm tra đầy đủ). Cần sử dụng bộ kết quả thống nhất và đối chiếu notebook trước khi nộp.
- Các gợi ý diễn giải của AI có thể nhầm giữa phần trăm và điểm phần trăm, giữa odds và xác suất, hoặc giữa phân loại nhãn hiện có và dự báo nguy cơ phát bệnh trong tương lai. Nhóm cần rà soát các khác biệt này trong báo cáo.
- Đề xuất trích dẫn và nhận định về nghiên cứu trước có thể thiếu chính xác; sự tồn tại của DOI không chứng minh nội dung trích dẫn đúng. Cần xác minh thủ công toàn bộ tài liệu được sử dụng.
- Kiểm tra tự động không xác nhận mọi kết luận khoa học, tính công bằng, hiệu chuẩn hay khả năng áp dụng lâm sàng. Các phân tích bổ sung do AI đề xuất chỉ được ghi là đã thực hiện khi có mã và kết quả tương ứng.

## 5. Nhật ký và bảo vệ thông tin

Các tương tác quan trọng được tổng hợp trong [Prompt Log](../prompts/PROMPT_LOG.md), gồm công cụ, mục đích, nội dung yêu cầu và tình trạng kiểm chứng. Các mục hồi cứu được ghi rõ là tóm tắt, không phải bản chép nguyên văn. Nhóm cần bổ sung các prompt hoặc bản ghi quan trọng còn thiếu từ lịch sử sử dụng của từng thành viên, sau khi loại bỏ thông tin cá nhân không cần thiết, thông tin xác thực và dữ liệu nhạy cảm trước khi công khai.
