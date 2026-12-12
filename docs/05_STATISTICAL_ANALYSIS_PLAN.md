# 05. Kế hoạch phân tích thống kê (SAP)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)

---

> Trạng thái: tài liệu được hệ thống hóa hồi cứu để đối chiếu với mã nguồn và bản thảo; không phải kế hoạch đăng ký trước. Không có bằng chứng về một SAP được khóa trước khi phân tích. Các ngưỡng cụ thể là kết quả chọn trên validation, không phải ngưỡng lâm sàng định trước.

## 1. Câu hỏi và biến số
Mục tiêu là đánh giá ảnh hưởng riêng của ngưỡng quyết định, trọng số lớp và thành phần tập kiểm tra đối với phân loại nhãn đái tháo đường. Đây là phân tích dữ liệu thứ cấp, không nhằm xác định quan hệ nhân quả hoặc dự báo ca bệnh mới.

- Kết cục: `diabetes` (0: âm tính; 1: dương tính).
- Biến dự báo liên tục: `age`, `bmi`, `HbA1c_level`, `blood_glucose_level`.
- Biến nhị phân: `hypertension`, `heart_disease`.
- Biến danh nghĩa: `gender`, `smoking_history`; giữ `No Info` như một mức thông tin không có, không coi đó là chưa từng hút thuốc.
- Tuổi, giới tính, BMI, bệnh đồng mắc và các yếu tố lối sống có thể liên quan đồng thời với nhiều biến và kết cục. Mô hình OR điều chỉnh theo các biến đo được; không xác lập tập biến gây nhiễu nhân quả đầy đủ. Tiền sử gia đình, thuốc, dinh dưỡng và hoạt động thể lực không có trong dữ liệu.

## 2. Dữ liệu, mô tả và tiền xử lý
Kiểm tra kiểu dữ liệu, nhãn, giá trị thiếu và dòng trùng; loại các dòng trùng hoàn toàn trước khi chia tập. Nếu phát hiện giá trị thiếu hoặc sai cấu trúc ngoài dự kiến, dừng và kiểm tra nguồn thay vì tự điền. Mô tả biến liên tục bằng trung bình, SD, trung vị, tứ phân vị và khoảng giá trị; biến phân loại bằng tần số và tỷ lệ. Khảo sát histogram, boxplot và tương quan Pearson ở mức mô tả.

Sau làm sạch, 96.146 quan sát được chia phân tầng 70:15:15 (seed 42): train 67.302; validation 14.422; test 14.422. Chỉ fit `StandardScaler` cho bốn biến liên tục và `OneHotEncoder(handle_unknown="ignore")` cho hai biến danh nghĩa trên train; giữ nguyên hai biến nhị phân. Áp dụng cùng phép biến đổi cho validation và test. Có 15 đặc trưng sau mã hóa.

