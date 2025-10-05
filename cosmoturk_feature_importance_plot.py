import os, pandas as pd
import matplotlib.pyplot as plt

BASE = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
FI   = os.path.join(BASE, "outputs", "feature_importances.csv")
OUT  = os.path.join(BASE, "outputs", "feature_importances.png")

df = pd.read_csv(FI).sort_values("importance", ascending=True)
plt.figure(figsize=(6,4))
plt.barh(df["feature"], df["importance"])
plt.xlabel("Önem")
plt.title("Özellik Önemleri (RandomForest)")
plt.tight_layout()
plt.savefig(OUT, dpi=160)
plt.close()
print("Kaydedildi:", OUT)
