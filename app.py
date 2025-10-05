import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---- Ayarlar ----
CSV_PATH = r"C:\Users\Taha Demir\OneDrive\Masaüstü\exoplanets_big.csv"
st.set_page_config(page_title="Gezegen Avı • Habitability AI", layout="wide")

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df

def add_physical_features(df):
    # Güneş sabitleri
    T_sun = 5772.0
    # L/Lsun ≈ (R*/Rsun)^2 * (T*/Tsun)^4
    lum_rel = (df["star_radius"]**2) * (df["star_temp"]/T_sun)**4
    # S/S⊕ = (L/Lsun) / (a/AU)^2  (varsa semi_major_axis_au)
    if "semi_major_axis_au" in df.columns:
        df["stellar_flux_rel"] = lum_rel / (df["semi_major_axis_au"]**2)
    else:
        df["stellar_flux_rel"] = lum_rel * np.nan  # yoksa NaN
    # Teq ≈ 278 * (S/S⊕)^(1/4)
    df["Teq_K"] = 278.0 * np.power(np.clip(df["stellar_flux_rel"], 1e-12, None), 0.25)
    return df

def train_model(df, esi_thresh=0.8):
    df = df.copy()
    df["label"] = (df["esi"] >= esi_thresh).astype(int)
    feats = ["radius_earth", "mass_earth", "semi_major_axis_au", "star_temp", "star_radius", "stellar_flux_rel", "Teq_K"]
    feats = [f for f in feats if f in df.columns]
    X = df[feats]
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y if y.nunique()==2 else None)
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    return model, feats, acc, df

# ---- Veri ----
df = load_data(CSV_PATH)
df = add_physical_features(df)

# ---- Sidebar kontroller ----
st.sidebar.header("Filtreler & Ayarlar")
esi_thresh = st.sidebar.slider("ESI eşiği (yaşanabilir = ESI ≥ eşik)", 0.50, 0.95, 0.80, 0.01)
rmin, rmax = float(df["radius_earth"].min()), float(df["radius_earth"].max())
mmin, mmax = float(df["mass_earth"].min()),   float(df["mass_earth"].max())
tmin, tmax = float(df["star_temp"].min()),    float(df["star_temp"].max())
smin, smax = float(df["star_radius"].min()),  float(df["star_radius"].max())

r_sel = st.sidebar.slider("Yarıçap R⊕ aralığı", rmin, rmax, (max(rmin,0.5), min(rmax,3.0)))
m_sel = st.sidebar.slider("Kütle M⊕ aralığı",  mmin, mmax, (max(mmin,0.1), min(mmax,10.0)))
t_sel = st.sidebar.slider("Yıldız sıcaklığı (K)", tmin, tmax, (max(tmin,2600.0), min(tmax,7500.0)))
s_sel = st.sidebar.slider("Yıldız yarıçapı R☉",   smin, smax, (max(smin,0.1), min(smax,2.0)))

# ---- Model eğit ----
model, feats, acc, df_labeled = train_model(df, esi_thresh=esi_thresh)
df_labeled = df_labeled[
    (df_labeled["radius_earth"].between(*r_sel)) &
    (df_labeled["mass_earth"].between(*m_sel)) &
    (df_labeled["star_temp"].between(*t_sel)) &
    (df_labeled["star_radius"].between(*s_sel))
].copy()

df_labeled["label"] = (df_labeled["esi"] >= esi_thresh).astype(int)
n_all = len(df)
n_cand = int((df["esi"] >= esi_thresh).sum())

# ---- Başlık & metrikler ----
st.title("🛰️ Gezegen Avı • Habitability AI")
col1, col2, col3 = st.columns(3)
col1.metric("Toplam gezegen", f"{n_all}")
col2.metric(f"Yaşanabilir aday (ESI ≥ {esi_thresh:.2f})", f"{n_cand}")
col3.metric("Test doğruluğu", f"{acc*100:.1f}%")

st.markdown("---")

# ---- En iyi adaylar tablosu ----
st.subheader("En iyi adaylar (ESI'ye göre)")
top_cand = df[df["esi"] >= esi_thresh].copy().sort_values("esi", ascending=False).head(20)
show_cols = [c for c in ["name","radius_earth","mass_earth","semi_major_axis_au","star_temp","star_radius","stellar_flux_rel","Teq_K","esi"] if c in top_cand.columns]
st.dataframe(top_cand[show_cols], use_container_width=True)

# ---- Dağılım grafiği (R vs M) ----
st.subheader("Dağılım: Yarıçap vs Kütle (renk=label)")
plt.figure()
colors = (df_labeled["label"]).astype(int)
plt.scatter(df_labeled["radius_earth"], df_labeled["mass_earth"], c=colors, alpha=0.6)
plt.xlabel("Gezegen Yarıçapı (R⊕)")
plt.ylabel("Gezegen Kütlesi (M⊕)")
plt.yscale("log") if df_labeled["mass_earth"].max() > 20 else None
st.pyplot(plt.gcf())

# ---- Özellik önemleri ----
st.subheader("Özellik önem sıralaması (Random Forest)")
importances = model.feature_importances_
imp_sorted = sorted(zip(feats, importances), key=lambda x: x[1], reverse=True)
for name, val in imp_sorted:
    st.write(f"- {name}: {val:.3f}")

# ---- Yeni gezegen tahmini ----
st.sidebar.markdown("---")
st.sidebar.subheader("🧪 Yeni gezegen tahmini")
nr = st.sidebar.slider("Yarıçap R⊕", 0.5, 5.0, 1.0, 0.01)
nm = st.sidebar.slider("Kütle M⊕",   0.1, 20.0, 1.0, 0.01)
na = st.sidebar.slider("Yarı-büyük eksen a (AU)", 0.02, 3.0, 1.0, 0.01)
nt = st.sidebar.slider("Yıldız sıcaklığı (K)", 2600.0, 7500.0, 5772.0, 1.0)
ns = st.sidebar.slider("Yıldız yarıçapı (R☉)", 0.1, 2.0, 1.0, 0.01)

# Türetilenler
lum_rel = (ns**2) * (nt/5772.0)**4
srel = lum_rel / (na**2)
teq = 278.0 * (max(srel, 1e-12)**0.25)

# Girdi vektörü
feat_vals = {"radius_earth": nr, "mass_earth": nm, "semi_major_axis_au": na,
             "star_temp": nt, "star_radius": ns}
if "stellar_flux_rel" in feats:
    feat_vals["stellar_flux_rel"] = srel
if "Teq_K" in feats:
    feat_vals["Teq_K"] = teq

X_new = pd.DataFrame([feat_vals])[feats]
pred = model.predict(X_new)[0]
proba = model.predict_proba(X_new)[0][1] if hasattr(model, "predict_proba") else float(pred)

st.sidebar.write(f"**Teq (K):** {teq:.1f}")
st.sidebar.write(f"**S/S⊕:** {srel:.2f}")
st.sidebar.success(f"Tahmin: {'Yaşanabilir (1)' if pred==1 else 'Değil (0)'} | Olasılık: {proba:.2f}")