## 3. Phương pháp và giả định
- Logistic gốc: `LogisticRegression`, phạt L2, `C=1`, `solver="lbfgs"`, `max_iter=1000`, `tol=0.0001`, `random_state=42`, `class_weight=None`.
- Logistic cân trọng số (CW): cùng cấu hình, thay `class_weight="balanced"`; không tạo mẫu mới hay loại mẫu huấn luyện.
- Đối chiếu thăm dò bốn cấu hình trên validation tại ngưỡng 0,50: logistic gốc, logistic CW, Random Forest gốc và Random Forest CW. Random Forest sử dụng `n_estimators=200`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1`, `random_state=42`, `n_jobs=-1`; hai cấu hình khác nhau ở `class_weight=None` và `class_weight="balanced"`. Cả bốn dùng cùng tập train và tiền xử lý. Không đưa kết quả RF vào bảng test chính.
- Đối chứng xác suất hằng bằng tỷ lệ dương tính train và đối chứng luôn dự đoán nhãn 0.
- Hồi quy logistic suy diễn riêng: `statsmodels.formula.api.logit`, không phạt, trên train; chuẩn hóa bốn biến liên tục, mã hóa biến giả, nhóm tham chiếu Female và No Info. OR = exp(beta); KTC 95% và p-value từ mô hình. OR liên tục tương ứng tăng 1 SD, không phải tăng 1 đơn vị gốc.

Giả định: quan sát độc lập, kết cục nhị phân, quan hệ tuyến tính trên thang logit đối với biến liên tục, không đa cộng tuyến hoàn hảo và không phân tách hoàn toàn đối với suy diễn thông thường. Không yêu cầu biến dự báo có phân phối chuẩn. Do thiếu thông tin định danh và tuyển mẫu, chưa xác nhận hoàn toàn tính độc lập; chưa kiểm tra đầy đủ dạng hàm và đa cộng tuyến. Cảnh báo quasi-separation khiến kết quả OR chỉ có giá trị khám phá.

## 4. Thiết kế đối chiếu và chọn ngưỡng
1. Thay ngưỡng của logistic gốc, giữ nguyên mô hình và test đầy đủ: 0,50; ngưỡng tối đa F1; ngưỡng cao nhất đạt Recall >= 80% trên validation.
2. So sánh logistic gốc và CW tại cùng ngưỡng 0,50 trên test đầy đủ, giữ cách chia và tiền xử lý.
3. So sánh test đầy đủ (13.150 âm, 1.272 dương) với tập con cân bằng 1:1 (giữ 1.272 dương, lấy ngẫu nhiên không hoàn lại 1.272 âm, seed 42). Không huấn luyện lại; tập con phụ thuộc test đầy đủ.

Quét ngưỡng 0,01–0,99, bước 0,01 trên validation; nếu đồng hạng F1 chọn ngưỡng lớn nhất. Kết quả chọn là 0,49 và 0,14. Giữ cố định trước khi đánh giá test. Mức Recall 80% là kịch bản khảo sát, chưa được xác lập là yêu cầu lâm sàng.

## 5. Chỉ số, độ bất định và suy diễn
Báo cáo Accuracy, Precision (PPV), Recall, Specificity, F1, Balanced Accuracy, NPV và TN/FP/FN/TP; ROC-AUC và Average Precision (AP, không đồng nhất với diện tích hình thang PR-AUC). Brier score, Log Loss và biểu đồ hiệu chuẩn 10 khoảng xác suất bằng nhau (`strategy="uniform"`) trên test đầy đủ. Đối chiếu chỉ số xác suất trên tập cân bằng theo tỷ lệ lớp tương ứng.

KTC percentile 95% bằng bootstrap phân tầng 500 lần, seed 42, giữ cỡ mẫu từng lớp, mô hình và ngưỡng cố định. Bản phân tích ban đầu có KTC cho Precision, Recall, F1 của logistic gốc; phân tích bổ sung trong tài liệu 06 mở rộng KTC cho các chỉ số chính và các cấu hình. KTC chưa bao gồm bất định do chia tập, huấn luyện và chọn ngưỡng. Chênh lệch giữa các cấu hình được mô tả, chưa kiểm định ghép cặp.

## 6. Cỡ mẫu và lực kiểm định
Cỡ mẫu thực tế do nguồn dữ liệu thứ cấp quyết định; không có tính toán power tiên nghiệm được ghi nhận. Mức ý nghĩa tham chiếu alpha = 0,05 (hai phía đối với OR); power mục tiêu 0,80 cho thiết kế nghiên cứu tiếp theo. Chưa định trước cỡ ảnh hưởng cho các đối chiếu chính, không dùng power hồi cứu để khẳng định nghiên cứu đủ lực.

Ví dụ lập kế hoạch cho một nghiên cứu độc lập trong tương lai: kiểm định nhị thức một phía H0: Recall <= 0,80 so với H1: Recall > 0,80, kỳ vọng Recall = 0,85 (chênh lệch 5 điểm phần trăm), alpha = 0,05 và power >= 0,80. Tính bằng phân phối nhị thức chính xác cho thấy cần ít nhất 365 mẫu dương tính; vùng bác bỏ từ 305 phát hiện đúng, alpha thực tế 0,04845 và power 0,80178. Đây là ví dụ bổ sung sau phân tích, không phải tiêu chí tuyển mẫu hoặc kiểm định đã thực hiện trong nghiên cứu hiện tại.

## 7. Phân tích độ nhạy và phương án thay thế
Đã thực hiện: thay ngưỡng, cân trọng số và thay thành phần tập kiểm tra; so sánh kết quả có điều kiện, không diễn giải như cải thiện đồng thời mọi chỉ số.

Chưa thực hiện: kiểm định ngoài, kiểm định chéo hoặc lặp chia tập; đánh giá trước/sau loại dòng trùng; khảo sát dạng phi tuyến logit; xử lý quasi-separation bằng phương pháp thích hợp như Firth; loại riêng hai xét nghiệm HbA1c và glucose để khảo sát giá trị gia tăng; chọn ngưỡng hai mô hình theo cùng tiêu chí và so sánh ghép cặp. Các hướng này không được trình bày như kết quả đã có.

Bằng chứng: [Notebook phân tích](../notebooks/PPTK_Diabetes.ipynb), mục 2–12; [Đánh giá mô hình](06_MODEL_EVALUATION_TEMPLATE.md).
