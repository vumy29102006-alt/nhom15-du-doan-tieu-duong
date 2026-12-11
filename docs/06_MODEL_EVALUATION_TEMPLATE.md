# 06. Đánh giá & So sánh Hiệu năng Mô hình (Model Evaluation)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Kết quả Lựa chọn Ngưỡng trên Tập Xác thực (`n = 14.422`)
Quét `99` ngưỡng từ `0,01` đến `0,99` cho mô hình `LogisticRegression` cơ sở (`class_weight=None`):
* **Ngưỡng mặc định (`t = 0,50`):** Độ nhạy còn hạn chế, bỏ sót nhiều ca dương tính.
* **Ngưỡng tối đa hóa F1-score (`t = 0,49`):** Cân bằng giữa Precision và Recall.
* **Ngưỡng ưu tiên sàng lọc (`t = 0,14`):** Ngưỡng cao nhất giữ được `Recall >= 80%` trên tập Xác thực.

## 2. So sánh Hiệu năng trên Tập Kiểm tra Đầy đủ (`n = 14.422`, tỷ lệ dương tính `8,82%`)

| Cấu hình mô hình | Ngưỡng ($t$) | ROC-AUC | PR-AUC | Precision | Recall | Specificity | F1-score | Brier Score | Log Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Logistic cơ sở (`None`)** | `0,50` | `0,9615` | `0,8138` | `0,8589` | `0,6234` | `0,9901` | `0,7225` | `0,0358` | `0,1152` |
| **Logistic cơ sở (`None`)** | `0,49` | `0,9615` | `0,8138` | `0,8518` | `0,6289` | `0,9894` | `0,7236` | `0,0358` | `0,1152` |
| **Logistic cơ sở (`None`)** | `0,14` | `0,9615` | `0,8138` | `0,4905` | `0,8286` | `0,9167` | `0,6162` | `0,0358` | `0,1152` |
| **Logistic cân trọng số (`balanced`)** | `0,50` | `0,9616` | `0,8137` | `0,4329` | `0,8797` | `0,8886` | `0,5803` | `0,0849` | `0,2612` |
| **Random Forest (Tham chiếu)** | `0,50` | `0,9639` | `0,8581` | `0,9389` | `0,6879` | `0,9957` | `0,7940` | `0,0314` | `0,1296` |

## 3. Phân tích Chuyên sâu Ba Yếu tố Khảo sát

1. **Tác động của dịch chuyển ngưỡng quyết định (trên mô hình cơ sở):**
   * Khi hạ ngưỡng từ `0,50` xuống `0,14`, **Recall tăng mạnh từ `62,34%` lên `82,86%`**, giúp cứu thêm **`261` ca bệnh bị bỏ sót** (FN giảm từ `479` xuống còn `218` trên `1.272` ca dương tính).
   * Đổi lại, **Precision giảm từ `85,89%` xuống `49,05%`** (số ca cảnh báo dương tính giả FP tăng từ `130` lên `1.095`). Toàn bộ chỉ số phân tách tổng thể (`ROC-AUC = 0,9615`, `PR-AUC = 0,8138`) và hiệu chuẩn (`Brier = 0,0358`) giữ nguyên.

2. **Tác động của cân trọng số lớp (`class_weight="balanced"`):**
   * Khả năng phân biệt thứ hạng hầu như **không thay đổi** so với mô hình cơ sở (`ROC-AUC = 0,9616` so với `0,9615`; `PR-AUC = 0,8137` so với `0,8138`).
   * Tuy nhiên, tại ngưỡng `0,50`, xác suất dự đoán bị đẩy cao lên quá mức (over-prediction), khiến độ hiệu chuẩn xác suất giảm mạnh: **Brier score tăng hơn gấp đôi từ `0,0358` lên `0,0849`** và **Log Loss tăng từ `0,1152` lên `0,2612`**. Hiệu ứng tăng Recall (`87,97%`) của `class_weight="balanced"` tại `t = 0,50` về bản chất tương đương với việc hạ ngưỡng quyết định trên mô hình cơ sở nhưng làm hỏng ý nghĩa xác suất chuẩn.

3. **Tác động của thành phần tập kiểm tra (Tập đầy đủ `8,82%` vs. Tập cân bằng `1:1` `50%`):**
   * Khi đánh giá cùng dự đoán của mô hình cơ sở (`t = 0,50`) trên tập con kiểm tra cân bằng `1:1` (`2.544` mẫu):
     * **ROC-AUC (`0,9618`)**, **Recall (`0,6234`)** và **Specificity (`0,9906`)** gần như **bất biến**.
     * **Precision tăng giả tạo từ `85,89%` lên `98,51%`**, và **PR-AUC tăng từ `0,8138` lên `0,9622`** thuần túy do tỷ lệ lớp dương tính trong tập kiểm tra bị nâng từ `8,82%` lên `50%`.

## 4. Ý nghĩa Thống kê Yếu tố Nguy cơ (Adjusted Odds Ratio – `statsmodels`)
* Các yếu tố liên quan mạnh nhất làm tăng odds mắc nhãn đái tháo đường (đều có $p < 0,001$):
  * `HbA1c_level`: **OR = `2,33`** (mỗi đơn vị `%` tăng thêm).
  * `blood_glucose_level`: **OR = `1,03`** (mỗi $\text{mg/dL}$ tăng thêm).
  * `age`: **OR = `1,05`** (mỗi năm tuổi tăng thêm).
  * `bmi`: **OR = `1,09`** (mỗi $\text{kg/m}^2$ tăng thêm).
  * `hypertension` (`OR = 2,13`) và `heart_disease` (`OR = 2,05`).
