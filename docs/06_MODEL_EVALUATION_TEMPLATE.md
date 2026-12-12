# 06. Đánh giá và so sánh hiệu năng mô hình

**Tên dự án:** Đánh giá hồi quy logistic trong phân loại đái tháo đường: ảnh hưởng của ngưỡng, trọng số lớp và thành phần tập kiểm tra  
**Nhóm thực hiện:** Nhóm 15 – Trần Hương Giang (TV1), Vũ Thị Mỹ (TV2)

---

## 1. Dữ liệu và quy tắc lựa chọn ngưỡng
Train 67.302; validation 14.422; test đầy đủ 14.422 (13.150 âm, 1.272 dương; 8,82% dương). Tập con cân bằng 2.544 quan sát giữ toàn bộ mẫu dương tính và lấy 1.272 mẫu âm tính, seed 42. Không huấn luyện lại hoặc chọn ngưỡng trên test.

| Ngưỡng trên validation | Precision (%) | Recall (%) | F1 (%) | Specificity (%) |
|---|---:|---:|---:|---:|
| 0,50 | 85,89 | 60,25 | 70,82 | 99,04 |
| 0,49 | 85,59 | 60,64 | 70,99 | 99,01 |
| 0,14 | 50,76 | 80,83 | 62,36 | 92,41 |

Ngưỡng 0,49 tối đa F1 trên validation; 0,14 là ngưỡng lớn nhất trong lưới khảo sát đạt Recall >= 80%. Mức này không phải ngưỡng lâm sàng đã được xác thực.

### Đối chiếu bốn cấu hình trên validation

| Mô hình (ngưỡng 0,50) | Accuracy (%) | Precision (%) | Recall (%) | F1 (%) | Specificity (%) | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 95,62 | 85,89 | 60,25 | 70,82 | 99,04 | 0,9557 | 0,7969 |
| Logistic Regression Balanced | 88,02 | 41,52 | 87,51 | 56,32 | 88,07 | 0,9559 | 0,7972 |
| Random Forest | 96,70 | 94,23 | 66,69 | 78,10 | 99,60 | 0,9546 | 0,8418 |
| Random Forest Balanced | 96,68 | 93,53 | 67,01 | 78,08 | 99,55 | 0,9579 | 0,8441 |

Bảng đối chiếu trên validation (14.422 quan sát) được tái thực thi từ các ô mã đọc dữ liệu, làm sạch, chia tập, huấn luyện và so sánh bốn mô hình của notebook trên bản CSV gốc ngày 12/12/2026 (Python 3.13.5, scikit-learn 1.8.0). Random Forest gốc có TN = 13.097, FP = 52, FN = 424, TP = 849; Accuracy 96,70% và Specificity 99,60%. Đây là kết quả validation, không phải test. Logistic được giữ làm mô hình chính để nghiên cứu ngưỡng, trọng số, thành phần test và diễn giải OR; không khẳng định ưu thế dự đoán so với Random Forest.

## 2. Hiệu năng phân loại trên hai tập kiểm tra
Gốc = logistic không cân trọng số; CW = logistic `class_weight="balanced"`. Các chỉ số dưới đây là tỷ lệ phần trăm; TN/FP/FN/TP là số quan sát.

### Tập đầy đủ

| Cấu hình | Accuracy | Precision | Recall | F1 | Specificity | BA | NPV | TN | FP | FN | TP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gốc 0,50 | 96,09 | 86,42 | 66,04 | 74,87 | 99,00 | 82,52 | 96,79 | 13018 | 132 | 432 | 840 |
| Gốc 0,49 | 96,04 | 85,51 | 66,35 | 74,72 | 98,91 | 82,63 | 96,81 | 13007 | 143 | 428 | 844 |
| Gốc 0,14 | 91,84 | 52,35 | 83,18 | 64,26 | 92,68 | 87,93 | 98,27 | 12187 | 963 | 214 | 1058 |
| CW 0,50 | 88,74 | 43,25 | 88,60 | 58,12 | 88,75 | 88,68 | 98,77 | 11671 | 1479 | 145 | 1127 |

### Tập cân bằng

