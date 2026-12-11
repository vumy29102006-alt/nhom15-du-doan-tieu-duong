# 05. Kế hoạch Phân tích Thống kê (Statistical Analysis Plan – SAP)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Biến số & Tiền xử lý Thống kê
* **Biến kết cục (Outcome):** `diabetes` (`0` = Âm tính, `1` = Dương tính).
* **Biến dự báo (Predictors):**
  * `4` biến liên tục: `age`, `bmi`, `HbA1c_level`, `blood_glucose_level` — chuẩn hóa Z-score (`StandardScaler`) khớp trên tập Huấn luyện.
  * `2` biến nhị phân sẵn có: `hypertension`, `heart_disease` (`0/1`).
  * `2` biến phân loại danh nghĩa: `gender` (`Female`, `Male`, `Other`) và `smoking_history` (`No Info`, `never`, `former`, `current`, `not current`, `ever`) — mã hóa `OneHotEncoder(drop="first")` cho mô hình suy diễn và `OneHotEncoder(handle_unknown="ignore")` cho mô hình dự báo.

## 2. Thiết kế Thực nghiệm & Các Mô hình So sánh
1. **Mô hình cơ sở (Baseline Logistic Regression):** Hồi quy logistic phạt L2 (`C=1,0`, `solver="lbfgs"`, `class_weight=None`).
2. **Mô hình cân trọng số lớp (Weighted Logistic Regression):** Hồi quy logistic phạt L2 (`C=1,0`, `solver="lbfgs"`, `class_weight="balanced"`).
3. **Mô hình tham chiếu phi tuyến (Reference Random Forest):** `RandomForestClassifier(n_estimators=200, random_state=42)` để đối chiếu giới hạn năng lực phân tách của mô hình tuyến tính.

## 3. Quy tắc Lựa chọn Ngưỡng Quyết định (Trên Tập Xác thực `14.422` mẫu)
* Tuyệt đối **không** dùng tập Kiểm tra để dò ngưỡng.
* Quét `99` ngưỡng từ `0,01` đến `0,99` (bước nhảy `0,01`) trên tập Xác thực của mô hình cơ sở để xác định 3 mốc đánh giá cố định:
  1. **Ngưỡng mặc định:** `t = 0,50`.
  2. **Ngưỡng tối đa hóa F1-score:** `t = 0,49`.
  3. **Ngưỡng ưu tiên sàng lọc (`Recall >= 80%`):** chọn ngưỡng cao nhất giữ được độ nhạy tối thiểu `80%` trên tập Xác thực → chốt **`t = 0,14`**.

## 4. Các Chỉ số Đánh giá & Phương pháp Suy diễn
* **Khả năng phân biệt (Discrimination):** ROC-AUC, PR-AUC (Average Precision).
* **Hiệu năng tại ngưỡng cố định:** Accuracy, Precision (PPV), Recall (Sensitivity), Specificity, F1-score, Ma trận nhầm lẫn (`TP, FP, FN, TN`).
* **Đánh giá hiệu chuẩn xác suất (Calibration):** Brier score, Log Loss, và đường cong hiệu chuẩn (`10` phân vị / bins) trên tập Kiểm tra đầy đủ (`14.422` mẫu) lẫn tập Kiểm tra cân bằng `1:1` (`2.544` mẫu).
* **Ước lượng độ bất định (Uncertainty):** Tính khoảng tin cậy `95%` (KTC `95%`) bằng phương pháp **Bootstrap phân tầng `500` lần** (`random_state=42`) trên tập Kiểm tra.
* **Phân tích yếu tố liên quan (Association Analysis):** Ước lượng mô hình hồi quy logistic không phạt trên `statsmodels.api.Logit` (tập Huấn luyện `67.302` mẫu) để tính hệ số $\beta$, sai số chuẩn (SE), trị số $p$, và **tỷ số odds hiệu chỉnh (Adjusted OR)** kèm KTC `95%`.
