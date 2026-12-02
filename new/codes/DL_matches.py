import csv
import glob
import os
import pandas as pd

dl_matches = []

for info_path in glob.glob(os.path.join("ipl_csv2", "*_info.csv")):
  meta = {}
  with open(info_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
      # Standard Cricsheet info rows look like: info, season, 2023  (or key, val)
      if len(row) >= 3 and row[0] == "info":
        key, val = row[1].strip(), row[2].strip()
        meta.setdefault(key, []).append(val)
      elif len(row) >= 2:
        key, val = row[0].strip(), row[1].strip()
        meta.setdefault(key, []).append(val)

  methods = meta.get("method", [])
  if any("D/L" in m for m in methods):
    match_id = os.path.basename(info_path).replace("_info.csv", "")
    dl_matches.append({
        "match_id": match_id,
        "season": ", ".join(meta.get("season", [])),
        "date": ", ".join(meta.get("date", [])),
        "teams": " vs ".join(meta.get("team", [])),
        "winner": ", ".join(meta.get("winner", [])),
        "method": ", ".join(methods),
    })

df_dl = pd.DataFrame(dl_matches)

# Sort chronologically by date when parseable
df_dl["_sort_date"] = pd.to_datetime(df_dl["date"], errors="coerce")
df_dl = df_dl.sort_values(["_sort_date", "match_id"]).drop(columns=["_sort_date"]).reset_index(drop=True)

df_dl.to_csv("dl_matches_from_info_csv.csv", index=False)

print(f"\nFound {len(df_dl)} D/L matches:\n")
print(df_dl[["date", "teams", "season", "winner", "match_id"]].to_string(index=True))