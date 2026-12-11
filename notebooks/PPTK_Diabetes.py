# -*- coding: utf-8 -*-

# %% [markdown]
# # ĐÁNH GIÁ HIỆU NĂNG HỒI QUY LOGISTIC TRONG PHÂN LOẠI ĐÁI THÁO ĐƯỜNG
# **GVHD:** TS. Trần Anh Vũ – TS. Hoàng Quang Huy  
# **Sinh viên:** Trần Hương Giang – Vũ Thị Mỹ
# 
# Tổng hợp từ hai notebook gốc `Untitled2.ipynb` và `PPTK_Colab_test_can_bang.ipynb`. Dùng dữ liệu gốc của nhóm, chia phân tầng 70:15:15, random_state=42. Mở bằng Google Colab, tải `PPTK_Dataset.csv` (hoặc Excel gốc) rồi chọn Runtime → Run all. Các bảng và hình lưu trong `output/`.

# %% [markdown]
# ## 1. Khai báo thư viện và đọc dữ liệu

# %%
from pathlib import Path
import argparse, io, json, platform
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
import sklearn, statsmodels
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score, brier_score_loss, log_loss, roc_curve, precision_recall_curve)
from sklearn.calibration import calibration_curve
O=Path('output'); O.mkdir(exist_ok=True)
DATA_PATH = None  # Điền đường dẫn nếu cần.
parser=argparse.ArgumentParser(); parser.add_argument('--data'); args,_=parser.parse_known_args()
DATA_PATH=DATA_PATH or args.data or next((p for p in ['PPTK_Dataset.csv','PPTK .xlsx','PPTK.xlsx','diabetes_prediction_dataset.csv'] if Path(p).exists()),None)
if DATA_PATH is None:
    from google.colab import files
    uploaded=files.upload()
    candidates=[n for n in uploaded if Path(n).suffix.lower() in {'.csv','.xlsx'}]
    if len(candidates)!=1: raise ValueError('Tải lên đúng một file CSV hoặc Excel.')
    DATA_PATH=candidates[0]
if Path(DATA_PATH).suffix.lower()=='.xlsx':
    raw=pd.read_excel(DATA_PATH,header=None)
    if raw.shape[1]==1:
        df_raw=pd.read_csv(io.StringIO('\n'.join(raw.iloc[:,0].astype(str))))
    else:
        df_raw=raw.iloc[1:].copy(); df_raw.columns=raw.iloc[0].astype(str).str.strip()
else:
    df_raw=pd.read_csv(DATA_PATH)
