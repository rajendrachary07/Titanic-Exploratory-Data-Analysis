from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "titanic.csv")
print("Dataset shape:", df.shape)
df.info()
print(df.describe(include="all").T)
print("Missing values:\n", df.isna().sum())
print("Survival counts:\n", df["Survived"].value_counts())
