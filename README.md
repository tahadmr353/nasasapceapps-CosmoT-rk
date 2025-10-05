# CosmoTürk — Gezegen Avı için Yapay Zeka (Demo)

Bu depo; NASA **PSCompPars** verisi ile *örnek bir boru hattı* (pipeline) kurarak
denge sıcaklığı (**Teq**), yıldız akısı ve **ESI-benzeri skor** üretir; basit bir
RandomForest modeli ile doğruluk hesaplar ve her şeyi bir **demo arayüzüne**
(`design/index.html`) yazar. Yarışma sonrası bu akış **insansız araç** (kamera +
LiDAR + sensör) verileriyle gerçek zamana uyarlanacaktır.

> **Durum:** Demo • v0.1  
> **Ad:** CosmoTürk

---

## Klasör Yapısı

```
gezegen_yapayzeka/
├─ data/
│  └─ pscomppars.csv
├─ outputs/
│  ├─ cosmoturk_results.csv
│  ├─ top_candidates.csv
│  ├─ top20.html
│  ├─ scatter_radius_mass.png
│  ├─ scatter_temp_axis.png
│  ├─ model_report.txt
│  ├─ feature_importances.csv
│  ├─ feature_importances.png
│  └─ metrics.json
├─ design/
│  ├─ index.html
│  ├─ cosmoturk_theme.css
│  └─ cosmoturk.logo.jpg
├─ cosmoturk_pipeline.py
├─ cosmoturk_model.py
├─ cosmoturk_feature_importance_plot.py
├─ cosmoturk_export_table.py
├─ cosmoturk_update_site.py
├─ run_all.py
└─ run_all.bat
```

## Gereksinimler
- Python 3.8+
- `pip install pandas numpy matplotlib scikit-learn`

## Veriyi İndirme — PSCompPars
1. NASA Exoplanet Archive → **PSCompPars**
2. **Tabloyu İndir** → **CSV Formatı**
3. Görünür sütunlar: `pl_name`, `pl_rade`, (`pl_bmasse` veya `pl_masse`), `pl_orbsmax`, `st_teff`, `st_rad`
4. `data/pscomppars.csv` olarak kaydet

## Kurulum & Çalıştırma
**Tek tuş:** `run_all.bat`  veya  `python run_all.py`

**Adım adım:**
```
python cosmoturk_pipeline.py
python cosmoturk_model.py
python cosmoturk_feature_importance_plot.py
python cosmoturk_export_table.py
python cosmoturk_update_site.py
```

## Üretilen Çıktılar
- `outputs/cosmoturk_results.csv`
- `outputs/top_candidates.csv`
- `outputs/top20.html`
- `outputs/scatter_radius_mass.png`
- `outputs/scatter_temp_axis.png`
- `outputs/model_report.txt`
- `outputs/feature_importances.csv` + `feature_importances.png`
- `outputs/metrics.json`

## Demo Arayüzü
- KPI’lar (Toplam/Aday/Doğruluk) — `cosmoturk_update_site.py` yazar.
- Görseller ve En İyi 20 Aday tablosu (iframe).
- Logo: `design/cosmoturk.logo.jpg` değiştirilebilir.

## Sorun Giderme
- Doğruluk boşsa: önce `cosmoturk_model.py` (metrics.json üretmeli).
- Tablo siyahsa: `cosmoturk_export_table.py` güncel sürümü çalıştır.
- CSV sütunları yoksa: indirmede gerekli sütunları görünür yap.

## Lisans ve Atıf
- Veri: NASA Exoplanet Archive — PSCompPars
- Kod: demo amaçlı; uygun bir açık kaynak lisansı ile kullanılabilir
