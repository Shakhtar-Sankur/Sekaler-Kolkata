"""Fit an affine transform from map pixels to longitude/latitude using ground control points
(landmarks visible on both the old map and today's city), report the error, and write the
image's four corners for the viewer. Usage: python3 georef.py gcps/<year>.json"""
import json, math, sys
import numpy as np
from PIL import Image
g = json.load(open(sys.argv[1])); W, H = Image.open(g["image"]).size
lat0 = math.radians(22.57); mx = 111320 * math.cos(lat0); my = 110574       # metres per degree
P = np.array([[p["px"], p["py"], 1.0] for p in g["points"]])
E = np.array([(p["lon"] - 88.35) * mx for p in g["points"]]); N = np.array([(p["lat"] - 22.57) * my for p in g["points"]])
ce, *_ = np.linalg.lstsq(P, E, rcond=None); cn, *_ = np.linalg.lstsq(P, N, rcond=None)
res = np.hypot(P @ ce - E, P @ cn - N)
def ll(x, y): return [round(88.35 + (np.array([x, y, 1]) @ ce) / mx, 7), round(22.57 + (np.array([x, y, 1]) @ cn) / my, 7)]
corners = [ll(0, 0), ll(W, 0), ll(W, H), ll(0, H)]                           # TL, TR, BR, BL as MapLibre expects
scale = math.sqrt(abs(ce[0] * cn[1] - ce[1] * cn[0])); rot = math.degrees(math.atan2(cn[0], ce[0]))
# leave-one-out check: how far is each landmark from where the other landmarks put it?
loo = []
for i in range(len(P)):
    m = np.ones(len(P), bool); m[i] = False
    a, *_ = np.linalg.lstsq(P[m], E[m], rcond=None); b, *_ = np.linalg.lstsq(P[m], N[m], rcond=None)
    loo.append(float(np.hypot(P[i] @ a - E[i], P[i] @ b - N[i])))
for p, r, l in zip(g["points"], res, loo): print(f"  {p['name'][:34]:36} fit {r:6.1f} m   left-out {l:6.1f} m")
out = {"year": g["year"], "image": g["web_image"], "corners": corners, "gcps": len(P), "rmse_m": int(round(float(np.sqrt((res**2).mean())))),
       "loo_median_m": int(round(float(np.median(loo)))), "credit_bn": g.get("credit_bn", ""), "m_per_px": round(scale, 2), "rotation_deg": round(rot, 1), "credit": g["credit"]}
print(json.dumps({k: out[k] for k in ("year", "gcps", "rmse_m", "loo_median_m", "m_per_px", "rotation_deg")}))
json.dump(out, open(sys.argv[1].replace(".json", ".fit.json"), "w"), indent=1)
