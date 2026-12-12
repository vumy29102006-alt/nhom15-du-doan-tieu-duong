# 02. Kiểm định & Đánh giá Chất lượng Dữ liệu (Data Audit)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Tệp dữ liệu gốc:** `data/raw/diabetes_prediction_dataset.csv`  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Nguồn gốc & Quy mô Dữ liệu
* **Nguồn dữ liệu:** Bộ dữ liệu công khai *Diabetes Prediction Dataset* (tác giả Mustafa, Kaggle: `https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset`).
* **Kích thước ban đầu:** `100.000` hàng (quan sát) × `9` cột (`8` biến dự báo đầu vào, `1` biến mục tiêu `diabetes`).
* **Kiểm tra trùng lặp:** Phát hiện `3.854` bản ghi trùng lặp hoàn toàn trên cả `9` thuộc tính. Sau khi loại bỏ bản ghi trùng, tập dữ liệu phân tích chính thức gồm **`96.146` quan sát độc nhất**.

## 2. Từ điển Biến & Kiểu Dữ liệu (Data Dictionary)

| Tên biến | Kiểu dữ liệu | Loại biến | Miền giá trị / Các mức phân loại | Vai trò |
| :--- | :--- | :--- | :--- | :--- |
| `gender` | `object` (string) | Phân loại danh nghĩa | `Female` (`56.161`), `Male` (`39.967`), `Other` (`18`) | Đầu vào |
| `age` | `float64` | Liên tục | `0,08` – `80,00` (tuổi) | Đầu vào |
| `hypertension` | `int64` | Nhị phân (`0/1`) | `0`: Không (`88.685`), `1`: Có (`7.461` – `7,76%`) | Đầu vào |
| `heart_disease` | `int64` | Nhị phân (`0/1`) | `0`: Không (`92.223`), `1`: Có (`3.923` – `4,08%`) | Đầu vào |
| `smoking_history` | `object` (string) | Phân loại danh nghĩa | `No Info` (`32.887`), `never` (`34.398`), `former` (`9.299`), `current` (`9.197`), `not current` (`6.367`), `ever` (`3.998`) | Đầu vào |
| `bmi` | `float64` | Liên tục | `10,01` – `95,69` ($\text{kg/m}^2$) | Đầu vào |
| `HbA1c_level` | `float64` | Liên tục | `3,50` – `9,00` (%) | Đầu vào |
| `blood_glucose_level` | `int64` | Liên tục / Rời rạc | `80` – `300` ($\text{mg/dL}$) | Đầu vào |
| `diabetes` | `int64` | Nhị phân (`0/1`) | `0`: Âm tính (`87.664` – `91,18%`), `1`: Dương tính (`8.482` – `8,82%`) | Mục tiêu |

## 3. Kiểm tra Khuyết thiếu, Bất thường & Sai lệch (Data Quality Issues)
1. **Dữ liệu khuyết thiếu (Missing Values):** Toàn bộ `9` cột đều có `0` giá trị `NaN`/`Null`. Tuy nhiên, cột `smoking_history` có `32.887` bản ghi (`34,21%`) mang nhãn `"No Info"` — đây là thông tin khuyết ẩn có cấu trúc và được giữ nguyên như một hạng mục độc lập thay vì gán giá trị thay thế.
2. **Mất cân bằng lớp (Class Imbalance):** Biến mục tiêu `diabetes = 1` chỉ chiếm **`8,82%`** (`8.482 / 96.146`), tạo tỷ lệ mất cân bằng xấp xỉ `1 : 10,34` giữa lớp dương tính và lớp âm tính.
3. **Cỡ mẫu phân nhóm cực nhỏ:** Nhóm `gender = Other` chỉ có **`18` quan sát** (trong đó không có ca dương tính nào), gây mất ổn định khi ước lượng tỷ số odds trong mô hình tham số.
4. **Giá trị biên & Ngoại lai:** Biến `age` có giá trị nhỏ nhất là `0,08` (trẻ sơ sinh dưới 1 tuổi) và `bmi` lên tới `95,69`; các giá trị này hợp lệ về mặt sinh học nên được giữ lại và chuẩn hóa bằng `StandardScaler` trên tập huấn luyện.
5. **Rủi ro rò rỉ dữ liệu & trùng tiêu chuẩn chẩn đoán:** Hai biến `HbA1c_level` và `blood_glucose_level` có tương quan rất mạnh với nhãn `diabetes` (do là chỉ số xét nghiệm trực tiếp dùng để chẩn đoán đái tháo đường trên lâm sàng).

## 4. Chiến lược Chia tập & Chống Rò rỉ Dữ liệu
* **Chia tập phân tầng (`stratify = diabetes`, `random_state = 42`):**
  * Tập Huấn luyện (`70%`): **`67.302`** quan sát (`5.937` dương tính – `8,82%`).
  * Tập Xác thực (`15%`): **`14.422`** quan sát (`1.273` dương tính – `8,83%`).
  * Tập Kiểm tra đầy đủ (`15%`): **`14.422`** quan sát (`1.272` dương tính – `8,82%`).
  * Tập con Kiểm tra cân bằng `1:1`: **`2.544`** quan sát (`1.272` dương tính + `1.272` âm tính lấy mẫu ngẫu nhiên không hoàn lại từ tập Kiểm tra đầy đủ).
* **Nguyên tắc tiền xử lý:** Toàn bộ tham số chuẩn hóa (`StandardScaler`) và mã hóa (`OneHotEncoder`) chỉ được khớp (`fit`) trên tập Huấn luyện `67.302` mẫu, tuyệt đối không dùng thông tin từ tập Xác thực hay tập Kiểm tra.



