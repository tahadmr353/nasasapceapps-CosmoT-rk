# cosmoturk_model.py
import os, json, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

BASE = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
OUT  = os.path.join(BASE, "outputs")
INP  = os.path.join(OUT, "cosmoturk_results.csv")

df = pd.read_csv(INP)

features = ["radius_earth","mass_earth","a_AU","star_temp","star_radius_sun","stellar_flux_rel","Teq_K"]
X = df[features].values
y = (df["ESI"] >= 0.80).astype(int).values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

rf = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)

acc = accuracy_score(y_test, y_pred)

# Rapor ve önemler
with open(os.path.join(OUT, "model_report.txt"), "w", encoding="utf-8") as f:
    f.write(classification_report(y_test, y_pred))

imp = pd.DataFrame({"feature": features, "importance": rf.feature_importances_})
imp.sort_values("importance", ascending=False)\
   .to_csv(os.path.join(OUT, "feature_importances.csv"), index=False)

# KPI için metrik dosyası
with open(os.path.join(OUT, "metrics.json"), "w", encoding="utf-8") as f:
    json.dump({"accuracy": float(acc)}, f)

print(f"Doğruluk: {acc:.3f}")
