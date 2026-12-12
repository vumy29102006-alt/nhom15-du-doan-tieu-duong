# 01. Câu hỏi Lâm sàng & Bài toán Nghiên cứu (Clinical Question)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ – TS. Hoàng Quang Huy  

---

## 1. Bối cảnh y sinh & Vấn đề thực tiễn
* Đái tháo đường là bệnh lý chuyển hóa mạn tính phổ biến; việc sàng lọc sớm trên dữ liệu sức khỏe thường gặp tình trạng **mất cân bằng lớp** (số ca dương tính chiếm tỷ lệ thấp hơn nhiều so với nhóm âm tính).
* Trong nhiều báo cáo thực hành học máy y sinh, khi cải thiện khả năng phát hiện ca bệnh (Recall), người thực hiện thường thay đổi đồng thời nhiều yếu tố (điều chỉnh ngưỡng quyết định, gán trọng số lớp khi huấn luyện, hoặc đánh giá trên tập kiểm tra đã lấy mẫu cân bằng `1:1`) mà không tách biệt vai trò của từng can thiệp. Điều này dễ dẫn đến ngộ nhận về hiệu năng thực tế của mô hình khi triển khai trên quần thể gốc.

## 2. Khung PICO / PECO
* **Population (Quần thể nghiên cứu):** `96.146` bản ghi hồ sơ sức khỏe cá nhân đã loại bỏ trùng lặp từ bộ dữ liệu *Diabetes Prediction Dataset* (độ tuổi từ `0,08` đến `80`, bao gồm cả nam, nữ và nhóm khác).
* **Intervention / Exposure (Can thiệp / Phương pháp khảo sát):** Mô hình hồi quy logistic nhị phân (`LogisticRegression`) được khảo sát độc lập qua 3 yếu tố:
  1. Dịch chuyển ngưỡng phân loại (`t = 0,50`, `t = 0,49` tối ưu F1, và `t = 0,14` đạt `Recall >= 80%`).
  2. Thay đổi trọng số lớp trong hàm mất mát (`class_weight = None` so với `class_weight = "balanced"`).
  3. Thay đổi thành phần tập kiểm tra (tập kiểm tra đầy đủ tỷ lệ dương tính `8,82%` so với tập con kiểm tra cân bằng `1:1` tỷ lệ `50%`).
* **Comparison (Đối chiếu):** Cấu hình hồi quy logistic cơ sở (`class_weight = None`, ngưỡng mặc định `t = 0,50`) đánh giá trên tập kiểm tra đầy đủ giữ nguyên phân bố tự nhiên, cùng mô hình tham chiếu phi tuyến `RandomForestClassifier`.
* **Outcome (Kết cục đánh giá):**
  * Chỉ số phân loại: Precision, Recall (Độ nhạy), Specificity (Độ đặc hiệu), F1-score, ROC-AUC, PR-AUC, ma trận nhầm lẫn (TP, FP, FN, TN).
  * Chất lượng xác suất dự báo: Brier score, Log Loss và đường cong hiệu chuẩn (Calibration curve).
  * Ý nghĩa thống kê yếu tố nguy cơ: Tỷ số odds hiệu chỉnh (Adjusted Odds Ratio – OR) và khoảng tin cậy `95%`.

## 3. Câu hỏi nghiên cứu chính
1. **RQ1 (Ảnh hưởng của ngưỡng quyết định):** Khi giữ nguyên mô hình hồi quy logistic cơ sở, việc hạ ngưỡng phân loại từ `0,50` xuống `0,49` và `0,14` làm thay đổi sự đánh đổi giữa Precision, Recall và số lượng ca bỏ sót (FN) / cảnh báo dương tính giả (FP) như thế nào?
2. **RQ2 (Ảnh hưởng của trọng số lớp):** Việc áp dụng `class_weight="balanced"` trong quá trình huấn luyện có cải thiện khả năng phân tách tổng thể (ROC-AUC, PR-AUC) hay chủ yếu làm dịch chuyển thang xác suất dự báo và làm giảm độ hiệu chuẩn (tăng Brier score, Log Loss)?
3. **RQ3 (Ảnh hưởng của thành phần tập kiểm tra):** Cùng một bộ dự đoán của mô hình, các chỉ số như ROC-AUC, Recall, Specificity và Precision thay đổi ra sao khi chuyển từ tập kiểm tra đầy đủ (`8,82%` dương tính) sang tập con kiểm tra cân bằng `1:1` (`50%` dương tính)?

## 4. Ý nghĩa ứng dụng
* Cung cấp bằng chứng định lượng rõ ràng giúp phân biệt rạch ròi giữa **cải thiện mô hình** với **thay đổi ngưỡng quyết định** và **hiệu ứng tỷ lệ hiện mắc của tập đánh giá**.
* Hỗ trợ lựa chọn chiến lược báo cáo và hiệu chuẩn xác suất minh bạch khi xây dựng công cụ hỗ trợ sàng lọc nguy cơ đái tháo đường ban đầu.

