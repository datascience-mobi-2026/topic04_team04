from pathlib import Path

# define the structure for folders
ROOT    = Path(__file__).resolve().parent
RAW   = ROOT / "raw"
PRCD = ROOT / "prcd"
PLOTS = ROOT / "plots"

# if folders should be missing, this automatically creates them
PLOTS.mkdir(exist_ok=True)
RAW.mkdir(exist_ok=True)
PRCD.mkdir(exist_ok=True)
ROOT.mkdir(exist_ok=True)
