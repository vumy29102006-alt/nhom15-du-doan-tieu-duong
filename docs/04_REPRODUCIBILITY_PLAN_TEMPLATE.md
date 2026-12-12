# 04. Kế hoạch Đảm bảo Tính Tái lập (Reproducibility Plan)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Quản lý Phiên bản & Cấu trúc Kho lưu trữ
* **Kho lưu trữ mã nguồn:** GitHub (`nhom15-du-doan-tieu-duong`), tuân thủ chuẩn cấu trúc thư mục học phần BSDS:
  * `data/raw/diabetes_prediction_dataset.csv`: Dữ liệu gốc bất biến (không chỉnh sửa trực tiếp tệp gốc).
  * `notebooks/PPTK_Diabetes.ipynb`: Toàn bộ mã nguồn làm sạch, chia tập, huấn luyện, chọn ngưỡng, bootstrap và xuất bảng biểu/hình ảnh.
  * `docs/`: Bộ tài liệu quản trị dự án, kế hoạch phân tích, đánh giá mô hình, đạo đức và khai báo AI.
  * `claims/` & `prompts/`: Sổ đăng ký tuyên bố khoa học có bằng chứng và lịch sử tương tác AI.
  * `reports/`: Báo cáo cuối kỳ và slide thuyết trình.

## 2. Môi trường Phần mềm & Thư viện
* **Ngôn ngữ & Nền tảng:** Python 3.9+ (tương thích Python 3.12 trên Windows/Linux/macOS và Google Colab).
* **Danh sách thư viện cố định:**
  * `numpy` (xử lý mảng số học và lấy mẫu bootstrap)
  * `pandas` (đọc dữ liệu, loại bỏ trùng lặp, tổng hợp bảng kết quả)
  * `matplotlib` (vẽ biểu đồ phân phối, đường cong ROC/PR, đường cong hiệu chuẩn, Odds Ratio)
  * `scikit-learn` (`train_test_split`, `StandardScaler`, `OneHotEncoder`, `ColumnTransformer`, `Pipeline`, `LogisticRegression`, `RandomForestClassifier`, các hàm tính chỉ số phân loại & hiệu chuẩn)
  * `statsmodels` (`sm.Logit` ước lượng hệ số hồi quy, sai số chuẩn, p-value và khoảng tin cậy 95% của Odds Ratio)
  * `openpyxl` (xuất bảng kết quả định dạng `.xlsx`)

## 3. Kiểm soát Tính Ngẫu nhiên (Random Seed Control)
Để đảm bảo mọi lần chạy lại trên bất kỳ máy tính nào đều cho ra **cùng một kết quả số học chính xác**:
* Cố định hạt giống ngẫu nhiên toàn cục: **`RANDOM_STATE = 42`**.
* Áp dụng `random_state=42` cho tất cả các bước có yếu tố ngẫu nhiên:
  1. `train_test_split(..., stratify=y, random_state=42)` khi chia tập `70:15:15` (`67.302` Train / `14.422` Val / `14.422` Test).
  2. Lấy mẫu ngẫu nhiên không hoàn lại (`np.random.default_rng(42)`) để tạo tập con kiểm tra cân bằng `1:1` (`2.544` mẫu).
  3. Khởi tạo mô hình `LogisticRegression(random_state=42)` và `RandomForestClassifier(random_state=42)`.
  4. Vòng lặp Bootstrap phân tầng `500` lần (`np.random.default_rng(42)`) tính khoảng tin cậy `95%`.

## 4. Quy trình Chạy lại Từ đầu (End-to-End Execution)
1. Tải kho lưu trữ về máy hoặc mở trên Google Colab.
2. Đảm bảo tệp `diabetes_prediction_dataset.csv` nằm tại `data/raw/diabetes_prediction_dataset.csv`.
3. Mở `notebooks/PPTK_Diabetes.ipynb` và chạy tuần tự tất cả các ô mã từ trên xuống dưới (*Restart & Run All*).
4. Kiểm tra các bảng số liệu và biểu đồ được sinh tự động trong thư mục `output/` khớp với các giá trị báo cáo trong `docs/06_MODEL_EVALUATION_TEMPLATE.md` và `claims/CLAIM_REGISTER.md`.



