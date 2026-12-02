import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 7), dpi=300)

# 1. Load the generated master matrix
df = pd.read_csv("IPL_DLS_Master_Matrix.csv")

# Ensure overs remaining 'u' is on x-axis
overs_remaining = df['u'].values

# Custom palette for 10 wicket states (from navy/blue down to deep red)
colors = plt.cm.plasma_r(np.linspace(0.1, 0.9, 10)) if 'np' in locals() else sns.color_palette("rainbow", 10)

# 2. Plot curve for each wicket state
for w in range(10):
    col_name = f"wckt {w}"
    if col_name in df.columns:
        plt.plot(
            overs_remaining, 
            df[col_name].values, 
            label=f"Wickets Lost: {w}", 
            linewidth=2.2,
            color=colors[w]
        )

# 3. Formatting aesthetics
plt.title("IPL Resource Curves Against Overs Remaining (T20 DLS Model)", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Overs Remaining in Innings", fontsize=12, fontweight='bold', labelpad=10)
plt.ylabel("Resource Percentage Remaining (%)", fontsize=12, fontweight='bold', labelpad=10)

# Match 20 down to 0 overs axis orientation
plt.xlim(0, 20)
plt.ylim(0, 105)
plt.xticks(range(0, 21, 2))
plt.yticks(range(0, 101, 10))

# Custom legend positioning outside plot
plt.legend(
    title="Wicket States", 
    bbox_to_anchor=(1.02, 1), 
    loc='upper left', 
    frameon=True, 
    fontsize=10, 
    title_fontsize=11
)

plt.tight_layout()

# Save high-resolution chart
plt.savefig("IPL_DLS_Resource_Curves.png", dpi=300)
plt.show()

print("Plot generated successfully and saved as 'IPL_DLS_Resource_Curves.png'.")