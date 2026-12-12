# 03. Tổng quan tài liệu và cơ sở phương pháp luận (Literature Review)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra

**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)

---

## 1. Bối cảnh và khoảng trống nghiên cứu

Đái tháo đường là bệnh rối loạn chuyển hóa mạn tính có thể gây ra các biến chứng nghiêm trọng. Việc ứng dụng các phương pháp thống kê và học máy trên dữ liệu sức khỏe có tiềm năng hỗ trợ nhận diện những trường hợp cần được đánh giá thêm.

Tuy nhiên, trên bộ dữ liệu mất cân bằng, Accuracy cao không nhất thiết phản ánh khả năng phát hiện tốt các trường hợp mắc bệnh.

Bộ dữ liệu của nhóm sau làm sạch gồm 96.146 quan sát, trong đó tỷ lệ mẫu có nhãn đái tháo đường chỉ chiếm 8,82%.

Nghiên cứu tập trung khảo sát ba yếu tố:

1. Điều chỉnh ngưỡng quyết định từ 0,50 xuống ngưỡng thấp hơn nhằm hạn chế bỏ sót trường hợp dương tính.
2. Áp dụng trọng số lớp nghịch đảo tần suất (class_weight="balanced") trong quá trình huấn luyện.
3. Thay đổi tỷ lệ lớp của tập kiểm tra để đánh giá ảnh hưởng của thành phần mẫu đến các chỉ số hiệu năng.

Hai phương pháp đầu có thể thay đổi kết quả phân loại. Phương pháp thứ ba không thay đổi mô hình đã huấn luyện mà chỉ thay đổi thành phần dữ liệu được sử dụng để đánh giá.

### Khoảng trống nghiên cứu

Các nghiên cứu liên quan thường tập trung vào lựa chọn thuật toán, kỹ thuật cân bằng dữ liệu hoặc tối ưu hóa hiệu năng phân loại.

Trong phạm vi các tài liệu được khảo sát, nhóm xác định nhu cầu phân biệt rõ tác động của ngưỡng phân loại, trọng số lớp và tỷ lệ lớp trong tập kiểm tra đối với hiệu năng và chất lượng xác suất dự đoán.

Nghiên cứu của nhóm đối chiếu ba yếu tố này trong cùng một quy trình thực nghiệm, sử dụng hồi quy logistic làm mô hình chính.

## 2. Chiến lược tìm kiếm tài liệu (Search Strategy)

### 2.1. Nguồn tài liệu

Các nguồn phục vụ rà soát và kiểm chứng bổ sung:

- PubMed.
- PubMed Central.
- Trang xuất bản của Nature, Frontiers, BMJ và Wiley.
- Các bài báo được trích dẫn trong bản thảo nghiên cứu của nhóm.

### 2.2. Từ khóa và truy vấn đề xuất

- "diabetes prediction" AND "logistic regression"
- "diabetes classification" AND "class imbalance"
- "logistic regression" AND "classification threshold"
- "class imbalance" AND ("precision" OR "recall")
- "logistic regression" AND "probability calibration"
- "diabetes prediction" AND ("class weighting" OR "SMOTE")

### 2.3. Tiêu chí lựa chọn

- Nghiên cứu liên quan trực tiếp đến phân loại đái tháo đường hoặc dữ liệu y sinh mất cân bằng.
- Tài liệu trình bày rõ phương pháp thống kê hoặc phương pháp đánh giá mô hình.
- Có thông tin về tác giả, năm xuất bản và nguồn xuất bản có thể kiểm chứng.
- Ưu tiên bài báo khoa học đã qua bình duyệt và tài liệu phương pháp luận có uy tín.

Các truy vấn Boolean trên được xây dựng để chuẩn hóa quá trình rà soát tài liệu bổ sung. Đây không phải tổng quan hệ thống và không được xem là lịch sử tìm kiếm ban đầu của nhóm.

## 3. Cơ sở lý thuyết

### 3.1. Hồi quy logistic và ngưỡng phân loại

Hồi quy logistic ước lượng xác suất thuộc lớp dương tính dựa trên các biến đầu vào.

Ngưỡng 0,50 là ngưỡng quyết định thông dụng nhưng không nhất thiết phù hợp với mục tiêu hạn chế bỏ sót bệnh.

