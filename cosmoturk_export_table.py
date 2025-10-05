import os, pandas as pd

BASE = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
TOP  = os.path.join(BASE, "outputs", "top_candidates.csv")
HTM  = os.path.join(BASE, "outputs", "top20.html")

df = pd.read_csv(TOP).head(20)
cols = ["name","radius_earth","mass_earth","Teq_K","ESI"]
exists = [c for c in cols if c in df.columns]
tbl_html = df[exists].to_html(index=False, border=0, table_id="tbl", escape=False)

html = f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Top 20</title>
<style>
  :root {{
    --bg:#0b1020; --panel:#141a2d; --text:#e8edff; --muted:#a5b0d6; --border:#232b47; --head:#1a2242;
  }}
  html,body {{
    margin:0; background:var(--bg); color:var(--text);
    font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Arial, sans-serif;
  }}
  #tbl {{
    width:100%; border-collapse:collapse; background:transparent; color:var(--text);
  }}
  #tbl thead th {{
    position:sticky; top:0; z-index:2;
    background:var(--head); color:#cfd6ff; text-align:left;
    padding:10px; border-bottom:1px solid var(--border);
  }}
  #tbl td {{
    padding:10px; border-bottom:1px solid var(--border);
  }}
  #tbl tr:nth-child(even) td {{ background:var(--panel); }}
  #tbl tr:hover td {{ background:#1c2545; }}
</style>
</head>
<body>
{tbl_html}
</body>
</html>"""

os.makedirs(os.path.dirname(HTM), exist_ok=True)
with open(HTM, "w", encoding="utf-8") as f:
    f.write(html)

print("HTML tablo yazıldı:", HTM)
