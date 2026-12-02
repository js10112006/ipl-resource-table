import math
import re
import numpy as np
import pandas as pd

matrix_df = pd.read_csv("new/final_files/IPL_DLS_Master_Matrix.csv")
u_vals = matrix_df["u"].astype(float).values
order = np.argsort(u_vals)
u_sorted = u_vals[order]


def get_R(u, w):
  col = f"wckt {int(w)}"
  r_sorted = matrix_df[col].astype(float).values[order]
  return float(np.interp(u, u_sorted, r_sorted))


def over_to_dec(ov_str):
  parts = str(ov_str).split(".")
  return int(parts[0]) + (int(parts[1]) / 6.0 if len(parts) > 1 else 0.0)


# Tuple format:
# (match_id, season, fixture, mode, s1, s1_ov, chase_ov_alloc, act_runs, act_wkts, act_ov, w_lost_at_eval, official_ref, winner, margin_note)
# mode: 'target' (evaluate target at chase_ov_alloc) or 'par' (evaluate par at act_ov)
matches_23 = [
    (
        "336022",
        "2007/08",
        "DD vs KXIP",
        "par",
        118,
        "11.0",
        "8.0",
        94,
        3,
        "8.0",
        3,
        88,
        "KXIP",
        "Won by 6 runs (D/L); tgt 89 in 8 ov",
    ),
    (
        "336025",
        "2007/08",
        "KKR vs CSK",
        "par",
        149,
        "20.0",
        "8.0",
        55,
        0,
        "8.0",
        0,
        52,
        "CSK",
        "Won by 3 runs (D/L); tgt 53 in 8 ov",
    ),
    (
        "392183",
        "2009",
        "KXIP vs DD",
        "target",
        104,
        "12.0",
        "6.0",
        58,
        0,
        "4.5",
        0,
        54,
        "DD",
        "Won by 10 wkts (D/L); tgt 54 in 6 ov",
    ),
    (
        "392186",
        "2009",
        "KXIP vs KKR",
        "par",
        158,
        "20.0",
        "9.2",
        79,
        1,
        "9.2",
        1,
        68,
        "KKR",
        "Won by 11 runs (D/L); tgt 69 in 9.2 ov",
    ),
    (
        "392214",
        "2009",
        "CSK vs KXIP",
        "target",
        185,
        "18.0",
        "18.0",
        174,
        3,
        "18.0",
        0,
        187,
        "CSK",
        "Won by 12 runs (D/L); tgt 187 in 18 ov",
    ),
    (
        "501215",
        "2011",
        "CSK vs KTK",
        "target",
        131,
        "17.0",
        "17.0",
        135,
        3,
        "15.0",
        0,
        135,
        "KTK",
        "Won by 7 wkts (D/L); tgt 135 in 17 ov",
    ),
    (
        "501245",
        "2011",
        "CSK vs KKR",
        "par",
        114,
        "20.0",
        "10.0",
        61,
        2,
        "10.0",
        2,
        51,
        "KKR",
        "Won by 10 runs (D/L); tgt 52 in 10 ov",
    ),
    (
        "501255",
        "2011",
        "KKR vs RCB",
        "target",
        89,
        "13.0",
        "13.0",
        105,
        6,
        "12.3",
        0,
        102,
        "RCB",
        "Won by 4 wkts (D/L); tgt 102 in 13 ov",
    ),
    (
        "733993",
        "2014",
        "DD vs SRH",
        "target",
        143,
        "20.0",
        "5.0",
        44,
        2,
        "4.2",
        0,
        43,
        "SRH",
        "Won by 8 wkts (D/L); tgt 43 in 5 ov",
    ),
    (
        "829743",
        "2015",
        "SRH vs KKR",
        "target",
        176,
        "20.0",
        "12.0",
        101,
        4,
        "12.0",
        0,
        118,
        "SRH",
        "Won by 16 runs (D/L); tgt 118 in 12 ov",
    ),
    (
        "829807",
        "2015",
        "SRH vs RCB",
        "target",
        135,
        "11.0",
        "6.0",
        83,
        4,
        "5.5",
        0,
        81,
        "RCB",
        "Won by 6 wkts (D/L); tgt 81 in 6 ov",
    ),
    (
        "980943",
        "2016",
        "SRH vs RPS",
        "par",
        118,
        "20.0",
        "11.0",
        94,
        3,
        "11.0",
        3,
        60,
        "RPS",
        "Won by 34 runs (D/L); 11-ov par/tgt 61",
    ),
    (
        "980989",
        "2016",
        "RPS vs KKR",
        "target",
        103,
        "17.4",
        "9.0",
        66,
        2,
        "5.0",
        0,
        66,
        "KKR",
        "Won by 8 wkts (D/L); tgt 66 in 9 ov",
    ),
    (
        "980997",
        "2016",
        "DD vs RPS",
        "target",
        121,
        "20.0",
        "11.0",
        76,
        1,
        "11.0",
        0,
        58,
        "RPS",
        "Won by 19 runs (D/L); tgt 58 in 11 ov",
    ),
    (
        "980999",
        "2016",
        "RCB vs KXIP",
        "par",
        211,
        "15.0",
        "15.0",
        120,
        9,
        "14.0",
        9,
        202,
        "RCB",
        "Won by 82 runs (D/L); par/tgt 203 at 14 ov",
    ),
    (
        "1082648",
        "2017",
        "SRH vs KKR (Elim)",
        "target",
        128,
        "20.0",
        "6.0",
        48,
        3,
        "5.2",
        0,
        48,
        "KKR",
        "Won by 7 wkts (D/L); tgt 48 in 6 ov",
    ),
    (
        "1136566",
        "2018",
        "RR vs DD",
        "target",
        153,
        "17.5",
        "6.0",
        60,
        4,
        "6.0",
        0,
        71,
        "RR",
        "Won by 10 runs (D/L); tgt 71 in 6 ov",
    ),
    (
        "1136578",
        "2018",
        "KKR vs KXIP",
        "target",
        191,
        "20.0",
        "13.0",
        126,
        1,
        "11.1",
        0,
        125,
        "KXIP",
        "Won by 9 wkts (D/L); tgt 125 in 13 ov",
    ),
    (
        "1136592",
        "2018",
        "DD vs RR",
        "target",
        196,
        "17.1",
        "12.0",
        146,
        5,
        "12.0",
        0,
        151,
        "DD",
        "Won by 4 runs (D/L); tgt 151 in 12 ov",
    ),
    (
        "1359476",
        "2023",
        "PBKS vs KKR",
        "par",
        191,
        "20.0",
        "16.0",
        146,
        7,
        "16.0",
        7,
        153,
        "PBKS",
        "Won by 7 runs (DLS); tgt 154 in 16 ov, par 153",
    ),
    (
        "1370353",
        "2023",
        "GT vs CSK (Final)",
        "target",
        214,
        "20.0",
        "15.0",
        171,
        5,
        "15.0",
        0,
        171,
        "CSK",
        "Won by 5 wkts (DLS); tgt 171 in 15 ov",
    ),
    (
        "1473493",
        "2025",
        "MI vs GT",
        "target",
        155,
        "20.0",
        "19.0",
        147,
        7,
        "19.0",
        0,
        147,
        "GT",
        "Won by 3 wkts (DLS); tgt 147 in 19 ov",
    ),
    (
        "1529293",
        "2026",
        "LSG vs RCB",
        "target",
        209,
        "19.0",
        "19.0",
        203,
        6,
        "19.0",
        0,
        213,
        "LSG",
        "Won by 9 runs (DLS); tgt 213 in 19 ov",
    ),
]