Việc giảm ngưỡng có thể làm tăng Recall nhưng đồng thời làm tăng số trường hợp dương tính giả.

Tài liệu tham khảo: Hosmer và cộng sự (2013).

DOI: 10.1002/9781118548387

### 3.2. Đánh giá mô hình trên dữ liệu mất cân bằng

Saito và Rehmsmeier (2015) chỉ ra giá trị của đường cong Precision-Recall trong đánh giá các mô hình phân loại trên dữ liệu mất cân bằng.

Precision phụ thuộc vào tỷ lệ lớp dương tính của tập đánh giá. Vì vậy, việc thay đổi tỷ lệ lớp có thể làm thay đổi Precision ngay cả khi mô hình không thay đổi.

Trong nghiên cứu của nhóm, Recall không đổi trên tập Test cân bằng vì toàn bộ mẫu dương tính được giữ lại và ngưỡng phân loại không thay đổi.

DOI: 10.1371/journal.pone.0118432

### 3.3. Trọng số lớp và hiệu chuẩn xác suất

Các phương pháp xử lý mất cân bằng có thể cải thiện độ nhạy nhưng không nhất thiết cải thiện khả năng phân biệt giữa hai lớp.

Van den Goorbergh và cộng sự (2022) cho thấy một số phương pháp tái lấy mẫu có thể làm suy giảm chất lượng hiệu chuẩn xác suất của hồi quy logistic.

Đối với phương pháp trọng số lớp trong nghiên cứu hiện tại, ảnh hưởng đến chất lượng xác suất cần được đánh giá trực tiếp thông qua Calibration Curve, Brier Score và Log Loss.

DOI: 10.1093/jamia/ocac093

### 3.4. Hiệu chuẩn và báo cáo mô hình y sinh

Van Calster và cộng sự (2019) nhấn mạnh vai trò của hiệu chuẩn xác suất bên cạnh khả năng phân biệt của mô hình.

DOI: 10.1186/s12916-019-1466-7

Hướng dẫn TRIPOD+AI của Collins và cộng sự (2024) cung cấp các khuyến nghị về báo cáo minh bạch quá trình phát triển và đánh giá mô hình dự báo y sinh.

DOI: 10.1136/bmj-2023-078378

## 4. Ma trận bằng chứng (Evidence Matrix)

| Tác giả/Năm | Thiết kế nghiên cứu | Cỡ mẫu | Phương pháp thống kê/Mô hình | Kết quả chính | Hạn chế |
|---|---|---|---|---|---|
| Shao và cộng sự (2024) | Nghiên cứu thực nghiệm trên dữ liệu đái tháo đường | 100.000 quan sát ban đầu | SMOTE, Random Under-Sampling, LightGBM, Optuna | Accuracy tăng từ 97,07% lên 97,11% | Khác quy trình cân bằng, tối ưu và đánh giá so với nghiên cứu hiện tại |
| Dadashpour và cộng sự (2026) | So sánh các mô hình phân loại đái tháo đường | 99.982 quan sát | Logistic Regression, XGBoost, Random Forest và các mô hình khác | Logistic Regression đạt Accuracy trung bình 96,01% và Recall 61,41% theo Bảng 2 | Khác quy trình đánh giá; cần kiểm chứng trên quần thể độc lập |
| Kaliappan và cộng sự (2024) | So sánh mô hình và phương pháp lựa chọn đặc trưng trên bốn bộ dữ liệu | Tập dữ liệu số 2: 1.499 quan sát theo Bảng 2 | Các mô hình học máy và phương pháp lựa chọn đặc trưng | HbA1c, đường huyết và BMI là các đặc trưng quan trọng trên tập dữ liệu số 2 | Khác cỡ mẫu, phương pháp lựa chọn biến và thiết kế đánh giá |
| Van den Goorbergh và cộng sự (2022) | Nghiên cứu mô phỏng và nghiên cứu tình huống | Thay đổi theo kịch bản mô phỏng | Logistic Regression, Ridge, SMOTE, Oversampling, Undersampling | Tái lấy mẫu có thể làm giảm chất lượng hiệu chuẩn mà không cải thiện AUROC | Không nghiên cứu trực tiếp phương pháp class_weight của nhóm |
| Nhóm 15 | Phân tích thứ cấp dữ liệu đái tháo đường | 96.146 quan sát | Logistic Regression, điều chỉnh ngưỡng, trọng số lớp và thay đổi thành phần tập Test | Recall tăng từ 66,04% lên 83,18% khi giảm ngưỡng từ 0,50 xuống 0,14 | Chưa kiểm chứng trên dữ liệu lâm sàng độc lập |

