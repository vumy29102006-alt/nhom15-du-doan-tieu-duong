# Nhật ký tương tác trí tuệ nhân tạo (Prompt Log)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)  
**Công cụ AI sử dụng:** Google Gemini, OpenAI ChatGPT  
**Cập nhật:** 12/12/2026

---

Các mục P01–P04 được giữ lại từ nhật ký trước của nhóm, dưới dạng tóm tắt hồi cứu. Các mục P05 trở đi bổ sung những tương tác với ChatGPT trong quá trình hoàn thiện dự án. Nội dung ở cột prompt là bản tóm tắt yêu cầu, trừ các đoạn được đánh dấu là trích nguyên văn. Ngày cụ thể chỉ được ghi khi có căn cứ. Cột kiểm chứng phân biệt các việc đã được ghi nhận với các việc còn phải xác nhận; không mặc định nội dung AI tạo ra đã được hai thành viên duyệt.

## 1. Các tương tác đã ghi nhận

| Mã | Ngày | Công cụ | Mục đích và lý do sử dụng | Tóm tắt câu lệnh (Prompt) | Kiểm chứng và xử lý của nhóm |
| :--- | :---: | :--- | :--- | :--- | :--- |
| P01 | 12/2026 | Gemini | Tiền xử lý và chia tập; hạn chế rò rỉ dữ liệu. | Hướng dẫn viết pipeline scikit-learn, StandardScaler và OneHotEncoder chỉ khớp trên Training 70%, áp dụng cho Validation 15% và Test 15%. | Theo nhật ký trước, đã chạy trên dữ liệu thật với seed 42. Kiểm tra lại trình tự fit/transform trong notebook. |
| P02 | 12/2026 | Gemini | Diễn giải suy diễn thống kê và cảnh báo statsmodels. | Giải thích quasi-separation trong statsmodels.Logit, cách trích xuất Adjusted OR và KTC 95%. | Bản thảo ghi nhận cảnh báo quasi-separation và nhóm gender=Other rất nhỏ; OR là kết quả khám phá. Cần đối chiếu đặc tả mô hình, nhóm tham chiếu và bảng OR với đầu ra thực tế. |
| P03 | 12/2026 | Gemini | Đánh giá hiệu chuẩn và độ bất định. | Hướng dẫn vẽ Calibration curve 10 khoảng xác suất và Bootstrap phân tầng 500 lần. | Nhật ký cũ ghi Brier 0,0358 và 0,0849; bản thảo cuối ghi 0,0312 và 0,0784 trên test đầy đủ. Đã phát hiện chênh lệch giữa phiên bản; cần đối chiếu notebook. Bản thảo cuối chỉ báo cáo Bootstrap cho Precision, Recall và F1 của Logistic gốc tại ba ngưỡng trên test đầy đủ. |
| P04 | 12/2026 | Gemini | Chuẩn hóa kho mã nguồn theo hướng dẫn BSDS. | Hướng dẫn tổ chức thư mục, README và các biểu mẫu 01–08, khai báo AI, Claim Register. | Đối chiếu cấu trúc với mẫu học phần và kiểm tra tự động; không xem việc điền biểu mẫu là bằng chứng đã review. |
| P05 | 12/2026 | ChatGPT | Chuẩn bị giải thích nghiên cứu và bảo vệ phương pháp. | Giải thích sự khác nhau giữa ngưỡng 0,14 và 0,50, lý do chọn 0,14, khoảng trống nghiên cứu và cách trình bày ba phép đối chiếu. | Đối chiếu quy tắc chọn ngưỡng trên Validation với báo cáo; ngưỡng 0,14 là tiêu chí thực nghiệm Recall ≥ 80%, chưa được xác nhận lâm sàng. |
| P06 | 12/2026 | ChatGPT | Tổng quan y văn và đối chiếu nghiên cứu trước. | Rà soát các nghiên cứu sử dụng dữ liệu tương tự, xây dựng ma trận bằng chứng, phân biệt tác động của cân bằng dữ liệu, tối ưu mô hình và thay đổi tập đánh giá. | Đã soạn và tích hợp tài liệu tổng quan qua PR #11; cần hoàn tất xác minh thủ công tác giả, DOI, bảng số liệu và ngữ cảnh so sánh. |
| P07 | 12/12/2026 | ChatGPT | Tổ chức quy trình làm việc nhóm. | Hướng dẫn tạo Issues, Milestones, bảng Kanban, phân công thành viên, tạo nhánh, PR và review. | Sinh viên thao tác trực tiếp trên GitHub; đối chiếu trạng thái thực tế của Issues/PR. Không ghi review là đã hoàn tất nếu chưa có xác nhận. |
| P08 | 12/12/2026 | ChatGPT | Chẩn đoán lỗi kiểm tra tự động và sửa README. | Phân tích log Actions báo thiếu mục Giới hạn, đề xuất bổ sung README, project.yml và báo cáo M1. | Sửa trên nhánh làm việc, kiểm tra kết quả Actions của PR #12. Các báo cáo tiến độ lập sau được ghi là tổng hợp hồi cứu. |
| P09 | 12/12/2026 | ChatGPT | Tạo pipeline có thể tái lập và loại dữ liệu thô khỏi phiên bản hiện hành của kho. | Đề xuất script tải dữ liệu Kaggle, loại bản ghi trùng, bổ sung thư viện, sửa đường dẫn đọc CSV và thêm bước chuẩn bị dữ liệu trong workflow. Phân tích check_project.py để xác định quy tắc quét data/raw. | Người dùng cung cấp mã workflow, gitignore và bộ kiểm tra; thực hiện thay đổi qua PR #12. Actions tại M1 đã thành công. Việc xóa CSV khỏi phiên bản hiện tại không xóa tệp khỏi lịch sử Git. |
| P10 | 12/12/2026 | ChatGPT | Chuẩn hóa siêu dữ liệu. | Soạn data_dictionary.csv cho chín thuộc tính và manifest.yml cho dữ liệu đã làm sạch. | Tên tệp/cột được đối chiếu với cấu trúc bộ kiểm tra. Cần xác minh giấy phép nguồn và đơn vị HbA1c, đường huyết; không suy diễn đơn vị chưa được xác nhận. |
| P11 | 12/12/2026 | ChatGPT | Gắn các kết luận với bằng chứng. | Soạn Claim Register gồm kết quả làm sạch, tỷ lệ lớp, Recall, Precision, dương tính giả, âm tính giả, ROC-AUC, Brier score và KTC Bootstrap. | Đã bổ sung Claim Register trong PR #12. Cần kiểm tra đường dẫn đến đúng ô/bảng kết quả của notebook, số liệu và xác nhận người review; phân công reviewer không đồng nghĩa đã kiểm chứng. |
| P12 | 12/12/2026 | ChatGPT | Đồng bộ kế hoạch phân tích, đánh giá mô hình và tổng kết. | Rà soát các tệp 05, 06, 08, phát hiện số liệu phiên bản cũ và soạn bản sửa dựa trên paper mới hơn. | Các Issue #5, #6, #8 đã hiển thị Done trên Project sau quá trình tích hợp PR #13. Cần đồng bộ lần cuối với paper mới nhất; không ghi các phân tích bổ sung là hoàn thành khi chưa xác nhận đầu ra. |
| P13 | 12/12/2026 | ChatGPT | Chuẩn bị hồ sơ tiến độ và báo cáo cuối kỳ. | Soạn M2, M3, M4 và final_report.md từ biểu mẫu học phần, kết quả nghiên cứu và tiến độ GitHub. | Đã có bản nháp; việc cập nhật báo cáo cuối được tạm dừng để chờ thống nhất paper. Cần đối chiếu đóng góp và tiến độ thực tế, không tự ghi ngày hoàn thành. |
| P14 | 12/12/2026 | ChatGPT | Rà soát và hiệu chỉnh bản thảo khoa học. | Kiểm tra bản PDF và Word cuối, đối chiếu ma trận nhầm lẫn, rà soát tên đề tài, điểm phần trăm, số liệu Random Forest, cách diễn giải nghiên cứu trước và khả năng tái lập. Chỉnh sửa trực tiếp tài liệu, giữ định dạng. | Đã tạo bản chỉnh sửa. Kết quả Random Forest 96,70% Accuracy và 99,60% Specificity được suy ra từ các số liệu Validation báo cáo; cần xác nhận lại đầu ra notebook. Chưa xác minh thủ công toàn bộ 20 tài liệu tham khảo. |
| P15 | 12/12/2026 | ChatGPT | Minh bạch việc sử dụng AI. | Rà soát khai báo AI và Prompt Log hiện có; bổ sung ChatGPT, sửa kết quả phiên bản cũ, ghi rõ phạm vi AI tạo bản nháp và các bước kiểm chứng còn thiếu. | Hai thành viên cần đọc, bổ sung tương tác còn thiếu từ lịch sử cá nhân, kiểm tra thông tin trước khi commit và review. |

