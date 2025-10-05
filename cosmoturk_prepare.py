import pandas as pd
import numpy as np

# 1) CSV yolu
p = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka\data\pscomppars.csv"

# 2) Yorum satırlarını atlayarak oku
raw = pd.read_csv(p, comment='#', low_memory=False)

# 3) Kütle sütunu hangi isimde? (bazı setlerde pl_bmasse, bazılarında pl_masse)
mass_col = None
if 'pl_bmasse' in raw.columns:
    mass_col = 'pl_bmasse'
elif 'pl_masse' in raw.columns:
    mass_col = 'pl_masse'
else:
    raise ValueError("Ne 'pl_bmasse' ne de 'pl_masse' sütunu bulundu. İndirilen tabloda kütle (Dünya kütlesi) sütununu görünür yaptığından emin ol.")

# 4) Gerekli sütunları seç ve standart isimlere çevir
need = ['pl_name', 'pl_rade', mass_col, 'pl_orbsmax', 'st_teff', 'st_rad']
missing = [c for c in need if c not in raw.columns]
print("Eksik sütunlar:", missing)  # boş liste beklenir

df = (raw[need]
      .rename(columns={
          'pl_name': 'name',
          'pl_rade': 'radius_earth',
          mass_col:  'mass_earth',
          'pl_orbsmax': 'a_AU',
          'st_teff': 'star_temp',
          'st_rad': 'star_radius_sun'
      }))

# 5) Sayısal alanları sayıya çevir (± gibi metinleri temizle)
for c in ['radius_earth','mass_earth','a_AU','star_temp','star_radius_sun']:
    df[c] = pd.to_numeric(df[c], errors='coerce')

# 6) Zorunlu sütunlarda NaN olan satırları at
df = df.dropna(subset=['radius_earth','mass_earth','a_AU','star_temp','star_radius_sun']).reset_index(drop=True)

print(df.head())
print("Temiz tablo boyutu:", df.shape)
