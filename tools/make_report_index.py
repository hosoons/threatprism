#!/usr/bin/env python3
"""Write reports/index.json (newest first) so the web app can offer past PDFs for download."""
import glob, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
out = {"daily": [], "weekly": []}
for p in sorted(glob.glob(os.path.join(root, "reports/daily/Daily_*.pdf")), reverse=True):
    m = re.match(r"Daily_(\d{4}-\d{2}-\d{2})\.pdf$", os.path.basename(p))
    if m: out["daily"].append({"date": m.group(1), "file": "reports/daily/" + os.path.basename(p)})
for p in sorted(glob.glob(os.path.join(root, "reports/weekly/Weekly_*.pdf")), key=lambda x: x.split("_")[-1], reverse=True):
    m = re.match(r"Weekly_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.pdf$", os.path.basename(p))
    if m: out["weekly"].append({"from": m.group(1), "to": m.group(2), "file": "reports/weekly/" + os.path.basename(p)})
with open(os.path.join(root, "reports/index.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"report index: {len(out['daily'])} daily, {len(out['weekly'])} weekly")
