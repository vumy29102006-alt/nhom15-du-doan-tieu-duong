# 03. Tổng quan Tài liệu & Cơ sở Phương pháp luận (Literature Review)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Bối cảnh & Khoảng trống Nghiên cứu
Trong các nghiên cứu ứng dụng học máy để phân loại nguy cơ đái tháo đường trên dữ liệu bảng y sinh mất cân bằng, ba kỹ thuật thường xuyên được sử dụng để nâng cao độ nhạy (Recall) phát hiện ca bệnh gồm:
1. Hạ ngưỡng quyết định từ mức mặc định `0,50` xuống mức thấp hơn.
2. Áp dụng trọng số lớp nghịch đảo tần suất (`class_weight="balanced"`).
3. Đánh giá mô hình trên tập kiểm tra đã lấy mẫu cân bằng `1:1`.

**Khoảng trống phương pháp luận:** Nhiều báo cáo thực hành thay đổi đồng thời cả trọng số lớp, ngưỡng quyết định và tỷ lệ lớp của tập kiểm tra, sau đó kết luận mô hình được "cải thiện vượt bậc". Thực chất, các chỉ số như Precision phụ thuộc trực tiếp vào tỷ lệ hiện mắc của tập kiểm tra, còn việc gán trọng số lớp làm biến dạng thang xác suất hậu nghiệm thay vì tăng năng lực phân tách nội tại của mô hình tuyến tính.

## 2. Cơ sở Lý thuyết & Tài liệu Tham khảo Chính

| Chủ đề | Tài liệu tham khảo tiêu biểu | Nguyên lý cốt lõi áp dụng vào nghiên cứu |
| :--- | :--- | :--- |
| **Hồi quy Logistic & Lựa chọn ngưỡng** | Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied Logistic Regression* (3rd ed.). Wiley. | Hồi quy logistic ước lượng xác suất hậu nghiệm $P(Y=1 \mid X)$; ngưỡng mặc định `0,50` tối ưu hóa độ chính xác tổng thể (Accuracy) trên dữ liệu cân bằng nhưng bỏ sót nhiều ca bệnh khi tỷ lệ dương tính thấp (`8,82%`). |
| **Đánh giá trên dữ liệu mất cân bằng (ROC vs. PR)** | Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLoS ONE*, 10(3), e0118432. | ROC-AUC và Độ nhạy (Recall) bất biến trước tỷ lệ dương tính của tập kiểm tra, trong khi Precision và PR-AUC thay đổi mạnh theo tỷ lệ hiện mắc. Đánh giá trên tập cân bằng `1:1` (`50%`) làm tăng giả tạo Precision so với quần thể gốc (`8,82%`). |
| **Hiệu chuẩn xác suất & Trọng số lớp** | Van Calster, B., et al. (2019). Calibration: the Achilles heel of predictive analytics. *BMC Medicine*, 17(1), 230; King, G., & Zeng, L. (2001). Logistic regression in rare events data. *Political Analysis*, 9(2), 137–163. | Gán trọng số lớp (`class_weight="balanced"`) làm dịch chuyển hệ số chặn và nâng cao xác suất dự đoán, khiến mô hình bị **đánh giá quá cao nguy cơ** (over-prediction), làm xấu Brier score và Log Loss nếu không hiệu chuẩn lại. |
| **Hướng dẫn báo cáo mô hình dự báo y sinh** | Collins, G. S., et al. (2015). Transparent reporting of a multivariable prediction model for individual prognosis or diagnosis (TRIPOD). *BMJ*, 350, g7594. | Yêu cầu báo cáo đầy đủ cả khả năng phân biệt (discrimination) lẫn độ hiệu chuẩn (calibration), phân chia tập dữ liệu minh bạch và nêu rõ giới hạn áp dụng lâm sàng. |

## 3. Vị trí của Nghiên cứu Hiện tại
* Thay vì tìm kiếm thuật toán phức tạp nhất, nghiên cứu của Nhóm 15 thiết kế thực nghiệm đối chứng trên `96.146` hồ sơ sức khỏe để **cô lập từng yếu tố** (ngưỡng quyết định, `class_weight`, và tỷ lệ lớp tập kiểm tra) trên cùng một mô hình hồi quy logistic, đồng thời đối chiếu với mô hình tham chiếu `RandomForestClassifier`.
* Kết quả cung cấp minh chứng thực nghiệm rõ ràng cho quy trình chuẩn khi báo cáo mô hình sàng lọc y sinh mất cân bằng.
