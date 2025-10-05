# CosmoTürk — Artificial Intelligence for Planet Hunting (Demo)

This repository sets up an **example pipeline** using **NASA PSCompPars** data to generate **equilibrium temperature (Teq)**, stellar flux, and an **ESI-like score**; calculates accuracy with a simple **RandomForest model**, and writes everything to a **demo interface** (`design/index.html`). After the competition, this flow will be adapted for real-time use with **unmanned vehicle** (camera + LiDAR + sensor) data.

> **Status:** Demo • v0.1  
> **Name:** CosmoTürk

---

## Folder Structure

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


---

## Requirements
- Python 3.8+
- `pip install pandas numpy matplotlib scikit-learn`

---

## Data Download — PSCompPars
1. NASA Exoplanet Archive → **PSCompPars**
2. **Download Table** → **CSV Format**
3. Visible columns: `pl_name`, `pl_rade`, (`pl_bmasse` or `pl_masse`), `pl_orbsmax`, `st_teff`, `st_rad`
4. Save as `data/pscomppars.csv`

---

## Setup & Running
**One-click:** `run_all.bat` or `python run_all.py`

**Step-by-step:**
```bash
python cosmoturk_pipeline.py
python cosmoturk_model.py
python cosmoturk_feature_importance_plot.py
python cosmoturk_export_table.py
python cosmoturk_update_site.py
