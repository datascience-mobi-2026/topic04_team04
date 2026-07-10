from pathlib import Path

# Hier die Ordnerstruktur definieren
ROOT    = Path(__file__).resolve().parent
RAW   = ROOT / "raw"
PRCD = ROOT / "prcd"
PLOTS = ROOT / "plots"

# Das sollte Ordner automatisch anlegen, falls sie fehlen
PLOTS.mkdir(exist_ok=True)
RAW.mkdir(exist_ok=True)
PRCD.mkdir(exist_ok=True)
ROOT.mkdir(exist_ok=True)