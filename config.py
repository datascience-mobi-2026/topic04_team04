from pathlib import Path

# Hier die Ordnerstruktur definieren
ROOT    = Path(__file__).resolve().parent
RAW   = ROOT / "raw"
PRCD = ROOT / "prcd"
RESULTS    = ROOT / "results"

# Das sollte Ordner automatisch anlegen, falls sie fehlen
RESULTS.mkdir(exist_ok=True)
RAW.mkdir(exist_ok=True)
PRCD.mkdir(exist_ok=True)
ROOT.mkdir(exist_ok=True)