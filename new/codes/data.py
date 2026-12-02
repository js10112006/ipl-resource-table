import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

df = pd.read_excel('new/final_files/filtered_table_manual.xlsx')
df.columns = df.columns.str.strip()

ball_col = 'total_balls_bowled' if 'total_balls_bowled' in df.columns else df.columns[0]
u_fit_source = (120 - df[ball_col].values) / 6.0

L = 6.172

# Coupled DLS exponential model
def dls_coupled_model(u, R0, w_idx):
    # For tail wickets (w >= 8), cap b to prevent early flattening over 20 overs
    b_scale = 1.0 if w_idx < 8 else (0.45 if w_idx == 8 else 0.35)
    b = (L / R0) * b_scale
    return R0 * (1.0 - np.exp(-b * u))

r0_targets = [100.0, 85.0, 75.0, 65.0, 54.0, 43.0, 32.0, 22.0, 14.0, 7.5]

fitted_r0 = {}
prev_r0 = 105.0

for w in range(10):
    col = f"wckt {w}"
    if col in df.columns:
        mask = df[col].notnull() & (df[col] > 0)
        u_valid = u_fit_source[mask]
        y_valid = df[col][mask].values
        
        max_r0 = min(prev_r0 - 2.0, r0_targets[w] + 5.0)
        min_r0 = max(r0_targets[w] - 5.0, 1.0)
        
        # Fit model passing current wicket index
        popt, _ = curve_fit(
            lambda u_val, R0: dls_coupled_model(u_val, R0, w), 
            u_valid, 
            y_valid, 
            p0=[r0_targets[w]],
            bounds=([min_r0], [max_r0])
        )
        
        fitted_r0[col] = popt[0]
        prev_r0 = popt[0]

# Build complete 121-row matrix (0 to 120 balls bowled -> 120 down to 0 balls remaining)
balls_bowled = np.arange(0, 121)
balls_rem = 120 - balls_bowled
u_full = balls_rem / 6.0
overs_rem_label = [f"{b // 6}.{b % 6}" if b > 0 else "0" for b in balls_rem]

matrix = pd.DataFrame({
    "total_balls_bowled": balls_bowled,
    "overs_remaining": overs_rem_label,
    "u": u_full
})

for w in range(10):
    matrix[f"wckt {w}"] = dls_coupled_model(u_full, fitted_r0[f"wckt {w}"], w)

# Normalize so (balls_bowled = 0, wckt 0) = 100.000%
scale_factor = 100.0 / matrix.loc[0, "wckt 0"]
for w in range(10):
    matrix[f"wckt {w}"] = (matrix[f"wckt {w}"] * scale_factor).round(3)

matrix.to_csv("new/final_files/IPL_DLS_Master_Matrix.csv", index=False)
print("Updated DLS Master Matrix generated!")
print(matrix.tail(4))  # Verify rows 0.3, 0.2, 0.1, and 0