rows = []
print("matches_23 count:", len(matches_23))

for (
    mid,
    season,
    fix,
    mode,
    s1,
    s1_ov,
    chase_ov,
    act_r,
    act_w,
    act_ov,
    w_eval,
    off_ref,
    winner,
    note,
) in matches_23:
  clean_fix = re.sub(r"\s*\([^)]*\)", "", fix)
  team1, team2 = [t.strip() for t in clean_fix.split("vs", 1)]

  s1_dec = over_to_dec(s1_ov)
  # u is overs available/remaining: full 20 ov = 100%, shortened O1 ov = R(O1, 0)
  r1 = 100.0 if s1_dec >= 20.0 else get_R(s1_dec, 0)

  if mode == "target":
    chase_dec = over_to_dec(chase_ov)
    # Chase starts with chase_dec overs remaining -> lookup u = chase_dec directly
    u_rem = chase_dec
    r2 = 100.0 if chase_dec >= 20.0 else get_R(chase_dec, 0)
    js_val = math.floor(s1 * (r2 / r1)) + 1
    js_standing = act_r - js_val
    rpo = (js_val / chase_dec) if chase_dec > 0 else np.nan

    if act_r >= js_val:
      js_winner = team2
      js_run_margin = act_r - js_val
    else:
      js_winner = team1
      js_run_margin = js_val - act_r
  else:
    # Mid-innings stoppage: u_rem is overs left out of Team 2's 20-over allocation
    u_rem = max(0.0, 20.0 - over_to_dec(act_ov))
    r_rem = get_R(u_rem, w_eval)
    r_used = max(0.0, r1 - r_rem)
    js_val = math.floor(s1 * (r_used / r1))
    js_standing = act_r - js_val
    rpo = np.nan

    if js_standing > 0:
      js_winner = team2
      js_run_margin = js_standing
    elif js_standing < 0:
      js_winner = team1
      js_run_margin = abs(js_standing)
    else:
      js_winner = "Tie (Par)"
      js_run_margin = 0

  # Indented at the for-loop level so it runs for BOTH target and par rows
  off_standing = act_r - off_ref
  outcome_match = "Yes" if js_winner.upper() == winner.upper() else "No"

  js_mode_tag = "Target" if mode == "target" else "Par"
  js_val_fmt = f"{js_val} ({js_mode_tag})"
  off_mode_tag = "Target" if mode == "target" else "Par"
  off_val_fmt = f"{off_ref} ({off_mode_tag})"

  diff_val = js_val - off_ref
  agree_flag = "Agree" if outcome_match == "Yes" else "Flip"
  margin_comp_fmt = (
      f"JS: {js_winner} by {js_run_margin} | "
      f"Off: {winner} ({off_standing:+d} vs ref)"
  )

  rows.append({
      "Match ID": mid,
      "Season": season,
      "Match": fix,
      "Mode": mode.upper(),
      "S1": s1,
      "R1 (%)": round(r1, 3),
      "Actual State": f"{act_r}/{act_w} ({act_ov} ov)",
      "u_rem": round(u_rem, 3),
      "w_eval": w_eval,
      "JS Target / Par": js_val_fmt,
      "JS Winner": js_winner,
      "JS Run Margin": js_run_margin,
      "Official DLS Target/Par": off_val_fmt,
      "Official Runs/Margin": note,
      "Official Winner": winner,
      "JS vs Official Diff": diff_val,
      "Margin Comparison": margin_comp_fmt,
      "Outcome Agreement": agree_flag,
      "RPO (if Target)": round(rpo, 2) if not np.isnan(rpo) else "-",
  })

df_out = pd.DataFrame(rows)
df_out.to_csv("js_vs_official_23_matches.csv", index=False)

with pd.ExcelWriter("new/final_files/js_vs_official_23_matches.xlsx", engine="openpyxl") as writer:
  df_out.to_excel(writer, sheet_name="All_23_Matches", index=False)

print(df_out.to_string(index=False))
if not df_out.empty and "JS vs Official Diff" in df_out.columns:
  print(
      "\nMean (JS - Official):", round(df_out["JS vs Official Diff"].mean(), 2)
  )
  print("Median (JS - Official):", df_out["JS vs Official Diff"].median())
else:
  print("\nWarning: df_out is empty; check where rows.append(...) is placed.")