# Báo cáo cuối

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm 15:** Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh.

## Tóm tắt

Nghiên cứu khảo sát ảnh hưởng của ngưỡng quyết định, trọng số lớp và thành phần tập kiểm tra đối với hồi quy logistic phân loại nhãn đái tháo đường. Sau loại 3.854 dòng trùng, dữ liệu còn 96.146 quan sát (8,82% dương tính), chia phân tầng 70:15:15. Mô hình gốc đạt ROC-AUC 0,9636; tại ngưỡng 0,50, Accuracy 96,09% nhưng Recall chỉ 66,04%. Hạ ngưỡng xuống 0,14 nâng Recall lên 83,18% (KTC 95%: 80,93–85,06%), Precision giảm còn 52,35%. Cân trọng số tại ngưỡng 0,50 tăng Recall lên 88,60% nhưng giảm chất lượng xác suất. Tập kiểm tra cân bằng 1:1 làm Precision tăng mà Recall không đổi. Kết quả chưa xác lập khả năng dự báo ca bệnh mới hoặc lợi ích lâm sàng.

## Đặt vấn đề

Đái tháo đường có thể gây nhiều biến chứng. Theo IDF, năm 2024 ước tính có 589 triệu người trưởng thành 20–79 tuổi mắc bệnh trên thế giới; tại Việt Nam khoảng 2,5 triệu người, 37,8% chưa được chẩn đoán [7, 8]. Trong dữ liệu mất cân bằng, Accuracy cao chưa bảo đảm phát hiện tốt lớp thiểu số. Hồi quy logistic cho phép khảo sát xác suất và liên hệ giữa biến đầu vào với nhãn bệnh [1, 2].

Các nghiên cứu trước đã sử dụng hồi quy logistic, thuật toán học máy và kỹ thuật xử lý mất cân bằng để phân loại đái tháo đường [1, 2, 4]. Tuy nhiên, thay đổi trọng số huấn luyện có thể ảnh hưởng đến hiệu chuẩn xác suất, và kết quả trên các tập đánh giá khác nhau không thể so sánh trực tiếp chỉ qua Accuracy [3, 5].

Mục tiêu: tách biệt ảnh hưởng của ba yếu tố đối với Recall, Precision, khả năng phân biệt và chất lượng xác suất; không khẳng định logistic vượt trội mọi thuật toán.

## Phương pháp

### Thiết kế và dữ liệu

Nghiên cứu phân tích thứ cấp dữ liệu công khai dạng bảng từ Diabetes Prediction Dataset trên Kaggle [6]. Tám biến đầu vào gồm gender, age, hypertension, heart_disease, smoking_history, bmi, HbA1c_level và blood_glucose_level. Biến kết cục diabetes có hai giá trị 0 và 1. Không có thông tin thời điểm khởi phát hoặc phân biệt type bệnh trong nhãn sử dụng. Dữ liệu sau loại trùng có 87.664 mẫu âm tính và 8.482 mẫu dương tính. Giá trị `No Info` của smoking_history được giữ như một mức phân loại, không đồng nghĩa thông tin hút thuốc đầy đủ.

Dữ liệu được chia phân tầng với random_state = 42: huấn luyện 67.302, xác thực 14.422 và kiểm tra 14.422 quan sát. Tập kiểm tra đầy đủ gồm 13.150 mẫu âm tính và 1.272 mẫu dương tính. Tập con cân bằng giữ toàn bộ 1.272 mẫu dương tính và lấy ngẫu nhiên không hoàn lại 1.272 mẫu âm tính từ test đầy đủ (seed 42); hai tập kiểm tra vì vậy không độc lập.

### Tiền xử lý và mô hình

