from pathlib import Path
import shutil
import kagglehub
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

RAW.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

filename = "diabetes_prediction_dataset.csv"
raw_file = RAW / filename

# Tai du lieu goc tu Kaggle
if not raw_file.exists():
    path = Path(kagglehub.dataset_download(
        "iammustafatz/diabetes-prediction-dataset"
    ))

    shutil.copy2(path / filename, raw_file)

# Doc du lieu
df = pd.read_csv(raw_file)

print("Du lieu ban dau:", df.shape)

# Kiem tra kich thuoc du lieu
assert df.shape == (100000, 9), "Sai kich thuoc du lieu goc"

# Loai bo ban ghi trung lap
df_clean = df.drop_duplicates().reset_index(drop=True)

assert len(df_clean) == 96146, "Sai so luong mau sau lam sach"

# Luu du lieu da lam sach
output = PROCESSED / "diabetes_cleaned.csv"
df_clean.to_csv(output, index=False)

print("Du lieu sau lam sach:", df_clean.shape)
print(df_clean["diabetes"].value_counts())
print("Da luu:", output)
