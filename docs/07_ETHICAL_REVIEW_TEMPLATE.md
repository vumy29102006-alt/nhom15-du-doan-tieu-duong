# 07. Sàng lọc & Đánh giá Đạo đức Nghiên cứu (Ethical Review)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## Phần A: Sàng lọc Đạo đức & Bảo mật Dữ liệu (Ethical Screening)

1. **Nguồn dữ liệu & Quyền sử dụng:**
   * Sử dụng bộ dữ liệu thứ cấp công khai *Diabetes Prediction Dataset* trên nền tảng Kaggle (`https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset`), thuộc phạm vi công cộng (Public Domain / CC0), được phép sử dụng cho mục đích nghiên cứu học thuật và giáo dục.
2. **Bảo vệ thông tin cá nhân (Privacy & De-identification):**
   * Bộ dữ liệu đã được ẩn danh hoàn toàn trước khi công bố: **không chứa** họ tên, số căn cước, mã bệnh án, địa chỉ, số điện thoại hay bất kỳ thông tin định danh cá nhân (PII/PHI) nào.
   * Nghiên cứu không thu thập dữ liệu mới trên người, không can thiệp lâm sàng và không liên kết ngược lại danh tính cá nhân.

## Phần B: Đánh giá Rủi ro, Công bằng & Trách nhiệm (Full Ethical Assessment)

1. **Sai lệch dữ liệu & Công bằng phân nhóm (Fairness & Bias):**
   * *Phân nhóm giới tính:* Nhóm `gender = Other` chỉ chiếm `18 / 96.146` bản ghi (`0,019%`) và không có ca dương tính nào. Việc diễn giải hệ số hay tỷ số odds trên nhóm này không đảm bảo độ tin cậy thống kê; báo cáo đã nêu rõ giới hạn này để tránh suy diễn sai lệch.
   * *Khuyết thiếu ẩn (`smoking_history = "No Info"`):* Chiếm `34,21%` dữ liệu; nhóm giữ nguyên hạng mục này thay vì tự ý gán nhãn để tránh tạo sai lệch nhân tạo.
   * *Khả năng khái quát hóa:* Dữ liệu được tổng hợp từ nguồn quốc tế mở, chưa phản ánh đặc thù nhân trắc và dịch tễ của quần thể người Việt Nam.
2. **Rủi ro diễn giải sai & Lạm dụng mô hình (Misinterpretation & Clinical Safety):**
   * *Rủi ro từ biến xét nghiệm:* Hai biến `HbA1c_level` và `blood_glucose_level` vốn là tiêu chuẩn chẩn đoán trực tiếp bệnh đái tháo đường. Do đó, độ chính xác cao (`ROC-AUC ~ 0,96`) của mô hình phản ánh khả năng phân loại nhãn có sẵn trong bộ dữ liệu, **không** đồng nghĩa với khả năng dự báo sớm nguy cơ mắc bệnh trong tương lai.
   * *Rủi ro đánh giá quá cao nguy cơ khi dùng `class_weight="balanced"`:* Nghiên cứu đã chỉ rõ việc cân trọng số lớp làm biến dạng xác suất dự đoán (Brier score xấu đi hơn 2 lần), cảnh báo người thực hành không dùng trực tiếp xác suất chưa hiệu chuẩn để tư vấn nguy cơ cho bệnh nhân.
   * *Giới hạn phạm vi sử dụng:* Sản phẩm chỉ phục vụ mục đích học tập và minh họa phương pháp luận thống kê y sinh; tuyệt đối không sử dụng làm công cụ chẩn đoán hoặc thay thế quyết định của bác sĩ lâm sàng.
3. **Tính minh bạch & Tái lập:**
   * Toàn bộ mã nguồn, quy trình chia tập, hạt giống ngẫu nhiên (`random_state=42`), khai báo sử dụng AI và các giới hạn nghiên cứu đều được công khai đầy đủ trên kho lưu trữ của nhóm.



