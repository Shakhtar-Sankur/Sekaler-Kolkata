"""Collect the per-map fits in tools/gcps/*.fit.json into data/maps.json, oldest first.
Usage (from the repository root): python3 tools/build_maps.py"""
import glob, json
fits = sorted((json.load(open(p)) for p in glob.glob("tools/gcps/*.fit.json")), key=lambda f: f["year"])
json.dump(fits, open("data/maps.json", "w"), indent=1, ensure_ascii=False)
print(", ".join(f"{f['year']}: {'approximate' if f.get('approximate') else str(f['rmse_m']) + ' m'}" for f in fits))