## 2. Một số yêu cầu nguyên văn còn đối chiếu được

Các đoạn dưới đây trích từ hội thoại ChatGPT ngày 12/12/2026, giữ nguyên cách viết của người dùng. Các yêu cầu ngắn phụ thuộc vào tài liệu/ảnh đã gửi đi kèm; nội dung các tài liệu đó được mô tả trong bảng trên, không công khai lại thông tin cá nhân trong bản ghi này.

- P13 – Hoàn thiện báo cáo theo phiên bản đã thống nhất: “từ trc khi làm cái đó thì phải đợi mỹ sửa xg báo, và cái trc đó t với m làm bị lỗi r”.
- P14 – Rà soát bản PDF: “coi cái này ổn chưa nhe”.
- P14 – Chỉnh sửa PDF: “m sửa giúp t nhx chố lỗi luôn nhma giữ nguyên định dạng”.
- P14 – Rà soát bản Word mới: “xem giúp t cái này ok chưa”.
- P14 – Chỉnh sửa bản Word: “m sửa các lỗi cho t, giữ nguyên định dạng, chính tả, phông chữ, cách dòng, cỡ chữ”.
- P07/P12 – Đồng bộ các nhánh: “#11, #12 xg hết r, #13 đang update m hướng dẫn t làm tiếp đi”.

## 3. Phần cần bổ sung trước khi nộp

Bảng trên là bản tổng hợp các tương tác quan trọng hiện có, không phải toàn bộ lịch sử hội thoại nguyên văn. Cần lưu thêm các prompt quan trọng và lời giải thích mục đích từ lịch sử Gemini, ChatGPT hoặc công cụ AI khác nếu thực tế có sử dụng; giữ bản ghi đã loại thông tin nhạy cảm trong thư mục `prompts/`. Hai thành viên rà soát lại nhật ký, đánh dấu những bước kiểm chứng đã thực hiện và các giới hạn chưa giải quyết. Không bổ sung câu lệnh, ngày tháng hay kết quả kiểm chứng không có căn cứ.
