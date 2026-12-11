# Sổ Đăng ký Tuyên bố Khoa học (Claim Register)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  
**Nguyên tắc:** Mọi kết luận khoa học nêu trong báo cáo, slide và poster đều gắn với bằng chứng định lượng cụ thể trích xuất từ `notebooks/PPTK_Diabetes.ipynb` (với `random_state = 42`).

---

## Bảng Tổng hợp Các Tuyên bố Chính & Bằng chứng Kiểm chứng

| Mã | Tuyên bố khoa học (Claim) | Bằng chứng định lượng (Evidence) | Vị trí kiểm chứng | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **C01** | Bộ dữ liệu gốc có tỷ lệ trùng lặp đáng kể và mất cân bằng lớp rõ rệt ở mức `8,82%` dương tính. | Trong `100.000` dòng gốc có `3.854` dòng trùng lặp hoàn toàn. Sau làm sạch còn `96.146` mẫu (`87.664` âm tính `0` và `8.482` dương tính `1`, tỷ lệ `8,82%`). | `notebooks/PPTK_Diabetes.ipynb` (Phần 1 – Làm sạch dữ liệu) | Đã xác minh |
| **C02** | Dịch chuyển ngưỡng phân loại từ `0,50` xuống `0,14` trên mô hình hồi quy logistic cơ sở làm tăng mạnh độ nhạy phát hiện bệnh mà không đổi năng lực phân tách tổng thể. | Trên tập kiểm tra đầy đủ (`n = 14.422`), Recall tăng từ `0,6234` (`t=0,50`) lên `0,8286` (`t=0,14`), cứu thêm `261` ca dương tính (FN giảm từ `479` xuống `218`), trong khi Precision giảm từ `0,8589` xuống `0,4905` và ROC-AUC giữ nguyên `0,9615`. | `notebooks/PPTK_Diabetes.ipynb` (Phần 4 – Đánh giá ngưỡng) | Đã xác minh |
| **C03** | Cân trọng số lớp (`class_weight="balanced"`) không cải thiện khả năng phân biệt thứ hạng nhưng làm giảm nghiêm trọng độ hiệu chuẩn xác suất. | So với mô hình cơ sở, cấu hình `balanced` giữ `ROC-AUC = 0,9616` (so với `0,9615`) và `PR-AUC = 0,8137` (so với `0,8138`), nhưng làm **Brier score tăng hơn gấp đôi** (`0,0358` → `0,0849`) và **Log Loss tăng** (`0,1152` → `0,2612`) tại `t = 0,50`. | `notebooks/PPTK_Diabetes.ipynb` (Phần 5 – Hiệu chuẩn xác suất) | Đã xác minh |
| **C04** | Đánh giá trên tập con kiểm tra cân bằng `1:1` làm tăng giả tạo chỉ số Precision và PR-AUC so với phân bố quần thể thực. | Khi đánh giá cùng dự đoán của mô hình cơ sở (`t = 0,50`) trên tập cân bằng `1:1` (`n = 2.544`, `50%` dương tính), ROC-AUC (`0,9618`) và Recall (`0,6234`) gần như bất biến, nhưng Precision tăng giả tạo từ `0,8589` lên `0,9851` và PR-AUC tăng từ `0,8138` lên `0,9622`. | `notebooks/PPTK_Diabetes.ipynb` (Phần 6 – So sánh tập kiểm tra) | Đã xác minh |
| **C05** | `HbA1c_level`, `blood_glucose_level`, tuổi, BMI và bệnh nền tim mạch – tăng huyết áp có liên quan có ý nghĩa thống kê với nhãn đái tháo đường. | Phân tích `statsmodels.Logit` trên tập huấn luyện (`n = 67.302`) ghi nhận tất cả các biến trên đều có $p < 0,001$ với Adjusted OR $> 1$ (như `HbA1c_level`: $\text{OR} = 2,33$; `hypertension`: $\text{OR} = 2,13$; `heart_disease`: $\text{OR} = 2,05$). | `notebooks/PPTK_Diabetes.ipynb` (Phần 7 – Suy diễn Odds Ratio) | Đã xác minh |