| Cấu hình | Accuracy | Precision | Recall | F1 | Specificity | BA | NPV | TN | FP | FN | TP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gốc 0,50 | 82,47 | 98,36 | 66,04 | 79,02 | 98,90 | 82,47 | 74,44 | 1258 | 14 | 432 | 840 |
| Gốc 0,49 | 82,63 | 98,37 | 66,35 | 79,25 | 98,90 | 82,63 | 74,61 | 1258 | 14 | 428 | 844 |
| Gốc 0,14 | 88,17 | 92,40 | 83,18 | 87,55 | 93,16 | 88,17 | 84,70 | 1185 | 87 | 214 | 1058 |
| CW 0,50 | 89,15 | 89,59 | 88,60 | 89,09 | 89,70 | 89,15 | 88,72 | 1141 | 131 | 145 | 1127 |

## 3. Khả năng phân biệt và chất lượng xác suất
| Tập kiểm tra | Mô hình | ROC-AUC | AP | Brier score | Log Loss |
|---|---|---:|---:|---:|---:|
| Đầy đủ | Gốc | 0,9636 | 0,8328 | 0,0312 | 0,1120 |
| Đầy đủ | CW | 0,9639 | 0,8319 | 0,0784 | 0,2469 |
| Đầy đủ | Xác suất hằng | 0,5000 | 0,0882 | 0,0804 | 0,2984 |
| Cân bằng | Gốc | 0,9647 | 0,9672 | 0,1307 | 0,4258 |
| Cân bằng | CW | 0,9649 | 0,9672 | 0,0757 | 0,2383 |

AP là Average Precision. Biểu đồ hiệu chuẩn trên test đầy đủ gồm 10 khoảng xác suất bằng nhau; mô hình gốc gần đường lý tưởng hơn ở nhiều khoảng, trong khi CW có xu hướng dự đoán xác suất dương cao hơn tỷ lệ quan sát. Brier và Log Loss đánh giá chất lượng xác suất tổng thể, không phải thước đo riêng của hiệu chuẩn. Không dùng kết quả trên tập cân bằng để khẳng định hiệu chuẩn tốt hơn trên quần thể có tỷ lệ dương tính 8,82%.

## 4. Độ bất định: KTC 95%
### 4.1 Kết quả bootstrap trong bản thảo
Bootstrap phân tầng 500 lần (seed 42), cố định mô hình và ngưỡng. KTC percentile trên test đầy đủ (%):

| Ngưỡng gốc | Precision | Recall | F1 |
|---|---|---|---|
| 0,50 | 84,60–88,60 | 63,36–68,79 | 72,96–76,87 |
| 0,49 | 83,56–87,56 | 63,48–68,87 | 72,49–76,72 |
| 0,14 | 50,64–54,20 | 80,93–85,06 | 62,45–65,92 |

### 4.2 Phân tích bổ sung phục vụ hồ sơ đánh giá
Mở rộng KTC cho mọi chỉ số chính của hai mô hình logistic trên hai tập kiểm tra. Kết quả dưới đây được tính bổ sung từ mã notebook và dữ liệu gốc, không thay thế bảng 4.1 của paper. Trong mỗi tập, dùng cùng 500 mẫu bootstrap phân tầng cho tất cả cấu hình (seed 42), nên một số đầu mút KTC có thể khác nhẹ so với quy trình ban đầu lấy mẫu tuần tự riêng cho từng ngưỡng. Mã tái lập tại phụ lục cuối tài liệu. Môi trường kiểm tra bổ sung: Python 3.13.5, scikit-learn 1.8.0, NumPy 2.3.5, pandas 2.2.3. Nhóm cần kiểm tra lại trong môi trường repo trước khi xác nhận.

**Tập đầy đủ – KTC 95% các chỉ số tại ngưỡng (%)**

| Cấu hình | Accuracy | Precision | Recall | F1 | Specificity | BA | NPV |
|---|---|---|---|---|---|---|---|
| Gốc 0,50 | 95,82–96,36 | 84,60–88,60 | 63,36–68,79 | 72,96–76,87 | 98,83–99,17 | 81,24–83,87 | 96,55–97,04 |
| Gốc 0,49 | 95,79–96,31 | 83,50–87,60 | 63,79–68,99 | 72,71–76,65 | 98,74–99,10 | 81,38–83,91 | 96,58–97,05 |
| Gốc 0,14 | 91,43–92,26 | 50,85–53,95 | 81,33–85,30 | 62,70–65,76 | 92,25–93,07 | 86,95–88,96 | 98,09–98,49 |
| CW 0,50 | 88,23–89,20 | 42,04–44,41 | 86,64–90,33 | 56,80–59,41 | 88,24–89,24 | 87,62–89,55 | 98,56–98,96 |