Bốn biến liên tục được chuẩn hóa bằng StandardScaler, hai biến nhị phân giữ nguyên và hai biến danh nghĩa được mã hóa One-Hot. Bộ mã hóa và chuẩn hóa chỉ được khớp trên tập huấn luyện rồi áp dụng cho validation và test. Mô hình LogisticRegression có phạt L2, C = 1, solver = lbfgs, max_iter = 1.000, tol = 0,0001, random_state = 42. Hai cấu hình khác nhau ở class_weight: None và balanced; không tái lấy mẫu tập huấn luyện. Mốc xác suất hằng được đặt bằng tỷ lệ dương tính training. Đối chiếu thêm trên validation tại ngưỡng 0,50 gồm Random Forest gốc và Random Forest cân trọng số (200 cây, max_depth=None, min_samples_split=2, min_samples_leaf=1, random_state=42, n_jobs=-1), dùng cùng dữ liệu huấn luyện và tiền xử lý. Random Forest không được sử dụng thay cho đánh giá test của logistic.

Ba phép đối chiếu:

| Yếu tố khảo sát | Thiết kế đối chiếu |
|---|---|
| Ngưỡng quyết định | Giữ mô hình gốc và test đầy đủ; so sánh t = 0,50; 0,49; 0,14. |
| Trọng số lớp | Giữ cách chia tập, tiền xử lý và ngưỡng 0,50; thay đổi class_weight. |
| Thành phần tập kiểm tra | Giữ mô hình và ngưỡng; so sánh test đầy đủ với tập con cân bằng 1:1. |

Quét 99 ngưỡng từ 0,01 đến 0,99 trên validation của mô hình gốc: chọn ngưỡng tối đa F1 và ngưỡng cao nhất thỏa Recall ≥ 80%. Ngưỡng được cố định trước khi đánh giá trên test. Mức Recall 80% là tiêu chí khảo sát, không phải chuẩn lâm sàng đã xác nhận.

### Phân tích thống kê và đánh giá

Báo cáo Accuracy, Precision, Recall, Specificity, F1, Balanced Accuracy (BA), ma trận nhầm lẫn, ROC-AUC và AP. AP được phân biệt với diện tích hình thang dưới đường Precision–Recall. Chất lượng xác suất được đánh giá bằng Brier score, Log Loss và biểu đồ hiệu chuẩn với 10 khoảng xác suất bằng nhau.

KTC percentile 95% cho Precision, Recall và F1 của mô hình gốc trên test đầy đủ được ước lượng bằng bootstrap phân tầng 500 lần, seed 42, lấy mẫu có hoàn lại trong từng lớp; giữ cố định mô hình, ngưỡng và số mẫu mỗi lớp. Phân tích OR khám phá sử dụng hồi quy logistic không phạt bằng statsmodels trên tập huấn luyện; OR của biến liên tục ứng với mức tăng một độ lệch chuẩn (SD) trên training khi giữ các biến khác cố định. Nhóm tham chiếu của gender là Female, smoking_history là No Info. Không thực hiện kiểm định chênh lệch ghép cặp giữa các ngưỡng. Không có bằng chứng về tính cỡ mẫu tiên nghiệm hoặc phê duyệt SAP trước phân tích; các tài liệu kế hoạch được hoàn thiện hồi cứu.

## Kết quả

### Đối chiếu bốn cấu hình trên validation

| Mô hình (ngưỡng 0,50) | Accuracy (%) | Precision (%) | Recall (%) | F1 (%) | Specificity (%) | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 95,62 | 85,89 | 60,25 | 70,82 | 99,04 | 0,9557 | 0,7969 |
| Logistic Regression Balanced | 88,02 | 41,52 | 87,51 | 56,32 | 88,07 | 0,9559 | 0,7972 |
| Random Forest | 96,70 | 94,23 | 66,69 | 78,10 | 99,60 | 0,9546 | 0,8418 |
| Random Forest Balanced | 96,68 | 93,53 | 67,01 | 78,08 | 99,55 | 0,9579 | 0,8441 |

Tái thực thi phần đối chiếu trong notebook trên CSV gốc (Python 3.13.5, scikit-learn 1.8.0) xác nhận Random Forest gốc có TN = 13.097, FP = 52, FN = 424, TP = 849. Logistic được giữ làm mô hình chính vì mục tiêu nghiên cứu và diễn giải OR. Đây là kết quả validation, không phải test.

### Lựa chọn ngưỡng trên validation

