# Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra

Dự án học phần Thống kê Y sinh và Khoa học Dữ liệu (BSDS) – Nhóm 15 (Trường Điện – Điện tử, Đại học Bách khoa Hà Nội).

* **Thành viên:** Trần Hương Giang (202414497) – Vũ Thị Mỹ (202414548)
* **Giảng viên hướng dẫn:** TS. Trần Anh Vũ – TS. Hoàng Quang Huy

---

## 1. Mục tiêu dự án

Nghiên cứu khảo sát hiệu năng của mô hình hồi quy logistic nhị phân trong bài toán phân loại tình trạng đái tháo đường trên dữ liệu sức khỏe mất cân bằng, tập trung trả lời ba câu hỏi nghiên cứu chính:

1. **Ảnh hưởng của ngưỡng phân loại:** Việc dịch chuyển ngưỡng quyết định (`t = 0,50`, `t = 0,49`, `t = 0,14`) làm thay đổi sự đánh đổi giữa độ chính xác dương tính (Precision), độ nhạy (Recall) và số lượng ca bỏ sót (FN) / cảnh báo sai (FP) như thế nào?
2. **Ảnh hưởng của cân trọng số lớp (`class_weight="balanced"`):** Việc thay đổi hàm mất mát trong huấn luyện tác động ra sao đến khả năng phát hiện lớp thiểu số và chất lượng hiệu chuẩn xác suất (Brier score, Log Loss, đường cong hiệu chuẩn)?
3. **Ảnh hưởng của thành phần tập kiểm tra:** Các chỉ số đánh giá (đặc biệt là Precision) biến đổi như thế nào khi đánh giá cùng tập dự đoán trên tập kiểm tra đầy đủ (tỷ lệ dương tính `8,82%`) so với tập con kiểm tra cân bằng `1:1` (`50%`)?

## 2. Mô tả dữ liệu

* **Nguồn gốc:** Bộ dữ liệu công khai *Diabetes Prediction Dataset* do tác giả Mustafa chia sẻ trên Kaggle (`https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset`), lưu tại `data/raw/diabetes_prediction_dataset.csv`.
* **Cỡ mẫu & Làm sạch:** Dữ liệu gốc gồm `100.000` quan sát và `9` thuộc tính (`8` biến đầu vào, `1` biến mục tiêu `diabetes`), không có giá trị khuyết/NaN. Sau khi loại bỏ `3.854` bản ghi trùng lặp hoàn toàn, dữ liệu phân tích còn `96.146` quan sát (`87.664` mẫu âm tính `0` và `8.482` mẫu dương tính `1`, tỷ lệ dương tính `8,82%`).
* **Biến chính:**
  * *Nhân khẩu học:* `gender` (Female, Male, Other), `age` (tuổi, 0,08–80).
  * *Bệnh nền:* `hypertension` (tăng huyết áp, 0/1), `heart_disease` (bệnh tim, 0/1).
  * *Lối sống:* `smoking_history` (6 mức: `No Info`, `never`, `former`, `current`, `not current`, `ever`).
  * *Chỉ số xét nghiệm & nhân trắc:* `bmi`, `HbA1c_level`, `blood_glucose_level`.
  * *Biến mục tiêu:* `diabetes` (`0`: không có nhãn đái tháo đường, `1`: có nhãn đái tháo đường).
* **Giấy phép & Quyền riêng tư:** Dữ liệu thứ cấp công khai trên Kaggle (CC0 / Public Domain theo thông tin hiện tại của nhóm). Tệp dữ liệu không chứa các trường định danh cá nhân trực tiếp. Cần đối chiếu giấy phép với nguồn dữ liệu gốc.

## 3. Quy trình làm việc

Dữ liệu thô (`data/raw/`) → xử lý & phân tích tại `notebooks/PPTK_Diabetes.ipynb` → xuất bảng biểu & hình ảnh → tổng hợp báo cáo tại `reports/`.

Các bước triển khai cụ thể của nhóm:

1. **Làm sạch dữ liệu:** Loại bỏ `3.854` dòng trùng lặp hoàn toàn trên 9 cột (`100.000` → `96.146` quan sát). Giữ `"No Info"` ở cột `smoking_history` như một mức phân loại riêng.

2. **Chia tập phân tầng (`random_state = 42`):** Chia dữ liệu sau làm sạch theo tỷ lệ `70:15:15` thành tập **Huấn luyện (`67.302`)**, **Xác thực (`14.422`)** và **Kiểm tra đầy đủ (`14.422`)**. Từ tập Kiểm tra đầy đủ, tạo thêm tập con **Kiểm tra cân bằng `1:1` (`2.544`)** gồm toàn bộ `1.272` ca dương tính và `1.272` ca âm tính lấy mẫu ngẫu nhiên không hoàn lại.

