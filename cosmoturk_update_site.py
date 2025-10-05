# cosmoturk_update_site.py
import os, re, json, pandas as pd

BASE  = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
OUT   = os.path.join(BASE, "outputs")
INDEX = os.path.join(BASE, "design", "index.html")

# Toplam ve aday
df = pd.read_csv(os.path.join(OUT, "cosmoturk_results.csv"))
total = len(df)
cands = int((df["ESI"] >= 0.80).sum())

# Doğruluk
acc_text = "—"
metrics_p = os.path.join(OUT, "metrics.json")
if os.path.exists(metrics_p):
    try:
        with open(metrics_p, "r", encoding="utf-8") as f:
            m = json.load(f)
        if "accuracy" in m:
            acc_text = f"{m['accuracy']*100:.1f}%"
    except Exception:
        pass

# HTML oku
with open(INDEX, "r", encoding="utf-8") as f:
    html = f.read()

# Güvenli regex (grup numarası karmaşasından kaçınmak için \g<1> kullanıyoruz)
html = re.sub(r'(Toplam gezegen</div>\s*<div class="value">)(.*?)(</div>)',
              r'\g<1>' + str(total) + r'\g<3>', html, flags=re.S)
html = re.sub(r'(Yaşanabilir aday</div>\s*<div class="value">)(.*?)(</div>)',
              r'\g<1>' + str(cands) + r'\g<3>', html, flags=re.S)
html = re.sub(r'(Model doğruluğu</div>\s*<div class="value">)(.*?)(</div>)',
              r'\g<1>' + acc_text + r'\g<3>', html, flags=re.S)

with open(INDEX, "w", encoding="utf-8") as f:
    f.write(html)

print("KPI güncellendi:", INDEX)
