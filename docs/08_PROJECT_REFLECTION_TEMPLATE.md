# 08. Tổng kết & Bài học Kinh nghiệm Dự án (Project Reflection)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  

---

## 1. Những Kết quả Đạt được
* Hoàn thành quy trình thực nghiệm đối chứng chặt chẽ trên `96.146` hồ sơ sức khỏe đã làm sạch (`3.854` bản ghi trùng lặp được loại bỏ trước khi chia tập), tách biệt rõ ràng ba yếu tố thường bị đánh đồng trong bài toán mất cân bằng lớp:
  1. **Dịch chuyển ngưỡng quyết định (`0,50` → `0,49` → `0,14`):** Giải thích trực quan sự đánh đổi giữa việc giảm ca bệnh bỏ sót (FN giảm từ `479` xuống `218`) và sự gia tăng cảnh báo dương tính giả (FP tăng từ `130` lên `1.095`) mà không làm thay đổi năng lực phân tách tổng thể của mô hình.
  2. **Cân trọng số lớp (`class_weight="balanced"`):** Chứng minh thực nghiệm rằng kỹ thuật này không làm tăng ROC-AUC (`0,9616` so với `0,9615`) nhưng làm giảm mạnh chất lượng hiệu chuẩn xác suất (Brier score tăng từ `0,0358` lên `0,0849`).
  3. **Thành phần tập kiểm tra (`8,82%` vs. `50%` dương tính):** Chỉ ra mức tăng giả tạo của Precision (từ `85,89%` lên `98,51%`) khi đánh giá trên tập cân bằng `1:1`.
* Xây dựng bộ mã nguồn có tính tái lập cao (`random_state=42`), chuẩn hóa dữ liệu chống rò rỉ thông tin và ước lượng độ bất định bằng Bootstrap phân tầng `500` lần.

## 2. Khó khăn Gặp phải & Cách Khắc phục
* **Cảnh báo phân tách gần hoàn toàn (*quasi-separation*) trong `statsmodels`:** Khi khớp mô hình hồi quy logistic không phạt để ước lượng Adjusted Odds Ratio, dữ liệu xuất hiện hiện tượng phân tách gần hoàn toàn ở các giá trị xét nghiệm cực đoan và nhóm `gender = Other` (`n = 18`). Nhóm đã đối chiếu đồng thời với mô hình có phạt L2 (`scikit-learn`), kiểm tra bằng Bootstrap `500` lần và ghi nhận rõ giới hạn thống kê này trong báo cáo.
* **Quản lý phiên bản & Cấu trúc kho lưu trữ khoa học:** Giai đoạn đầu nhóm tập trung vào chạy code và viết bài báo riêng lẻ; sau đó đã chuẩn hóa toàn bộ tài liệu theo quy trình quản trị dự án khoa học dữ liệu (tách bạch dữ liệu thô, sổ tay phân tích, biểu mẫu M1–M4, khai báo AI và sổ tuyên bố có bằng chứng).

## 3. Bài học Phương pháp luận & Hướng Phát triển Tiếp theo
* **Bài học cốt lõi:** Trong y sinh học, việc đánh giá mô hình không bao giờ nên dừng lại ở Accuracy hay ROC-AUC trên tập cân bằng nhân tạo. Cần luôn báo cáo song song **khả năng phân biệt** (ROC-AUC, PR-AUC), **độ hiệu chuẩn xác suất** (Brier score, Calibration curve) và **ma trận nhầm lẫn tại ngưỡng lâm sàng cụ thể** trên phân bố quần thể thực.
* **Hướng phát triển tương lai:**
  1. Thử nghiệm kỹ thuật hiệu chuẩn hậu kỳ (*Platt scaling* / *Isotonic regression*) cho mô hình gán trọng số lớp.
  2. Xây dựng mô hình sàng lọc không xâm lấn (loại bỏ `HbA1c_level` và `blood_glucose_level`) để đánh giá giá trị dự báo của các biến nhân trắc và tiền sử bệnh lý thông thường.
  3. Thực hiện kiểm định ngoài (*external validation*) trên dữ liệu lâm sàng độc lập tại Việt Nam.