**Tập đầy đủ – KTC 95% chỉ số xác suất (thang gốc)**

| Mô hình | ROC-AUC | AP | Brier | Log Loss |
|---|---|---|---|---|
| Gốc | 0,9592–0,9679 | 0,8180–0,8494 | 0,0293–0,0329 | 0,1056–0,1175 |
| CW | 0,9595–0,9682 | 0,8174–0,8485 | 0,0755–0,0812 | 0,2392–0,2548 |

**Tập cân bằng – KTC 95% các chỉ số tại ngưỡng (%)**

| Cấu hình | Accuracy | Precision | Recall | F1 | Specificity | BA | NPV |
|---|---|---|---|---|---|---|---|
| Gốc 0,50 | 81,09–83,75 | 97,47–99,16 | 63,40–68,47 | 77,09–80,83 | 98,35–99,45 | 81,09–83,75 | 73,00–75,80 |
| Gốc 0,49 | 81,23–83,88 | 97,48–99,16 | 63,76–68,71 | 77,27–81,00 | 98,35–99,45 | 81,23–83,88 | 73,15–76,02 |
| Gốc 0,14 | 86,89–89,50 | 91,09–93,82 | 80,93–85,14 | 86,08–88,98 | 91,82–94,50 | 86,89–89,50 | 83,04–86,30 |
| CW 0,50 | 87,95–90,33 | 88,13–91,06 | 86,79–90,37 | 87,80–90,30 | 88,13–91,27 | 87,95–90,33 | 87,14–90,29 |

**Tập cân bằng – KTC 95% chỉ số xác suất (thang gốc)**

| Mô hình | ROC-AUC | AP | Brier | Log Loss |
|---|---|---|---|---|
| Gốc | 0,9593–0,9706 | 0,9620–0,9725 | 0,1214–0,1404 | 0,3923–0,4581 |
| CW | 0,9591–0,9708 | 0,9618–0,9724 | 0,0687–0,0823 | 0,2190–0,2567 |

Đối chứng xác suất hằng có các chỉ số cố định khi bootstrap giữ nguyên cỡ mẫu từng lớp; không diễn giải đây là bất định trên quần thể khác. Các KTC mô tả biến thiên lấy mẫu trong thiết kế đã chọn, không bao gồm bất định phát triển mô hình. Không kết luận khác biệt có ý nghĩa thống kê chỉ dựa trên KTC riêng lẻ; chưa thực hiện kiểm định chênh lệch ghép cặp.

## 5. Diễn giải ba phép đối chiếu
- **Ngưỡng:** giảm 0,50 xuống 0,14 giúp Recall tăng 17,14 điểm phần trăm (66,04% lên 83,18%); FN giảm 432 xuống 214, FP tăng 132 lên 963. Precision giảm 86,42% xuống 52,35%. ROC-AUC, AP, Brier và Log Loss không đổi do xác suất dự đoán không đổi. Ngưỡng 0,49 tối ưu F1 trên validation nhưng không vượt F1 tại 0,50 trên test.
- **Trọng số:** CW tại 0,50 tăng Recall lên 88,60% và giảm Precision còn 43,25%; Brier tăng 0,0312 lên 0,0784. ROC-AUC gần tương đương về mô tả (0,9636 và 0,9639). Chưa so sánh sau tối ưu ngưỡng cho cả hai theo cùng tiêu chí.
- **Thành phần test:** tại 0,50, Precision tăng 86,42% lên 98,36%; tại 0,14 tăng 52,35% lên 92,40%. Recall và TP/FN giữ nguyên theo từng cấu hình do giữ toàn bộ mẫu dương tính. ROC-AUC và Specificity có thể thay đổi do lấy mẫu âm tính; AP và PPV phụ thuộc tỷ lệ lớp. Tập con cân bằng không chứng minh mô hình tốt hơn trên phân bố ban đầu.

## 6. Phân tích OR khám phá
| Biến (phép so sánh) | OR hiệu chỉnh | KTC 95% |
|---|---:|---|
| Nam so với nữ | 1,3706 | 1,2587–1,4924 |
| Tuổi (+1 SD) | 2,8981 | 2,7297–3,0770 |
| Tăng huyết áp (có/không) | 2,0866 | 1,8686–2,3301 |
| Bệnh tim (có/không) | 2,1692 | 1,8822–2,5000 |
| BMI (+1 SD) | 1,7924 | 1,7209–1,8668 |
| HbA1c (+1 SD) | 12,3292 | 11,2663–13,4924 |
| Glucose (+1 SD) | 3,9552 | 3,7747–4,1444 |

