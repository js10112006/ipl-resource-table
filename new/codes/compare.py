import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load CSV Files
# Adjust paths if your files are -filesinside a folder like 'final_csv/'
df_model = pd.read_csv("new/final_files/IPL_DLS_Master_Matrix.csv")
df_original = pd.read_csv("new/final_files/original_ball_by_ball.csv")

# 2. Process IPL Model DataFrame ('IPL_DLS_Master_Matrix.csv')
if "total_balls_bowled" in df_model.columns:
    df_model["Overs Remaining"] = (120 - df_model["total_balls_bowled"]) / 6.0
elif "u" in df_model.columns:
    df_model["Overs Remaining"] = df_model["u"]

# Standardize column names from 'wckt 0'..'wckt 9' to '0'..'9'
model_rename_map = {f"wckt {i}": str(i) for i in range(10)}
df_model.rename(columns=model_rename_map, inplace=True)

# 3. Process Original Ball-by-Ball DataFrame
if "total_balls_bowled" in df_original.columns:
    df_original["Overs Remaining"] = (120 - df_original["total_balls_bowled"]) / 6.0
elif "u" in df_original.columns:
    df_original["Overs Remaining"] = df_original["u"]

original_rename_map = {f"wckt {i}": str(i) for i in range(10)}
original_rename_map.update({f"Wickets Lost: {i}": str(i) for i in range(10)})
df_original.rename(columns=original_rename_map, inplace=True)

# 4. Sort both DataFrames (Overs Remaining: 0 -> 20)
df_model = df_model.sort_values(by="Overs Remaining", ascending=True).reset_index(drop=True)
df_original = df_original.sort_values(by="Overs Remaining", ascending=True).reset_index(drop=True)

# 5. Professional Figure Setup
plt.figure(figsize=(11, 6.2), dpi=300)
ax = plt.subplot(111)

# Set clean report background
ax.set_facecolor('#FFFFFF')
ax.grid(True, linestyle='--', linewidth=0.5, color='#E0E0E0', zorder=1)

# Color Schemes:
# IPL Master Model: Deep Navy (#1B365D)
# Original Ball-by-Ball DLS: Crimson Red (#B22222)
color_ipl = '#1B365D'
color_dls = '#B22222'

# 6. Plot Curves for Wickets 0 through 9
for w in range(10):
    w_str = str(w)
    
    # Opacity gradient across wicket states
    alpha_val = 1.0 - (w * 0.070)  # Ranges from 1.0 down to ~0.37
    
    # --- IPL Master Matrix Model (Solid Navy Lines) ---
    if w_str in df_model.columns:
        ax.plot(
            df_model["Overs Remaining"], 
            df_model[w_str], 
            color=color_ipl, 
            linestyle="-",
            linewidth=2.0, 
            alpha=alpha_val,
            zorder=3,
            label="IPL Master DLS Model" if w == 0 else ""
        )
        
    # --- Original Empirical Ball-by-Ball (Dashed Red Lines) ---
    if w_str in df_original.columns:
        ax.plot(
            df_original["Overs Remaining"], 
            df_original[w_str], 
            color=color_dls, 
            linestyle="--", 
            linewidth=1.4, 
            alpha=alpha_val * 0.85, 
            zorder=2,
            label="Original Empirical Baseline" if w == 0 else ""
        )

# 7. Axis Typography & Labels
ax.set_xlabel("Overs Remaining in Innings", fontsize=10.5, fontweight="bold", color="#222222", labelpad=8)
ax.set_ylabel("Resource Percentage Remaining (%)", fontsize=10.5, fontweight="bold", color="#222222", labelpad=8)
ax.set_title("IPL DLS Master Matrix vs. Original Empirical Ball-by-Ball", fontsize=12, fontweight="bold", pad=12)

# 8. Axes Boundaries & Spines
ax.set_xlim(0, 20)
ax.set_ylim(-2, 103)
ax.set_xticks(range(0, 21, 2))
ax.set_yticks(range(0, 101, 10))

for spine in ax.spines.values():
    spine.set_color('#CCCCCC')
    spine.set_linewidth(0.8)

# 9. Clean Custom Legend
legend = ax.legend(
    loc="upper left", 
    frameon=True, 
    facecolor="#FFFFFF", 
    edgecolor="#CCCCCC", 
    fontsize=9.5
)
legend.get_frame().set_linewidth(0.8)

# 10. Save High-Res Comparison Plot
plt.tight_layout()
plt.savefig("new/charts&tables/ipl_dls_comparison_monochrome.png", dpi=300, bbox_inches="tight")
plt.show()

print("Successfully generated and saved 'ipl_dls_comparison_monochrome.png'!")