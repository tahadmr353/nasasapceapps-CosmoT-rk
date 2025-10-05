# run_all.py
import os, sys, subprocess

BASE = r"C:\Users\Taha Demir\OneDrive\Masaüstü\gezegen_yapayzeka"
PY   = sys.executable

def run(name):
    path = os.path.join(BASE, name)
    print(f"\n=== Çalışıyor: {name} ===")
    r = subprocess.run([PY, path], cwd=BASE)
    if r.returncode != 0:
        raise SystemExit(f"Hata: {name} (kod {r.returncode})")
    print(f"✓ Tamam: {name}")

if __name__ == "__main__":
    # 1) CSV → türetilenler + ESI + grafikleri üret
    run("cosmoturk_pipeline.py")
    # 2) Modeli eğit → metrics.json, feature_importances.csv, model_report.txt
    run("cosmoturk_model.py")
    # 3) Özellik önemleri görseli
    run("cosmoturk_feature_importance_plot.py")
    # 4) En iyi 20 tablo
    run("cosmoturk_export_table.py")
    # 5) KPI'ları (Toplam/Aday/Doğruluk) sayfaya yaz
    run("cosmoturk_update_site.py")
    print("\nHepsi tamam ✅  'design\\index.html' sayfasını Ctrl+F5 ile yenileyin.")
