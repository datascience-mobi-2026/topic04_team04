from config import PRCD, RAW, RESULTS, ROOT, DATEN, AUSGABE

print("ROOT:   ", ROOT)
print("RAW:    ", RAW)
print("PRCD:   ", PRCD)
print("RESULTS:", RESULTS)

print("\nChecks:")
print("ROOT existiert:   ", ROOT.exists())
print("config.py da:     ", (ROOT / "config.py").exists())
print("RAW ist Ordner:   ", RAW.is_dir())
print("PRCD ist Ordner:  ", PRCD.is_dir())
print("RESULTS ist Ordner:", RESULTS.is_dir())