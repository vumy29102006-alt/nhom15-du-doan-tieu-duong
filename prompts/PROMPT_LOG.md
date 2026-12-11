# Nhật ký Tương tác Trí tuệ Nhân tạo (Prompt Log)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  
**Công cụ AI sử dụng:** Google Gemini  

---

## Bảng Ghi nhận Các Lượt Tương tác Chính

| Mã | Ngày | Mục đích sử dụng | Tóm tắt câu lệnh (Prompt) | Kiểm chứng & Xử lý của nhóm |
| :--- | :---: | :--- | :--- | :--- |
| **P01** | `12/2026` | Kiểm tra cú pháp tiền xử lý & chia tập phân tầng | Hướng dẫn viết pipeline `scikit-learn` chuẩn hóa `StandardScaler` và `OneHotEncoder` chỉ khớp trên tập Huấn luyện `70%` để tránh rò rỉ dữ liệu sang tập Xác thực `15%` và Kiểm tra `15%`. | Chạy kiểm thử trên dữ liệu thật (`96.146` mẫu), xác nhận không rò rỉ dữ liệu và giữ nguyên `random_state=42`. |
| **P02** | `12/2026` | Suy diễn thống kê & xử lý cảnh báo `statsmodels` | Giải thích cảnh báo *quasi-separation* khi ước lượng `statsmodels.Logit` và cách trích xuất Adjusted Odds Ratio kèm khoảng tin cậy `95%`. | Đối chiếu hệ số với `LogisticRegression` phạt L2 và bổ sung ghi chú giới hạn mẫu nhỏ ở nhóm `gender = Other` (`n = 18`). |
| **P03** | `12/2026` | Trực quan hóa đường cong hiệu chuẩn & Bootstrap | Hướng dẫn vẽ biểu đồ Calibration curve (10 bins) so sánh `class_weight=None` với `class_weight="balanced"` và tính KTC `95%` bằng Bootstrap phân tầng `500` lần. | Đối chiếu trực tiếp các con số Brier score (`0,0358` vs. `0,0849`) và Log Loss từ đầu ra thực tế của notebook. |
| **P04** | `12/2026` | Chuẩn hóa cấu trúc kho lưu trữ & biểu mẫu BSDS | Hướng dẫn tổ chức thư mục trên GitHub theo mẫu `bsds-project-template` và hoàn thiện các biểu mẫu quản trị dự án (`01`–`08`, `AI_USAGE_DECLARATION`, `CLAIM_REGISTER`). | Toàn bộ số liệu điền vào biểu mẫu được lấy từ kết quả chạy mã nguồn thực tế và rà soát chéo bởi hai thành viên. |
