import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load CSV Files
df_model = pd.read_csv("new/final_files/IPL_DLS_Master_Matrix.csv")
df_original = pd.read_csv("new/final_files/original_ball_by_ball.csv")

# 2. Standardize Wicket Column Headers ('0' through '9')
model_rename = {f"wckt {i}": str(i) for i in range(10)}
model_rename.update({f"Wickets Lost: {i}": str(i) for i in range(10)})
df_model.rename(columns=model_rename, inplace=True)

orig_rename = {f"wckt {i}": str(i) for i in range(10)}
orig_rename.update({f"Wickets Lost: {i}": str(i) for i in range(10)})
df_original.rename(columns=orig_rename, inplace=True)

# 3. Ensure 'total_balls_bowled' exists in both for clean merging
if "total_balls_bowled" not in df_model.columns:
    if "u" in df_model.columns:
        df_model["total_balls_bowled"] = np.round(120 - (df_model["u"] * 6.0)).astype(int)
    else:
        df_model["total_balls_bowled"] = np.arange(1, len(df_model) + 1)

if "total_balls_bowled" not in df_original.columns:
    if "u" in df_original.columns:
        df_original["total_balls_bowled"] = np.round(120 - (df_original["u"] * 6.0)).astype(int)
    else:
        df_original["total_balls_bowled"] = np.arange(1, len(df_original) + 1)

# 4. Inner Merge on total_balls_bowled to align row counts perfectly
merged = pd.merge(
    df_model, 
    df_original, 
    on="total_balls_bowled", 
    suffixes=("_model", "_orig")
)

# Calculate Overs Remaining for the merged dataset
merged["Overs Remaining"] = np.round((120 - merged["total_balls_bowled"]) / 6.0, 2)
merged = merged.sort_values(by="Overs Remaining").reset_index(drop=True)

# 5. Compute Residuals (Model - Baseline)
diff_matrix = pd.DataFrame()
for i in range(10):
    col_m = f"{i}_model" if f"{i}_model" in merged.columns else str(i)
    col_o = f"{i}_orig" if f"{i}_orig" in merged.columns else str(i)
    
    if col_m in merged.columns and col_o in merged.columns:
        diff_matrix[f"Wicket {i}"] = merged[col_m] - merged[col_o]

# Set y-axis labels to Overs Remaining
diff_matrix.index = merged["Overs Remaining"]

# Downsample rows (1 sample per over) and transpose (Wickets = Y-axis, Overs = X-axis)
heatmap_data = diff_matrix.iloc[::6].T

# 6. Plot Heatmap
plt.figure(figsize=(12, 6.5), dpi=300)

ax = sns.heatmap(
    heatmap_data, 
    cmap="vlag", 
    center=0, 
    annot=True, 
    fmt=".1f", 
    cbar_kws={'label': 'Resource Difference (% Points: Model - Baseline)'},
    linewidths=0.5,
    linecolor='#E0E0E0'
)

plt.title("IPL DLS Master Matrix vs. Baseline (Residual Heatmap)", fontsize=13, fontweight='bold', pad=15)
plt.xlabel("Overs Remaining in Innings", fontsize=11, fontweight='bold', labelpad=10)
plt.ylabel("Wickets Lost", fontsize=11, fontweight='bold', labelpad=10)

plt.xticks(rotation=0)
plt.yticks(rotation=0)

plt.tight_layout()
plt.savefig("new/charts&tables/ipl_dls_comparison_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()

print("Heatmap generated successfully and saved as 'ipl_dls_comparison_heatmap.png'!")