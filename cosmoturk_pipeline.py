import os, pandas as pd, numpy as np
import matplotlib.pyplot as plt

# === Yollar ===
BASE = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
DATA = os.path.join(BASE, "data", "pscomppars.csv")          # Dosya adını farklı bıraktıysan değiştir
OUT  = os.path.join(BASE, "outputs")
os.makedirs(OUT, exist_ok=True)

# === Sabitler ===
T_SUN   = 5772.0        # K
ALBEDO  = 0.30          # Dünya benzeri varsayım
TEQ_REF = 278.5 * (1-ALBEDO)**0.25   # L=1, a=1 için ~255 K

# --- Yardımcı: ESI-benzeri yakınlık (0..1) ---
def sim_to_target(x, target):
    xr = x / target
    return 1.0 - np.abs(xr - 1.0) / (xr + 1.0)

# === 1) Oku + sütun eşle (yorum satırlarını atla) ===
raw = pd.read_csv(DATA, comment="#", low_memory=False)

mass_col = "pl_bmasse" if "pl_bmasse" in raw.columns else ("pl_masse" if "pl_masse" in raw.columns else None)
if mass_col is None:
    raise ValueError("Kütle sütunu bulunamadı (pl_bmasse / pl_masse). İndirirken Dünya kütlesi sütununu ekle.")

cols = ["pl_name", "pl_rade", mass_col, "pl_orbsmax", "st_teff", "st_rad"]
df = (raw[cols].rename(columns={
    "pl_name":"name",
    "pl_rade":"radius_earth",
    mass_col:"mass_earth",
    "pl_orbsmax":"a_AU",
    "st_teff":"star_temp",
    "st_rad":"star_radius_sun"
})).copy()

for c in ["radius_earth","mass_earth","a_AU","star_temp","star_radius_sun"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

df = df.dropna(subset=["radius_earth","mass_earth","a_AU","star_temp","star_radius_sun"])
df = df[(df["a_AU"]>0) & (df["star_temp"]>0) & (df["star_radius_sun"]>0)].reset_index(drop=True)

# === 2) Türetilenler: Yıldız parlaklığı, gezegen flux, denge sıcaklığı ===
L_rel = (df["star_radius_sun"]**2) * (df["star_temp"]/T_SUN)**4      # Yıldız parlaklığı / L_sun
df["stellar_flux_rel"] = L_rel / (df["a_AU"]**2)                     # Gezegen konumundaki ışınım / Dünya
df["Teq_K"] = 278.5 * (L_rel**0.25) / np.sqrt(df["a_AU"]) * ((1-ALBEDO)**0.25)  # ~255K referanslı

# === 3) ESI-benzeri skor (yarıçap, kütle, Teq) ===
sim_r = sim_to_target(df["radius_earth"], 1.0)
sim_m = sim_to_target(df["mass_earth"],   1.0)
sim_t = sim_to_target(df["Teq_K"],        TEQ_REF)

# 0..1 aralığına sıkıştır
sim_r = sim_r.clip(0,1); sim_m = sim_m.clip(0,1); sim_t = sim_t.clip(0,1)

df["ESI"] = (sim_r * sim_m * sim_t) ** (1/3)    # eşit ağırlıklı geometrik ortalama
df["label"] = (df["ESI"] >= 0.80).astype(int)   # 0.80 ve üstü -> yaşanabilir aday (basit kural)

# === 4) Özet + Kaydet ===
total = len(df)
cands = int(df["label"].sum())
print(f"Toplam kayıt: {total} | Yaşanabilir aday: {cands}")

save_cols = ["name","radius_earth","mass_earth","a_AU","star_temp","star_radius_sun",
             "stellar_flux_rel","Teq_K","ESI","label"]
df[save_cols].to_csv(os.path.join(OUT, "cosmoturk_results.csv"), index=False)

top = (df[df["label"]==1]
       .sort_values("ESI", ascending=False)
       .head(50))[save_cols]
top.to_csv(os.path.join(OUT, "top_candidates.csv"), index=False)
print("Kaydedildi:", os.path.join(OUT, "cosmoturk_results.csv"))
print("Kaydedildi:", os.path.join(OUT, "top_candidates.csv"))

# === 5) Grafikler ===
plt.figure(figsize=(8,6))
sc = plt.scatter(df["radius_earth"], df["mass_earth"], c=df["ESI"], alpha=0.8)
plt.xlim(left=0)
plt.yscale("log")                 # kütlelerde geniş aralık var
plt.xlabel("Gezegen Yarıçapı (R⊕)")
plt.ylabel("Gezegen Kütlesi (M⊕) [log]")
plt.title("R vs M (renk = ESI)")
plt.colorbar(sc, label="ESI")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "scatter_radius_mass.png"), dpi=160)
plt.close()

plt.figure(figsize=(8,6))
sc2 = plt.scatter(df["a_AU"], df["Teq_K"], c=df["ESI"], alpha=0.8)
plt.xscale("log")
plt.xlabel("Yarı Büyük Eksen a (AU) [log]")
plt.ylabel("Denge Sıcaklığı Teq (K)")
plt.title("a vs Teq (renk = ESI)")
plt.colorbar(sc2, label="ESI")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "scatter_temp_axis.png"), dpi=160)
plt.close()

print("Grafikler kaydedildi:", os.path.join(OUT, "scatter_radius_mass.png"))
print("Grafikler kaydedildi:", os.path.join(OUT, "scatter_temp_axis.png"))