| Ngưỡng | Precision (%) | Recall (%) | F1 (%) | Specificity (%) |
|---|---:|---:|---:|---:|
| 0,50 | 85,89 | 60,25 | 70,82 | 99,04 |
| 0,49 (F1 tối đa) | 85,59 | 60,64 | 70,99 | 99,01 |
| 0,14 (Recall ≥ 80%) | 50,76 | 80,83 | 62,36 | 92,41 |

### Hiệu năng tại ngưỡng cố định

| Tập kiểm tra | Cấu hình | Accuracy (%) | Precision (%) | Recall (%) | F1 (%) | Specificity (%) | BA (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| Đầy đủ | Gốc 0,50 | 96,09 | 86,42 | 66,04 | 74,87 | 99,00 | 82,52 |
| Đầy đủ | Gốc 0,49 | 96,04 | 85,51 | 66,35 | 74,72 | 98,91 | 82,63 |
| Đầy đủ | Gốc 0,14 | 91,84 | 52,35 | 83,18 | 64,26 | 92,68 | 87,93 |
| Đầy đủ | Cân trọng số 0,50 | 88,74 | 43,25 | 88,60 | 58,12 | 88,75 | 88,68 |
| Cân bằng | Gốc 0,50 | 82,47 | 98,36 | 66,04 | 79,02 | 98,90 | 82,47 |
| Cân bằng | Gốc 0,49 | 82,63 | 98,37 | 66,35 | 79,25 | 98,90 | 82,63 |
| Cân bằng | Gốc 0,14 | 88,17 | 92,40 | 83,18 | 87,55 | 93,16 | 88,17 |
| Cân bằng | Cân trọng số 0,50 | 89,15 | 89,59 | 88,60 | 89,09 | 89,70 | 89,15 |

Hạ ngưỡng từ 0,50 xuống 0,14 tăng Recall 17,14 điểm phần trăm, giảm Precision 34,07 điểm phần trăm. Trên test đầy đủ, FN giảm 218 (432 xuống 214) và FP tăng 831 (132 lên 963). Đây là thay đổi số trường hợp phân loại sai, không phải số bệnh nhân được cứu sống. Ngưỡng tối đa F1 trên validation (0,49) không vượt F1 của 0,50 trên test.

### Khả năng phân biệt và chất lượng xác suất

| Tập kiểm tra | Mô hình | ROC-AUC | AP | Brier score | Log Loss |
|---|---|---:|---:|---:|---:|
| Đầy đủ | Logistic gốc | 0,9636 | 0,8328 | 0,0312 | 0,1120 |
| Đầy đủ | Cân trọng số | 0,9639 | 0,8319 | 0,0784 | 0,2469 |
| Đầy đủ | Xác suất hằng | 0,5000 | 0,0882 | 0,0804 | 0,2984 |
| Cân bằng | Logistic gốc | 0,9647 | 0,9672 | 0,1307 | 0,4258 |
| Cân bằng | Cân trọng số | 0,9649 | 0,9672 | 0,0757 | 0,2383 |

Trên test đầy đủ, hai mô hình có ROC-AUC gần nhau về mặt mô tả, nhưng Brier score và Log Loss của mô hình cân trọng số cao hơn. Đọc các chỉ số cùng đường cong hiệu chuẩn và tỷ lệ lớp; không suy ra ưu thế lâm sàng từ tập cân bằng.

### Độ bất định và cỡ ảnh hưởng

| Ngưỡng mô hình gốc | KTC 95% Precision (%) | KTC 95% Recall (%) | KTC 95% F1 (%) |
|---|---|---|---|
| 0,50 | 84,60–88,60 | 63,36–68,79 | 72,96–76,87 |
| 0,49 | 83,56–87,56 | 63,48–68,87 | 72,49–76,72 |
| 0,14 | 50,64–54,20 | 80,93–85,06 | 62,45–65,92 |

KTC phản ánh biến thiên lấy mẫu test với mô hình và ngưỡng cố định, không bao gồm bất định do huấn luyện lại hoặc chọn ngưỡng. Chưa kiểm định chênh lệch F1 giữa 0,49 và 0,50.

### Phân tích OR khám phá

| Biến/so sánh | OR hiệu chỉnh | KTC 95% |
|---|---:|---|
| Nam so với nữ | 1,3706 | 1,2587–1,4924 |
| Tuổi (+1 SD) | 2,8981 | 2,7297–3,0770 |
| Tăng huyết áp (có so với không) | 2,0866 | 1,8686–2,3301 |
| Bệnh tim (có so với không) | 2,1692 | 1,8822–2,5000 |
| BMI (+1 SD) | 1,7924 | 1,7209–1,8668 |
| HbA1c (+1 SD) | 12,3292 | 11,2663–13,4924 |
| Đường huyết (+1 SD) | 3,9552 | 3,7747–4,1444 |

Mô hình statsmodels báo hội tụ nhưng có cảnh báo quasi-separation (khoảng 14% quan sát có thể được dự đoán hoàn toàn). Bảy OR trong bảng có p < 0,001 theo ước lượng mô hình; cần thận trọng với p-value và KTC vì cảnh báo phân tách. OR và KTC vì vậy chỉ mang tính khám phá; không biểu thị tỷ số xác suất, quan hệ nhân quả hoặc giá trị gia tăng của một biến so với xét nghiệm.

## Bàn luận

### Diễn giải và đối chiếu nghiên cứu trước

Mô hình luôn dự đoán âm tính đạt Accuracy 91,18% nhưng Recall bằng 0. Hạ ngưỡng giảm bỏ sót nhưng tăng cảnh báo sai. Cân trọng số tại 0,50 nâng Recall, giảm Precision và chất lượng xác suất; chưa thể xếp hạng hai chiến lược sau tối ưu ngưỡng cùng tiêu chí [3, 5].

Tập cân bằng làm Precision tại 0,14 tăng từ 52,35% lên 92,40%, nhưng TP = 1.058, FN = 214 và Recall = 83,18% không đổi do giữ toàn bộ mẫu dương. Specificity và ROC-AUC vẫn có thể dao động do lấy mẫu âm tính. Tập đầy đủ cũng chưa được xác nhận đại diện lâm sàng.

Các công trình sử dụng mô hình và phương pháp cân bằng khác cung cấp bối cảnh so sánh. Shao và cộng sự [4] kết hợp SMOTE, RUS và tối ưu LightGBM; các mức tăng Accuracy 97,07% lên 97,11% và Precision 97,17% lên 98,99% là so sánh trước và sau tối ưu siêu tham số. Theo Bảng 6 của Netayawijit và cộng sự [9], Random Forest đạt Recall 99,00% và ROC-AUC 0,998 trong kiểm định chéo phân tầng 5 phần trên 1.500 quan sát. Shetty và cộng sự [10] báo cáo Logistic Regression với SMOTE đạt Recall 87,30% và ROC-AUC khoảng 0,96 trên test 20%; logistic CW của nhóm đạt Recall 88,60%, cao hơn 1,30 điểm phần trăm về mặt mô tả. Không xem đây là đối chiếu trên cùng dữ liệu kiểm tra. Khác biệt về tiền xử lý, chia tập và mục tiêu đánh giá không cho phép khẳng định mô hình của nhóm tốt hơn hoặc kém hơn chỉ từ Accuracy. Đóng góp của nghiên cứu là tách riêng ba yếu tố khảo sát trong cùng quy trình đối chiếu.

### Giới hạn, đạo đức và rủi ro

Nghiên cứu dùng một nguồn dữ liệu, một lần chia tập, chưa kiểm định ngoài. Nguồn tuyển mẫu, quy trình xác lập nhãn, đơn vị và điều kiện đo HbA1c/đường huyết chưa được xác minh độc lập. Hai xét nghiệm có thể liên quan trực tiếp đến cách xác lập nhãn. Chưa khảo sát độ nhạy với loại dòng trùng hay đánh giá công bằng đầy đủ; nhóm gender = Other chỉ có 18 quan sát. Giấy phép và quyền phân phối lại cần xác nhận. Không suy ra dữ liệu đã ẩn danh chỉ vì không có cột định danh trực tiếp.

Âm tính giả có thể khiến trường hợp cần đánh giá thêm bị bỏ qua; dương tính giả có thể làm tăng xét nghiệm, chi phí và lo lắng. Nghiên cứu chưa xác định lợi ích ròng, chi phí sai sót hay ngưỡng triển khai lâm sàng. Mô hình chỉ là sản phẩm nghiên cứu học phần, không thay thế bác sĩ hoặc xét nghiệm chẩn đoán.

### Kết luận và hướng phát triển

Cần báo cáo ngưỡng, thành phần lớp, ma trận nhầm lẫn, chỉ số phân biệt và chất lượng xác suất. Hướng phát triển: tối ưu ngưỡng cho hai mô hình theo cùng tiêu chí, khảo sát loại hai biến xét nghiệm, lặp chia tập, kiểm định ngoài, đánh giá công bằng và hiệu chuẩn hậu kỳ. Chưa kết luận tính khả dụng lâm sàng.

**Tái lập và minh bạch:** Mã tại `notebooks/PPTK_Diabetes.ipynb`, script tại `data/scripts/`, siêu dữ liệu tại `data/`. Sổ tuyên bố tại `claims/claim_register.csv`; khai báo AI và Prompt Log tại `docs/` và `prompts/`. Cần review, xác minh trích dẫn và kiểm tra M4 trước phát hành.

## Tài liệu tham khảo

[1] R. D. Joshi and C. K. Dhakal, “Predicting type 2 diabetes using logistic regression and machine learning approaches,” International Journal of Environmental Research and Public Health, 18(14), 7346, 2021. DOI: 10.3390/ijerph18147346.

[2] S. Sadeghi, D. Khalili, A. Ramezankhani, M. A. Mansournia, and M. Parsaeian, “Diabetes mellitus risk prediction in the presence of class imbalance using flexible machine learning methods,” BMC Medical Informatics and Decision Making, 22, 36, 2022. DOI: 10.1186/s12911-022-01775-z.

[3] R. van den Goorbergh, M. van Smeden, D. Timmerman, and B. Van Calster, “The harm of class imbalance corrections for risk prediction models: illustration and simulation using logistic regression,” Journal of the American Medical Informatics Association, 29(9), 1525–1534, 2022. DOI: 10.1093/jamia/ocac093.

[4] H. Shao, X. Liu, D. Zong, and Q. Song, “Optimization of diabetes prediction methods based on combinatorial balancing algorithm,” Nutrition & Diabetes, 14, 63, 2024. DOI: 10.1038/s41387-024-00324-z.

[5] B. Van Calster, D. J. McLernon, M. van Smeden, L. Wynants, and E. W. Steyerberg, “Calibration: the Achilles heel of predictive analytics,” BMC Medicine, 17, 230, 2019. DOI: 10.1186/s12916-019-1466-7.

[6] Mustafa, “Diabetes prediction dataset,” Kaggle. https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset.

[7] I. Genitsaridi et al., “11th edition of the IDF Diabetes Atlas: global, regional, and national diabetes prevalence estimates for 2024 and projections for 2050,” The Lancet Diabetes & Endocrinology, vol. 14, no. 2, pp. 149–156, Feb. 2026, doi: 10.1016/S2213-8587(25)00299-2.

[8] International Diabetes Federation, IDF Diabetes Atlas, 11th ed. Brussels, Belgium: International Diabetes Federation, 2025. [Online]. Available: https://diabetesatlas.org/data-by-location/country/viet-nam/

[9] P. Netayawijit, W. Chansanam, and K. Sorn-In, “Interpretable Machine Learning Framework for Diabetes Prediction: Integrating SMOTE Balancing with SHAP Explainability for Clinical Decision Support,” Healthcare, vol. 13, no. 20, art. no. 2588, 2025, doi: 10.3390/healthcare13202588.

[10] R. Shetty et al., “Early prediction of diabetes using a reduced and interpretable feature set with a scalable machine learning framework,” Discover Artificial Intelligence, vol. 6, art. no. 400, 2026, doi: 10.1007/s44163-026-01152-z.

*Danh mục tham khảo trích chọn từ paper Final đã chỉnh sửa; cần xác minh thủ công từng nguồn trong quá trình review trước nộp. KTC bổ sung ngoài paper được lưu riêng tại biểu mẫu 06; không đồng nhất với kết quả bootstrap ban đầu.*