Kết quả từ mô hình statsmodels không phạt trên train, theo bản thảo; biến liên tục được chuẩn hóa. OR là tỷ số odds có điều kiện, không phải tỷ số xác suất hoặc tác động nhân quả. Cảnh báo quasi-separation làm hạn chế suy diễn. Random Forest chỉ được khảo sát trên validation; kết quả xem ở mục 1. Không báo cáo kết quả test RF chưa có bằng chứng.

## 7. Rủi ro và giới hạn
FN có thể khiến trường hợp cần đánh giá tiếp bị bỏ sót; FP có thể dẫn đến lo lắng, xét nghiệm bổ sung hoặc tăng tải nguồn lực nếu ứng dụng thực tế. Các con số ở đây chỉ là lỗi phân loại nhãn trong dữ liệu, không phải số bệnh nhân được cứu hoặc bị chẩn đoán sai trong thực tế. Chưa có thẩm định ngoài, đánh giá công bằng theo nhóm, phân tích lợi ích ròng hoặc quy trình xác định ngưỡng lâm sàng. Nhãn không xác định thời điểm khởi phát; HbA1c và glucose có thể liên quan trực tiếp tới cách tạo nhãn. Chưa khẳng định khả năng dự báo ca mới, tính nhân quả hoặc thay thế bác sĩ.

**Bằng chứng:** [Notebook](../notebooks/PPTK_Diabetes.ipynb), mục 7–13; khi chạy, notebook tạo các bảng `output/validation.csv`, `full_test_metrics.csv`, `probability_metrics.csv`, `bootstrap_ci.csv`, `balanced_metrics.csv` và các hình hiệu chuẩn/ma trận nhầm lẫn. Bảng bổ sung 4.2 được tạo từ đoạn mã dưới đây.

## Phụ lục: Mã tái lập KTC bổ sung
Chạy sau mục 12 của notebook (dùng biến `ye`, `pe`, `pb`, `tf`, `tr`, `yb`, `pos` đã có). Không cần đưa CSV dữ liệu cá nhân lên repo.

```python
# Supplemental analysis: execute after notebook section 12.
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, log_loss

def extra_intervals(y, p0, pw, tf, tr, seed=42, B=500):
    y=np.asarray(y); p0=np.asarray(p0); pw=np.asarray(pw)
    ids=[np.flatnonzero(y==c) for c in (0,1)]
    rng=np.random.default_rng(seed)
    configs=[('Goc 0.50',p0,.5),('Goc 0.49',p0,tf),('Goc 0.14',p0,tr),('CW 0.50',pw,.5)]
    values={name:[] for name,_,_ in configs}
    probs={name:[] for name in ('Goc','CW')}
    for _ in range(B):
        ix=np.concatenate([rng.choice(i,len(i),replace=True) for i in ids]); yy=y[ix]
        for name,p,t in configs:
            pred=p[ix]>=t
            tp=np.sum(pred & (yy==1)); fp=np.sum(pred & (yy==0)); tn=len(ids[0])-fp; fn=len(ids[1])-tp
            sens=tp/(tp+fn); spec=tn/(tn+fp)
            values[name].append([ (tp+tn)/len(yy), tp/(tp+fp) if tp+fp else 0, sens, 2*tp/(2*tp+fp+fn),spec,(sens+spec)/2,tn/(tn+fn) if tn+fn else 0])
        for name,p in [('Goc',p0),('CW',pw)]:
            q=p[ix]; probs[name].append([roc_auc_score(yy,q),average_precision_score(yy,q),brier_score_loss(yy,q),log_loss(yy,q)])
    rows=[]
    for d,keys in [(values,['Accuracy','Precision','Recall','F1','Specificity','BA','NPV']),(probs,['ROC-AUC','AP','Brier','Log Loss'])]:
        for name,v in d.items():
            lo,hi=np.quantile(v,[.025,.975],axis=0)
            rows.extend(dict(config=name,metric=k,lower=l,upper=h) for k,l,h in zip(keys,lo,hi))
    return pd.DataFrame(rows)

ci_full=extra_intervals(ye,pe,pb,tf,tr)
ci_balanced=extra_intervals(yb,pe[pos],pb[pos],tf,tr)

print(ci_full.to_string(index=False))
print(ci_balanced.to_string(index=False))
```