expected=['gender','age','hypertension','heart_disease','smoking_history','bmi','HbA1c_level','blood_glucose_level','diabetes']
assert set(df_raw.columns)==set(expected)
df_raw=df_raw[expected].copy()
versions={'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'sklearn':sklearn.__version__,'statsmodels':statsmodels.__version__}
print('Dữ liệu:',DATA_PATH,'\nPhiên bản:',versions)

# %% [markdown]
# ## 2. Kiểm tra, làm sạch và thống kê mô tả

# %%
num=['age','bmi','HbA1c_level','blood_glucose_level'];cat=['gender','smoking_history'];binary=['hypertension','heart_disease'];cols=num+binary+['diabetes']

for k in cols: df_raw[k]=pd.to_numeric(df_raw[k],errors='raise')
print('Kích thước gốc:',df_raw.shape,'\nGiá trị thiếu:\n',df_raw.isna().sum())
assert not df_raw.isna().any().any()
assert set(df_raw.diabetes.unique())=={0,1}
print('Trùng lặp:',df_raw.duplicated().sum())
df=df_raw.drop_duplicates().reset_index(drop=True); y=df.diabetes
print('Sau làm sạch:',df.shape)
print(pd.concat([df_raw.diabetes.value_counts().rename('Trước'),df.diabetes.value_counts().rename('Sau')],axis=1))
stats=df[num].describe().T; corr=df[cols].corr()
stats.to_csv(O/'descriptive.csv'); corr.to_csv(O/'correlation.csv')
print(stats.round(4)); print(df.groupby('diabetes')[num].mean())
for k in cat+binary: print(k,'\n',df[k].value_counts(),'\n',pd.crosstab(df[k],df.diabetes,normalize='columns'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
def save(n):
    plt.savefig(O/(n+'.png'),dpi=180,bbox_inches='tight');plt.show();plt.close()
fig,ax=plt.subplots(figsize=(7,4)); counts=y.value_counts().sort_index()
ax.bar(['Không tiểu đường','Tiểu đường'],counts)
for i,v in enumerate(counts): ax.text(i,v,f'{v:,} ({v/len(df):.2%})',ha='center',va='bottom')
ax.set_ylim(0,max(counts)*1.15);ax.set_ylabel('Số quan sát');save('class_distribution')

# %% [markdown]
# ## 3. Histogram, Boxplot và tương quan Pearson

# %%
fig,axs=plt.subplots(2,2,figsize=(10,7))
for ax,c in zip(axs.flat,num):
 ax.hist(df[c],bins=35,color='#176580',edgecolor='white',linewidth=.4);ax.set(title=c,ylabel='Số quan sát')
fig.tight_layout();save('distribution')
fig,axs=plt.subplots(2,2,figsize=(10,7))
for ax,c in zip(axs.flat,num):
 ax.boxplot([df.loc[y==v,c] for v in [0,1]],tick_labels=['Không tiểu đường','Tiểu đường'],showfliers=False);ax.set(title=c,ylabel='Giá trị')
fig.tight_layout();save('boxplot')
fig,ax=plt.subplots(figsize=(8,7));im=ax.imshow(corr,cmap='RdBu_r',vmin=-1,vmax=1)
labels=['Tuổi','BMI','HbA1c','Đường huyết','Tăng HA','Bệnh tim','Diabetes'];ax.set_xticks(range(7),labels,rotation=45,ha='right');ax.set_yticks(range(7),labels)
for i in range(7):
 for j in range(7):ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center',color='white' if abs(corr.iloc[i,j])>.6 else 'black')
fig.colorbar(im,ax=ax,shrink=.8);save('correlation')

# %% [markdown]
# ## 4. Chia tập phân tầng và tiền xử lý
# Bộ tiền xử lý chỉ fit trên training. Validation dùng để lựa chọn ngưỡng; test dùng đánh giá cuối cùng.

# %%
X=df.drop(columns='diabetes');y=df.diabetes
xt,xv,yt,yv=train_test_split(X,y,test_size=.3,stratify=y,random_state=42)
xv,xe,yv,ye=train_test_split(xv,yv,test_size=.5,stratify=yv,random_state=42)

for name,target in [('Train',yt),('Validation',yv),('Test',ye)]: print(name,len(target),target.value_counts().sort_index().to_dict())
assert not set(xt.index)&set(xv.index)
assert not set(xt.index)&set(xe.index)
assert not set(xv.index)&set(xe.index)

# %% [markdown]
# ## 5. Huấn luyện Logistic Regression và Logistic Regression Balanced

# %%
def fit(weight=None):
 p=make_pipeline(ColumnTransformer([('num',StandardScaler(),num),('cat',OneHotEncoder(handle_unknown='ignore'),cat),('bin','passthrough',binary)]),LogisticRegression(max_iter=1000,random_state=42,class_weight=weight))
 p.fit(xt,yt);return p
m=fit();mb=fit('balanced');pv=m.predict_proba(xv)[:,1];pe=m.predict_proba(xe)[:,1];pb=mb.predict_proba(xe)[:,1]
def metrics(y,p,t):
 tn,fp,fn,tp=confusion_matrix(y,p>=t).ravel()
 return dict(threshold=float(t),accuracy=accuracy_score(y,p>=t),precision=precision_score(y,p>=t,zero_division=0),recall=recall_score(y,p>=t),f1=f1_score(y,p>=t),specificity=tn/(tn+fp),TN=int(tn),FP=int(fp),FN=int(fn),TP=int(tp))

print('Số đặc trưng:',len(m.steps[0][1].get_feature_names_out()))
print(m.steps[-1][1].get_params())

# %% [markdown]
# ## 6. Đối chiếu bốn mô hình trên validation
# Cấu hình Random Forest lấy từ notebook gốc (200 cây). AP được tính bằng average_precision_score.

# %%
from sklearn.ensemble import RandomForestClassifier
preprocessor=m.steps[0][1]
X_train_processed=preprocessor.transform(xt); X_val_processed=preprocessor.transform(xv)
opts=dict(n_estimators=200,max_depth=None,min_samples_split=2,min_samples_leaf=1,random_state=42,n_jobs=-1)
model_rf=RandomForestClassifier(**opts,class_weight=None)
model_rf_balanced=RandomForestClassifier(**opts,class_weight='balanced')
model_rf.fit(X_train_processed,yt);model_rf_balanced.fit(X_train_processed,yt)
models={'Logistic Regression':pv,'Logistic Regression Balanced':mb.predict_proba(xv)[:,1],'Random Forest':model_rf.predict_proba(X_val_processed)[:,1],'Random Forest Balanced':model_rf_balanced.predict_proba(X_val_processed)[:,1]}
comparison_df=pd.DataFrame([dict(model=name,**metrics(yv,p,t),ROC_AUC=roc_auc_score(yv,p),AP=average_precision_score(yv,p)) for name,p in models.items() for t in [.5,.4,.3,.2,.1]])
comparison_df.to_csv(O/'validation_four_models.csv',index=False)
print(comparison_df[comparison_df.threshold==.5].round(4).to_string(index=False))

# %% [markdown]
# ## 7. Lựa chọn ngưỡng trên validation
# Khảo sát 0,01–0,99; chọn F1 tối đa (ngưỡng lớn nhất khi đồng hạng) và ngưỡng lớn nhất thỏa Recall ≥ 80%.

# %%
grid=pd.DataFrame([metrics(yv,pv,t) for t in np.arange(1,100)/100]);tf=float(grid.sort_values(['f1','threshold']).iloc[-1].threshold);tr=float(grid[grid.recall>=.8].threshold.max())

grid.to_csv(O/'validation.csv',index=False)
print(grid[grid.threshold.isin([.5,tf,tr])].round(4).to_string(index=False))
print('Ngưỡng F1:',tf,'; ngưỡng Recall:',tr)
fig,ax=plt.subplots(figsize=(9,4.8))
for c in ['precision','recall','f1','specificity']:ax.plot(grid.threshold,grid[c],label=c)
for t,color in [(tf,'#555555'),(tr,'#aa5522')]:ax.axvline(t,ls='--',color=color,label=f'Ngưỡng {t:.2f}')
ax.set(xlabel='Ngưỡng phân loại',ylabel='Giá trị trên validation',ylim=(0,1.03));ax.legend(ncol=3);ax.grid(alpha=.2);save('threshold')

# %% [markdown]
# ## 8. Đánh giá trên test đầy đủ: chỉ số, ma trận nhầm lẫn, ROC và PR

# %%
res={n:metrics(ye,p,t) for n,p,t in [('Mặc định',pe,.5),('Tối đa F1',pe,tf),('Recall ≥ 80% (val)',pe,tr),('Trọng số cân bằng',pb,.5)]}
score={n:dict(ROC_AUC=roc_auc_score(ye,p),AP=average_precision_score(ye,p),Brier=brier_score_loss(ye,p),LogLoss=log_loss(ye,p)) for n,p in [('Gốc',pe),('Cân bằng',pb),('Xác suất hằng',np.full(len(ye),yt.mean()))]}

full_metrics=pd.DataFrame(res).T
full_metrics['balanced_accuracy']=(full_metrics.recall+full_metrics.specificity)/2
full_metrics.to_csv(O/'full_test_metrics.csv');pd.DataFrame(score).T.to_csv(O/'probability_metrics.csv')
print(full_metrics.round(4).to_string());print(pd.DataFrame(score).T.round(4))
print('Đối chứng luôn âm tính: Accuracy=',float((ye==0).mean()),'; Recall=0')
fig,axs=plt.subplots(2,2,figsize=(10,8))
for ax,(name,v) in zip(axs.flat,res.items()):
    cm=np.array([[v['TN'],v['FP']],[v['FN'],v['TP']]])
    ax.imshow(cm,cmap='Blues');ax.set(title=f"{name} (t={v['threshold']:.2f})",xlabel='Nhãn dự đoán',ylabel='Nhãn thực tế',xticks=[0,1],yticks=[0,1])
    for i in range(2):
        for j in range(2):ax.text(j,i,str(cm[i,j]),ha='center',va='center',color='white' if cm[i,j]>cm.max()/2 else 'black')
fig.tight_layout();save('full_confusion_matrices')
fig,axs=plt.subplots(1,2,figsize=(10,4.3))
for n,p in [('Gốc',pe),('Cân bằng',pb)]:
 a,b,_=roc_curve(ye,p);axs[0].plot(a,b,label=n)
 a,b,_=precision_recall_curve(ye,p);axs[1].plot(b,a,label=n)
axs[0].set(xlabel='False Positive Rate',ylabel='Recall',title='ROC trên test');axs[1].set(xlabel='Recall',ylabel='Precision',title='Precision–Recall trên test')
for ax in axs:ax.legend();ax.grid(alpha=.2)
fig.tight_layout();save('curves')

fig,ax=plt.subplots(figsize=(8,4.5))
for v,name in [(0,'Không tiểu đường'),(1,'Tiểu đường')]: ax.hist(pe[ye.to_numpy()==v],bins=30,alpha=.55,label=name,density=True)
ax.set(xlabel='Xác suất dự đoán',ylabel='Mật độ');ax.legend();save('probability_distribution')

# %% [markdown]
# ## 9. Phân tích Odds Ratio và khoảng tin cậy 95%
# Mô hình Statsmodels riêng trên training. Biến liên tục chuẩn hóa; nhóm tham chiếu Female và No Info. Diễn giải thận trọng vì quasi-separation.

# %%
import statsmodels.formula.api as smf
train_stats=xt.copy();train_stats['diabetes']=yt.values
from sklearn.preprocessing import StandardScaler
import statsmodels.formula.api as smf

train_stats_scaled = train_stats.copy()

continuous_cols = [
    'age', 'bmi', 'HbA1c_level', 'blood_glucose_level'
]

scaler_sm = StandardScaler()

train_stats_scaled[continuous_cols] = scaler_sm.fit_transform(
    train_stats_scaled[continuous_cols]
)

formula_scaled = (
    'diabetes ~ age + hypertension + heart_disease + bmi '
    '+ HbA1c_level + blood_glucose_level '
    '+ C(gender) + C(smoking_history)'
)

result_scaled = smf.logit(
    formula=formula_scaled,
    data=train_stats_scaled
).fit(method='lbfgs', maxiter=2000, disp=False)

print(result_scaled.summary())
print("\nMô hình hội tụ:", result_scaled.mle_retvals['converged'])
import numpy as np
import pandas as pd

or_table = pd.DataFrame({
    'Coefficient': result_scaled.params,
    'Odds Ratio': np.exp(result_scaled.params),
    'CI Lower': np.exp(result_scaled.conf_int()[0]),
    'CI Upper': np.exp(result_scaled.conf_int()[1]),
    'P-value': result_scaled.pvalues
})

print(or_table.round(4))
or_table.to_csv(O/'odds_ratio.csv')
import numpy as np
import pandas as pd

# Xác suất dự đoán từ mô hình Statsmodels
train_prob_sm = result_scaled.predict(train_stats_scaled)

print("Số lượng xác suất gần 0:",
      (train_prob_sm < 1e-6).sum())

print("Số lượng xác suất gần 1:",
      (train_prob_sm > 1 - 1e-6).sum())

print("Tỷ lệ xác suất nằm trong khoảng (0, 1):",
      ((train_prob_sm > 1e-6) &
       (train_prob_sm < 1 - 1e-6)).mean())
print("Phân vị xác suất dự đoán:")
print(train_prob_sm.quantile(
    [0, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1]
))

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Tính Odds Ratio và khoảng tin cậy 95%
or_values = np.exp(result_scaled.params)
ci = np.exp(result_scaled.conf_int())

or_df = pd.DataFrame({
    'OR': or_values,
    'CI_lower': ci[0],
    'CI_upper': ci[1]
})

# Bỏ hệ số chặn và nhóm giới tính Other
or_df = or_df.drop(
    index=['Intercept', 'C(gender)[T.Other]'],
    errors='ignore'
)

# Đổi tên biến sang tiếng Việt
labels = {
    'C(gender)[T.Male]': 'Nam so với nữ',
    'C(smoking_history)[T.current]': 'Hút thuốc hiện tại',
    'C(smoking_history)[T.ever]': 'Từng hút thuốc',
    'C(smoking_history)[T.former]': 'Đã từng hút thuốc',
    'C(smoking_history)[T.never]': 'Chưa từng hút thuốc',
    'C(smoking_history)[T.not current]': 'Hiện không hút thuốc',
    'age': 'Tuổi (tăng 1 độ lệch chuẩn)',
    'hypertension': 'Tăng huyết áp',
    'heart_disease': 'Bệnh tim',
    'bmi': 'BMI (tăng 1 độ lệch chuẩn)',
    'HbA1c_level': 'HbA1c (tăng 1 độ lệch chuẩn)',
    'blood_glucose_level': 'Đường huyết (tăng 1 độ lệch chuẩn)'
}

or_df['Label'] = [
    labels.get(index, index) for index in or_df.index
]

# Sắp xếp theo OR
or_df = or_df.sort_values('OR')

plt.figure(figsize=(10, 7))

y_pos = np.arange(len(or_df))

plt.errorbar(
    or_df['OR'],
    y_pos,
    xerr=[
        or_df['OR'] - or_df['CI_lower'],
        or_df['CI_upper'] - or_df['OR']
    ],
    fmt='o',
    capsize=4
)

plt.axvline(
    x=1,
    color='red',
    linestyle='--',
    label='OR = 1'
)

plt.yticks(y_pos, or_df['Label'])
plt.xscale('log')
plt.xlabel('Odds Ratio (thang log)')
plt.ylabel('Các biến')
plt.title('Odds Ratio và khoảng tin cậy 95%')
plt.legend()
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()

save('odds_ratio_chart')

# %% [markdown]
# ## 10. Hiệu chuẩn xác suất
# 10 khoảng bằng nhau; đánh giá Brier và Log Loss trên test đầy đủ.

# %%
fig,ax=plt.subplots(figsize=(7,4.8))
for n,p in [('Gốc',pe),('Cân bằng',pb)]:
 a,b=calibration_curve(ye,p,n_bins=10,strategy='uniform');ax.plot(b,a,'o-',label=n)
ax.plot([0,1],[0,1],'--',color='gray');ax.set(xlabel='Xác suất dự đoán trung bình',ylabel='Tỷ lệ dương tính thực tế',title='Biểu đồ hiệu chuẩn: 10 khoảng bằng nhau');ax.legend();save('calibration')

# %% [markdown]
# ## 11. Bootstrap phân tầng 500 lần
# Lấy mẫu lại theo từng lớp, giữ nguyên mô hình và ngưỡng; khoảng tin cậy percentile 95%.

# %%
rng=np.random.default_rng(42);ids=[np.where(np.array(ye)==v)[0] for v in [0,1]];cis={}
for n,t in [('Mặc định',.5),('Tối đa F1',tf),('Recall ≥ 80% (val)',tr)]:
 vals=[]
 for _ in range(500):
  ix=np.concatenate([rng.choice(i,len(i),replace=True) for i in ids]);v=metrics(np.array(ye)[ix],pe[ix],t);vals.append([v[k] for k in ['precision','recall','f1']])
 cis[n]=np.quantile(vals,[.025,.975],axis=0).tolist()

ci_table=pd.DataFrame([dict(method=name,metric=k,lower_95=v[0][i],upper_95=v[1][i]) for name,v in cis.items() for i,k in enumerate(['precision','recall','f1'])])
ci_table.to_csv(O/'bootstrap_ci.csv',index=False);print(ci_table.round(4).to_string(index=False))

# %% [markdown]
# ## 12. Test cân bằng 1:1
# Giữ toàn bộ ca dương tính, lấy ngẫu nhiên không hoàn lại số ca âm tính bằng nhau. Không huấn luyện lại; kiểm tra TP và FN không đổi.

# %%
# Balanced evaluation subset: all original held-out positives + equally many random negatives.
neg_ids=ye[ye==0].sample(n=int((ye==1).sum()),random_state=42).index
balanced_ids=ye[ye==1].index.append(neg_ids)
balanced_ids=pd.Series(balanced_ids).sample(frac=1,random_state=42).to_numpy()
pos=ye.index.get_indexer(balanced_ids)
yb=ye.loc[balanced_ids]
assert len(set(xt.index)&set(balanced_ids))==0
assert len(set(xv.index)&set(balanced_ids))==0
assert yb.value_counts().nunique()==1
assert set(ye[ye==1].index)==set(yb[yb==1].index)
br={n:metrics(yb,p[pos],t) for n,p,t in [('Mặc định',pe,.5),('Tối đa F1',pe,tf),('Recall ≥ 80% (val)',pe,tr),('Trọng số cân bằng',pb,.5)]}
for n,v in br.items():
    v['balanced_accuracy']=(v['recall']+v['specificity'])/2
    assert v['TP']==res[n]['TP'] and v['FN']==res[n]['FN']
bs={n:dict(ROC_AUC=roc_auc_score(yb,p[pos]),AP=average_precision_score(yb,p[pos]),Brier=brier_score_loss(yb,p[pos]),LogLoss=log_loss(yb,p[pos])) for n,p in [('Gốc',pe),('Cân bằng',pb)]}
balanced_summary={'n_per_class':int((yb==1).sum()),'full_n':len(ye),'full_positive':int((ye==1).sum()),'full_negative':int((ye==0).sum()),'test_balanced':br,'scores_balanced':bs,'threshold_F1':tf,'threshold_recall':tr,'versions':{'sklearn':__import__('sklearn').__version__}}
pd.DataFrame(br).T.to_csv(O/'balanced_metrics.csv')
pd.DataFrame({'row_id':balanced_ids,'diabetes':yb.to_numpy(),'probability':pe[pos],'prediction_t05':(pe[pos]>=.5).astype(int),'prediction_recall':(pe[pos]>=tr).astype(int)}).to_csv(O/'balanced_test_predictions.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(10,4.3))
for ax,title,counts in zip(axs,['Test đầy đủ','Test cân bằng'],[[int((ye==0).sum()),int((ye==1).sum())],[len(yb)//2]*2]):
    ax.bar(['Không tiểu đường','Tiểu đường'],counts,color=['#176580','#D48343']);ax.set(title=title,ylabel='Số quan sát')
    for j,c in enumerate(counts):ax.text(j,c,str(c),ha='center',va='bottom')
    ax.set_ylim(0,max(counts)*1.18)
fig.tight_layout();save('balanced_distribution')
fig,axs=plt.subplots(1,2,figsize=(10,4.2))
for ax,n in zip(axs,['Mặc định','Recall ≥ 80% (val)']):
    v=br[n];cm=np.array([[v['TN'],v['FP']],[v['FN'],v['TP']]])
    ax.imshow(cm,cmap='Blues');ax.set(title=f"Test cân bằng, ngưỡng {v['threshold']:.2f}",xlabel='Nhãn dự đoán',ylabel='Nhãn thực tế',xticks=[0,1],yticks=[0,1])
    for i in range(2):
        for j in range(2):ax.text(j,i,str(cm[i,j]),ha='center',va='center',color='white' if cm[i,j]>cm.max()/2 else 'black',fontsize=14)
fig.tight_layout();save('balanced_cm')
json.dump(balanced_summary,open(O/'balanced_summary.json','w',encoding='utf8'),ensure_ascii=False,indent=2)
print('BALANCED SUMMARY');print(json.dumps(balanced_summary,ensure_ascii=False,indent=2))

# %% [markdown]
# ## 13. Đối chiếu kết quả và lưu bảng tổng hợp

# %%
final_df=pd.DataFrame([dict(method=name,test=split,**v) for name in res for split,v in [('Đầy đủ',res[name]),('Cân bằng',br[name])]])
final_df['balanced_accuracy']=(final_df.recall+final_df.specificity)/2
final_df.to_csv(O/'comparison_full_balanced.csv',index=False);print(final_df.round(4).to_string(index=False))
reference={'Mặc định':(13018,132,432,840),'Tối đa F1':(13007,143,428,844),'Recall ≥ 80% (val)':(12187,963,214,1058),'Trọng số cân bằng':(11671,1479,145,1127)}
for name,expected_cm in reference.items():
    observed=tuple(res[name][k] for k in ['TN','FP','FN','TP'])
    print(name,'KHỚP' if observed==expected_cm else 'KHÁC báo cáo',observed,'; báo cáo:',expected_cm)
summary=dict(n_raw=len(df_raw),n_clean=len(df),counts=df.diabetes.value_counts().to_dict(),threshold_F1=tf,threshold_recall=tr,test=res,scores=score,CI=cis,test_balanced=br,versions=versions)
with open(O/'results.json','w',encoding='utf8') as f:json.dump(summary,f,ensure_ascii=False,indent=2)
print('Kết quả lưu tại:',O.resolve())

# %% [markdown]
# Nguồn: [Diabetes Prediction Dataset – Kaggle](https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset). Dữ liệu thứ cấp; mô hình chưa được kiểm định độc lập và không thay thế chẩn đoán y khoa.
