# Khai báo Sử dụng Trí tuệ Nhân tạo (AI Usage Declaration)

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (202414497), Vũ Thị Mỹ (202414548)  
**Học phần:** Thống kê Y sinh và Khoa học Dữ liệu (BSDS)  

---

## 1. Cam kết Minh bạch & Trách nhiệm Học thuật
Nhóm thực hiện cam kết tuân thủ quy định sử dụng công cụ AI tạo sinh của học phần:
* AI **không** được sử dụng để bịa đặt số liệu, chỉnh sửa kết quả thực nghiệm hay thay thế tư duy phân tích của sinh viên.
* Toàn bộ mã nguồn xử lý dữ liệu, huấn luyện mô hình và xuất số liệu trong `notebooks/PPTK_Diabetes.ipynb` đều do nhóm trực tiếp thực thi, kiểm tra chéo từng con số từ đầu ra thực tế của Python (`scikit-learn`, `statsmodels`, `pandas`) và chịu trách nhiệm hoàn toàn về tính chính xác khoa học.

## 2. Chi tiết Các Công cụ AI Đã Sử dụng

| Công cụ AI | Mục đích sử dụng cụ thể | Phạm vi & Mức độ can thiệp | Cách nhóm kiểm chứng kết quả |
| :--- | :--- | :--- | :--- |
| **Google Gemini** | Hỗ trợ gỡ lỗi cú pháp Python (`matplotlib`, `statsmodels`), rà soát câu chữ học thuật tiếng Việt, chuẩn hóa cấu trúc kho lưu trữ GitHub và định dạng các biểu mẫu tài liệu (`docs/`, `README.md`). | Hỗ trợ kỹ thuật, biên tập ngôn ngữ và cấu trúc tài liệu. | Chạy trực tiếp toàn bộ mã nguồn trên dữ liệu thật (`96.146` mẫu) để đối chiếu từng chỉ số; đọc duyệt lại toàn bộ văn bản để đảm bảo đúng ý đồ nghiên cứu của nhóm. |

## 3. Phân định Phần Việc Tự Thực hiện của Nhóm
* **Xác định bài toán & thiết kế thực nghiệm:** Nhóm tự lựa chọn chủ đề cô lập 3 yếu tố (ngưỡng quyết định, `class_weight="balanced"`, và thành phần tập kiểm tra `1:1` vs. đầy đủ) trên dữ liệu *Diabetes Prediction Dataset*.
* **Thực thi phân tích & kiểm định số liệu:** Nhóm tự chạy notebook từ đầu đến cuối với `random_state=42`, kiểm tra hiện tượng trùng lặp (`3.854` dòng), kiểm tra cảnh báo *quasi-separation* trên `statsmodels` và đối chiếu toàn bộ bảng số liệu trong báo cáo với file xuất từ mã nguồn.
* **Lịch sử câu lệnh (Prompts):** Các câu lệnh tiêu biểu trong quá trình trao đổi kỹ thuật được lưu tại thư mục `prompts/`.
