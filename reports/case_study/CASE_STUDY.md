# Case study: Đánh giá hồi quy Logistic trên dữ liệu đái tháo đường mất cân bằng

## Bối cảnh

Trong phân tích dữ liệu y sinh, mô hình có Accuracy cao chưa chắc có khả năng phát hiện tốt các trường hợp dương tính, đặc biệt khi dữ liệu mất cân bằng lớp.

Nghiên cứu tình huống này sử dụng kết quả thực nghiệm của Nhóm 15 để minh họa ảnh hưởng của ngưỡng phân loại, trọng số lớp và thành phần tập kiểm tra đến hiệu năng của mô hình hồi quy Logistic.

## Câu hỏi

1. Tại sao mô hình có Accuracy trên 96% nhưng vẫn bỏ sót nhiều trường hợp dương tính?
2. Việc giảm ngưỡng phân loại từ 0,50 xuống 0,14 ảnh hưởng như thế nào đến Precision và Recall?
3. Cân trọng số lớp có cải thiện đồng thời khả năng phân loại và chất lượng xác suất hay không?
4. Tại sao Precision tăng khi sử dụng tập kiểm tra cân bằng nhưng Recall không thay đổi?

## Dữ liệu và giấy phép

- Nguồn: Diabetes Prediction Dataset – Mustafa, Kaggle.
- URL: https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset
- Dữ liệu ban đầu: 100.000 quan sát, 9 thuộc tính.
- Dữ liệu sau làm sạch: 96.146 quan sát.
- Tỷ lệ dương tính sau làm sạch: 8,82%.
- Giấy phép: tham chiếu điều khoản của bộ dữ liệu gốc trên Kaggle; chưa xác minh độc lập quyền phân phối lại.
- Dữ liệu được tải thông qua script, không phân phối lại dữ liệu thô trong phiên bản hiện hành của kho mã nguồn.
- Mục đích sử dụng: nghiên cứu và giáo dục, không sử dụng để chẩn đoán lâm sàng.

## Phân tích theo quy trình ICI

### Identify (nhận diện)

- Thiết kế nghiên cứu: phân tích thứ cấp trên dữ liệu dạng bảng.
- Biến kết cục: diabetes, nhận giá trị 0 hoặc 1.
- Biến đầu vào: 8 thuộc tính nhân khẩu học, tiền sử bệnh lý và chỉ số sức khỏe.
- Phương pháp chính: hồi quy Logistic.
- Vấn đề thống kê: mất cân bằng lớp, lựa chọn ngưỡng, hiệu chuẩn xác suất và độ bất định của các chỉ số đánh giá.
- Chia dữ liệu phân tầng theo tỷ lệ 70:15:15, random_state=42.

### Compute (tính toán)

Notebook thực hành:
`notebooks/PPTK_Diabetes.ipynb`

Thực hiện tuần tự các lệnh từ thư mục gốc của dự án:

1. `python run.py setup`
2. `python run.py data`
3. `python run.py analysis`

Kết quả tham chiếu trên tập kiểm tra đầy đủ:

| Cấu hình | Accuracy (%) | Precision (%) | Recall (%) | F1-score (%) |
|---|---:|---:|---:|---:|
| Logistic, t=0,50 | 96,09 | 86,42 | 66,04 | 74,87 |
| Logistic, t=0,49 | 96,04 | 85,51 | 66,35 | 74,72 |
| Logistic, t=0,14 | 91,84 | 52,35 | 83,18 | 64,26 |
| Logistic Balanced, t=0,50 | 88,74 | 43,25 | 88,60 | 58,12 |

Sinh viên đối chiếu các chỉ số với ma trận nhầm lẫn, đường ROC, Precision–Recall và biểu đồ hiệu chuẩn.

### Interpret (diễn giải)

Khi giảm ngưỡng từ 0,50 xuống 0,14:

- Recall tăng 17,14 điểm phần trăm.
- Số âm tính giả giảm từ 432 xuống 214.
- Số dương tính giả tăng từ 132 lên 963.
- Khoảng tin cậy Bootstrap 95% của Recall tại ngưỡng 0,14 là 80,93–85,06%.

Cân trọng số lớp làm tăng Recall lên 88,60% tại ngưỡng 0,50, nhưng Brier score tăng từ 0,0312 lên 0,0784 trên tập kiểm tra đầy đủ.

Khi sử dụng tập kiểm tra cân bằng 1:1, Precision tại ngưỡng 0,14 tăng từ 52,35% lên 92,40%, trong khi Recall vẫn là 83,18% do toàn bộ mẫu dương tính được giữ nguyên.

Các kết quả cho thấy sự cần thiết của việc đánh giá đồng thời khả năng phân biệt, hiệu năng tại ngưỡng quyết định và chất lượng xác suất.

## Câu hỏi thảo luận

1. Tại sao Accuracy không đủ để đánh giá mô hình trên dữ liệu mất cân bằng?
2. Tính Precision và Recall từ ma trận nhầm lẫn của mô hình tại ngưỡng 0,50.
3. Phân tích sự đánh đổi giữa âm tính giả và dương tính giả khi hạ ngưỡng xuống 0,14.
4. Tại sao việc cân bằng tập kiểm tra không đồng nghĩa với cải thiện mô hình?
5. Khoảng tin cậy 95% của Recall có ý nghĩa gì?

## Câu hỏi gợi mở để tự tìm hiểu

1. Kết quả sẽ thay đổi như thế nào nếu sử dụng ngưỡng Recall mục tiêu 90%?
2. Có thể cải thiện hiệu chuẩn của mô hình cân trọng số bằng Platt Scaling hoặc Isotonic Regression hay không?
3. Hiệu năng mô hình thay đổi ra sao nếu loại bỏ HbA1c và đường huyết khỏi tập biến đầu vào?
4. Cần thực hiện những bước kiểm định nào trước khi ứng dụng mô hình trong thực tế lâm sàng?

## Giới hạn

- Chỉ sử dụng một bộ dữ liệu công khai.
- Chưa thực hiện kiểm định ngoài.
- Chưa đánh giá đầy đủ tính công bằng giữa các nhóm dân số.
- Nguồn gốc tuyển mẫu và quy trình xác lập nhãn chưa được mô tả đầy đủ.
- Khoảng tin cậy Bootstrap chưa bao gồm bất định do huấn luyện lại hoặc thay đổi cách chia tập.
- Mô hình chỉ phân loại nhãn có sẵn, không dự báo thời điểm phát bệnh trong tương lai.
- Nghiên cứu tình huống chỉ phục vụ mục đích giáo dục, không thay thế quyết định của bác sĩ.
