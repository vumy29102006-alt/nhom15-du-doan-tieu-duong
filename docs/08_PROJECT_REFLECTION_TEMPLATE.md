# 08. Tổng kết và bài học kinh nghiệm dự án

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)

---

## 1. Kết quả đạt được
Nhóm xây dựng quy trình phân loại nhãn đái tháo đường trên 96.146 quan sát sau loại 3.854 bản ghi trùng hoàn toàn. Dữ liệu chia phân tầng 70:15:15; tiền xử lý fit trên train, ngưỡng chọn trên validation, test dùng đánh giá.

- Dịch chuyển ngưỡng 0,50 xuống 0,14: Recall tăng 66,04% lên 83,18%, FN giảm 432 xuống 214; FP tăng 132 lên 963. Đây là đánh đổi giữa bỏ sót và cảnh báo sai, không phải cải thiện mọi chỉ số.
- Cân trọng số: ROC-AUC thay đổi nhẹ 0,9636 lên 0,9639; Recall tăng 88,60% tại 0,50 nhưng Brier tăng 0,0312 lên 0,0784 trên test đầy đủ.
- Thành phần test: giữ nguyên mẫu dương tính và giảm số mẫu âm tính làm Precision tăng 86,42% lên 98,36% tại 0,50; Recall không đổi. Tập cân bằng không tạo ra năng lực phát hiện mới.
- Đối chiếu bốn cấu hình trên validation tại ngưỡng 0,50: Random Forest gốc đạt Accuracy 96,70%, F1 78,10%, trong khi logistic gốc đạt 95,62% và 70,82%. Giữ logistic làm mô hình chính do mục tiêu nghiên cứu và diễn giải thống kê, không tuyên bố logistic vượt trội.
- Sử dụng seed 42, bootstrap phân tầng 500 lần và phân tích OR khám phá. Mã và tài liệu được tổ chức theo cấu trúc kho dự án.

## 2. Khó khăn và cách xử lý
**Mất cân bằng lớp và cách đọc chỉ số:** Accuracy cao có thể che khuất bỏ sót lớp dương tính. Nhóm tách riêng điều chỉnh ngưỡng, trọng số lớp và thành phần test; báo cáo ma trận nhầm lẫn, Precision, Recall và chất lượng xác suất bên cạnh ROC-AUC.

**Cảnh báo quasi-separation:** Mô hình statsmodels báo hội tụ nhưng có cảnh báo phân tách gần hoàn toàn. Nhóm gender = Other chỉ có 18 quan sát sau làm sạch. Nhóm ghi nhận giới hạn, không diễn giải OR như quan hệ nhân quả hoặc xác suất mắc bệnh. Bootstrap chỉ được dùng cho các chỉ số hiệu năng, không chứng minh đã giải quyết phân tách trong mô hình OR.

**Khả năng tái lập và quản lý phiên bản:** Ban đầu tài liệu và mã phân tích chưa thống nhất. Nhóm bổ sung nhánh làm việc, Issues, Project, PR, README, script dữ liệu, từ điển, manifest và sổ tuyên bố. Tại thời điểm tổng kết, PR #12 đã vượt kiểm tra tự động ở mốc M1; PR #11 và #12 đã được báo là hợp nhất; PR #13 liên kết các Issue #5, #6 và #8 đã chuyển Done. Các thay đổi đồng bộ cuối cùng vẫn cần review. Kết quả M1 không thay thế kiểm tra M4 hoặc kiểm chứng khoa học.

**Đồng bộ kết quả:** Khi rà soát biểu mẫu, phát hiện một số số liệu khác bản thảo cuối (Recall, Precision, OR, Brier). Cần đối chiếu từng kết quả với notebook và bảng xuất, thống nhất phiên bản tài liệu; không lấy số liệu chưa có bằng chứng đưa vào báo cáo. Các KTC bổ sung được phân biệt với bảng KTC ban đầu. SAP được hệ thống hóa hồi cứu, không tuyên bố đã đăng ký trước.

## 3. Bài học phương pháp và làm việc nhóm
- Chỉ số phân biệt không thay thế hiệu năng tại ngưỡng và hiệu chuẩn; AP và PPV phụ thuộc tỷ lệ lớp.
- Không dùng test để chọn ngưỡng. Tách dữ liệu, cố định seed và lưu thông tin môi trường giúp tái lập nhưng không bảo đảm tính khái quát.
- OR điều chỉnh không chứng minh quan hệ nhân quả; cần kiểm tra giả định, báo cáo giới hạn và mức độ bằng chứng.
- Phải lập kế hoạch, kiểm soát phiên bản, duy trì nhật ký AI và review chéo ngay từ đầu; kiểm tra tự động chỉ xác nhận các tiêu chí kỹ thuật được lập trình. Đầu ra AI và trích dẫn phải được người thực hiện xác minh trước khi nộp.

## 4. Hạn chế và hướng phát triển
Nghiên cứu dùng một nguồn dữ liệu thứ cấp và một lần chia tập, chưa có kiểm định ngoài, phân tích công bằng hay đánh giá lợi ích lâm sàng. Nhãn không cung cấp thời điểm khởi phát và thông tin tuyển mẫu còn hạn chế.

Ưu tiên tiếp theo: (1) chọn ngưỡng cho cả logistic gốc và CW theo cùng tiêu chí trên validation, so sánh ghép cặp trên test; (2) khảo sát mô hình loại HbA1c và glucose để đánh giá giá trị gia tăng của biến khác; (3) lặp chia tập/kiểm định chéo và khảo sát độ nhạy với loại bản ghi trùng; (4) thử hiệu chuẩn hậu kỳ trên tập riêng, kiểm tra nhóm tuổi/giới và kiểm định ngoài với dữ liệu được phép sử dụng. Các nội dung này là đề xuất, chưa thực hiện. Không xem mô hình là công cụ thay thế chẩn đoán y khoa.

Bằng chứng: [Notebook](../notebooks/PPTK_Diabetes.ipynb), [SAP](05_STATISTICAL_ANALYSIS_PLAN.md), [Đánh giá mô hình](06_MODEL_EVALUATION_TEMPLATE.md).