## 5. Vị trí và đóng góp của nghiên cứu hiện tại

Khác với việc tập trung lựa chọn thuật toán có Accuracy cao nhất, nghiên cứu của nhóm tập trung phân tích riêng ảnh hưởng của ba yếu tố:

- Ngưỡng phân loại.
- Trọng số lớp trong quá trình huấn luyện.
- Thành phần lớp trong tập kiểm tra.

Trên tập Test đầy đủ, mô hình Logistic Regression tại ngưỡng 0,50 đạt Accuracy 96,09%, Precision 86,42% và Recall 66,04%.

Khi giảm ngưỡng xuống 0,14, Recall tăng lên 83,18%, trong khi Precision giảm xuống 52,35%.

Khi sử dụng trọng số lớp cân bằng, Recall đạt 88,60% tại ngưỡng 0,50.

Trên tập Test cân bằng 1:1 tại ngưỡng 0,14, Precision tăng lên 92,40% nhưng Recall giữ nguyên do toàn bộ mẫu dương tính được giữ lại.

Đóng góp của nghiên cứu là làm rõ sự khác biệt giữa thay đổi quyết định phân loại, thay đổi quá trình huấn luyện và thay đổi thành phần tập đánh giá.

Nghiên cứu không đề xuất thuật toán mới, không khẳng định vượt trội hơn các nghiên cứu trước và chưa xác lập khả năng dự báo ca bệnh mới trong tương lai.

## 6. Sử dụng AI và kiểm chứng tài liệu (AI Review)

ChatGPT được sử dụng để hỗ trợ rà soát cấu trúc tổng quan y văn, phát hiện các nhận định chưa chính xác, đề xuất truy vấn tìm kiếm và hỗ trợ đối chiếu tài liệu tham khảo.

Các thông tin do AI cung cấp phải được thành viên nhóm kiểm tra trực tiếp trên nguồn xuất bản gốc trước khi xác nhận hoàn thành.

Nội dung kiểm chứng bao gồm:

- Tên tác giả và năm xuất bản.
- DOI và nguồn xuất bản.
- Cỡ mẫu và thiết kế nghiên cứu.
- Phương pháp thống kê.
- Kết quả được báo cáo trong bài báo gốc.
- Mức độ phù hợp của tài liệu với nghiên cứu hiện tại.

Lịch sử sử dụng AI được lưu trong thư mục prompts/ và khai báo tại docs/AI_USAGE_DECLARATION.md.

Trạng thái: đã thực hiện đối chiếu nguồn có hỗ trợ AI; thành viên nhóm cần hoàn tất kiểm chứng thủ công trước khi đóng Issue 03.

## 7. Tài liệu tham khảo

1. Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). Applied Logistic Regression, 3rd edition. Wiley. DOI: 10.1002/9781118548387.

2. Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. PLOS ONE. DOI: 10.1371/journal.pone.0118432.

3. Van den Goorbergh, R., et al. (2022). The harm of class imbalance corrections for risk prediction models: illustration and simulation using logistic regression. Journal of the American Medical Informatics Association. DOI: 10.1093/jamia/ocac093.

4. Van Calster, B., et al. (2019). Calibration: the Achilles heel of predictive analytics. BMC Medicine. DOI: 10.1186/s12916-019-1466-7.

5. Shao, H., et al. (2024). Optimization of diabetes prediction methods based on combinatorial balancing algorithm. Nutrition & Diabetes. DOI: 10.1038/s41387-024-00324-z.

6. Dadashpour, M., et al. (2026). Evaluation and comparison of machine learning methods for type 2 diabetes classification and associated factors. Healthcare Informatics Research. DOI: 10.4258/hir.2026.32.3.214.

7. Kaliappan, J., et al. (2024). Analyzing classification and feature selection strategies for diabetes prediction across diverse diabetes datasets. Frontiers in Artificial Intelligence. DOI: 10.3389/frai.2024.1421751.

8. Collins, G. S., et al. (2024). TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. DOI: 10.1136/bmj-2023-078378.