3. **Tiền xử lý chống rò rỉ dữ liệu:** Khớp `StandardScaler` (cho 4 biến liên tục) và `OneHotEncoder` (cho 2 biến phân loại) **chỉ trên tập Huấn luyện**, sau đó áp dụng biến đổi cho tập Xác thực và Kiểm tra.

4. **Huấn luyện & Lựa chọn ngưỡng:** Huấn luyện mô hình `LogisticRegression` (phạt L2, `C=1`, `solver=lbfgs`) ở hai cấu hình (`class_weight=None` và `class_weight="balanced"`), đối chiếu với mô hình tham chiếu `RandomForestClassifier`. Quét `99` ngưỡng (`0,01`–`0,99`) trên tập Xác thực để chốt ngưỡng tối đa F1 (`t = 0,49`) và ngưỡng cao nhất đạt `Recall >= 80%` (`t = 0,14`).

5. **Đánh giá & Suy diễn thống kê:** Đánh giá đồng thời trên tập Kiểm tra đầy đủ và tập Kiểm tra cân bằng `1:1`; đánh giá hiệu chuẩn xác suất (Brier score, Log Loss, Calibration curve); ước lượng khoảng tin cậy `95%` bằng Bootstrap phân tầng `500` lần và phân tích tỷ số odds (Odds Ratio) bằng `statsmodels`.

## 4. Cài đặt và thực thi

Cần Python 3.12 trở lên và Git (hoặc dùng GitHub Codespaces / Google Colab). Chạy được trên Windows, macOS, Linux.

```bash
python run.py setup       # cài đặt, chạy một lần
python run.py data        # lấy hoặc sinh dữ liệu
python run.py analysis    # chạy notebook theo thứ tự
python run.py check       # kiểm tra theo mốc trong project.yml; thêm M1..M4 để chọn mốc
python run.py report      # sinh báo cáo tiến độ
```

## 5. Giới hạn của nghiên cứu (Limitations)

* **Nguồn gốc và tính đại diện của dữ liệu:** Nghiên cứu sử dụng dữ liệu thứ cấp từ Kaggle. Quy trình tuyển chọn mẫu, đặc điểm quần thể, thời điểm thu thập dữ liệu và phương pháp xác lập nhãn bệnh chưa được mô tả đầy đủ. Do đó, chưa thể khẳng định bộ dữ liệu đại diện cho quần thể bệnh nhân trong thực tế.

* **Mất cân bằng lớp:** Tỷ lệ mẫu có nhãn đái tháo đường sau làm sạch chỉ chiếm 8,82%. Accuracy cao không nhất thiết phản ánh khả năng phát hiện tốt lớp thiểu số. Vì vậy, cần đánh giá đồng thời Recall, Precision, Specificity, F1-score và các chỉ số phù hợp khác.

* **Giới hạn của phương pháp:** Hồi quy logistic giả định mối quan hệ tuyến tính trên thang logit đối với các biến liên tục nếu không có phép biến đổi bổ sung, nên có thể gặp hạn chế khi biểu diễn các mối quan hệ phi tuyến phức tạp.

* **Sự đánh đổi giữa Recall và Precision:** Việc giảm ngưỡng phân loại hoặc áp dụng trọng số lớp có thể làm tăng Recall nhưng đồng thời làm giảm Precision và tăng số trường hợp dương tính giả. Cân bằng trọng số lớp cũng có thể ảnh hưởng đến chất lượng hiệu chuẩn xác suất.

* **Ảnh hưởng của thành phần tập kiểm tra:** Tập kiểm tra cân bằng 1:1 chỉ phục vụ phân tích bổ sung về ảnh hưởng của tỷ lệ lớp đến các chỉ số đánh giá. Kết quả trên tập này không được sử dụng để thay thế kết quả trên tập kiểm tra đầy đủ hoặc khẳng định mô hình đã được cải thiện.

* **Khả năng khái quát hóa:** Mô hình chưa được kiểm chứng trên bộ dữ liệu độc lập từ các cơ sở y tế hoặc quần thể khác. Hiệu năng thực tế có thể thay đổi khi áp dụng trên dữ liệu có đặc điểm phân bố khác với dữ liệu huấn luyện.

* **Phạm vi suy luận thống kê:** Các mối liên hệ giữa đặc trưng đầu vào và nhãn đái tháo đường không đồng nghĩa với quan hệ nhân quả.

* **Phạm vi ứng dụng lâm sàng:** Nghiên cứu đánh giá khả năng phân loại tình trạng đái tháo đường có sẵn, chưa chứng minh khả năng dự báo ca bệnh mới trong tương lai. Mô hình chưa đủ cơ sở để triển khai chẩn đoán lâm sàng và không thay thế quyết định chuyên môn của bác sĩ.
