

import csv
import glob
import os

info_dir = "ipl_csv2"
methods_seen = set()
post_2017_hits = []

for path in sorted(glob.glob(os.path.join(info_dir, "*_info.csv"))):
  rows_list = []
  season = ""
  date_val = ""
  teams = []
  with open(path, "r", encoding="utf-8") as f:
    for r in csv.reader(f):
      if len(r) >= 3 and r[0].strip() == "info":
        k, v = r[1].strip(), r[2].strip()
      elif len(r) >= 2:
        k, v = r[0].strip(), r[1].strip()
      else:
        continue
      rows_list.append((k, v))
      if k == "method":
        methods_seen.add(v)
      elif k == "season":
        season = v
      elif k == "date" and not date_val:
        date_val = v
      elif k == "team" and v not in teams:
        teams.append(v)

  # Check if any info row mentions D/L or DL
  has_dl = any("D/L" in v or v.upper() == "DL" for _, v in rows_list)
  year_str = date_val[:4] if date_val else season[:4]
  if has_dl and year_str.isdigit() and int(year_str) >= 2018:
    post_2017_hits.append((
        os.path.basename(path).replace("_info.csv", ""),
        season,
        date_val,
        " vs ".join(teams),
    ))

print("All unique 'method' values found:", sorted(methods_seen))
print(f"\nPost-2017 D/L hits ({len(post_2017_hits)}):")
for item in post_2017_hits:
  print(" ", item)