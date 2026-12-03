# The JS Protocol: IPL-Calibrated Resource Matrix for Target Resetting in Weather-Interrupted T20 Matches

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Research%20%26%20Benchmarking-brightgreen.svg)]()

## Overview

**The JS Protocol** is an end-to-end empirical framework for constructing, calibrating, and evaluating a Twenty20 (T20) cricket resource allocation table specifically for the **Indian Premier League (IPL)** rather than relying on standard 50-over Duckworth–Lewis–Stern (DLS) assumptions.

The workflow spans three stages:
1. **Empirical Data Extraction:** Computing observed scoring resources across match states from historical IPL ball-by-ball records (Cricsheet).
2. **Exponential Decay Calibration:** Fitting a smooth, monotonic resource matrix ($121 \times 10$ across balls/overs remaining and wickets lost) via non-linear least squares (`scipy.optimize.curve_fit`).
3. **Match-State Benchmarking:** Computing revised targets ($T_2$), par scores ($P_2$), and run-rate comparisons across rain-interrupted IPL matches against official DLS outcomes.

---

## Key Highlights

* **Format-Specific Calibration:** Replaces generic ODI-rooted resource curves with parameters fitted directly to IPL scoring dynamics.
* **Empirical Benchmarking:** Evaluated across **23 rain-interrupted IPL matches**, achieving **65.2% agreement** with official DLS targets/par scores and a **median difference of 0 runs**.
* **Visual & Tabular Diagnostics:** Includes resource decay curves, $\Delta \mathbf{R}$ divergence heatmaps, over-wise and ball-by-ball resource tables, and match-by-match comparison sheets.

---

## Repository Structure

> Note: Check the exact folder names in your local working tree (`codes/`, `final_csv/`, `resource tables/`, `new/`, etc.) and update links if needed.

```text
ipl-resource-table/
├── codes/                  # Data processing, curve fitting, table generation, and comparison scripts
├── final_csv/              # Fitted parameter tables, evaluation metrics, and exported resource CSVs/workbooks
├── resource tables/        # Visual table exports and gap/difference charts (.png)
├── new/                    # Updated scripts, charts/tables, and final output assets
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/js10112006/ipl-resource-table.git](https://github.com/js10112006/ipl-resource-table.git)
cd ipl-resource-table
```

### 2. Set Up a Virtual Environment & Install Dependencies
```bash
python3 -m venv myenv
source myenv/bin/activate      # On Windows: myenv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Pipeline
Execute the scripts inside `codes/` (or `new/codes/`) in order to process the match data, fit the exponential resource parameters, generate the resource matrices and charts, and run the 23-match DLS comparison:

```bash
# Example workflow (adjust filenames to match your scripts in codes/)
python codes/data.py
python codes/resource_table.py
python codes/comparison.py
python codes/heatmap.py
```

---

## Outputs & Artifacts

* **Resource Matrices:** Full ball-by-ball ($121 \times 10$) and over-wise resource tables in `final_csv/` and visual exports in `resource tables/`.
* **Model Fit & Divergence:** Fitted parameters, goodness-of-fit metrics, decay curves, and $\Delta \mathbf{R} = \mathbf{R}_{\text{JS}} - \mathbf{R}_{\text{DLS}}$ heatmaps comparing JS Protocol against Standard DLS.
* **Match Benchmark:** Side-by-side target and par-score comparisons across 23 rain-affected IPL matches.

---

## Author & Citation

* **Juyee Shirkhedkar** – *Independent Researcher* – [juyee1010@gmail.com](mailto:juyee1010@gmail.com)
* **Sandeep Shirkhedkar** – *Independent Researcher* – [shirkhedkar@yahoo.com](mailto:shirkhedkar@yahoo.com)
If you use this code, tables, or methodology in academic or analytical work, please cite the paper and repository:
```bibtex
@misc{shirkhedkar2026jsprotocol,
  author       = {Shirkhedkar, Juyee and Shirkhedkar, Sandeep},
  title        = {The JS Protocol: Constructing an IPL-Specific Resource Table for Target Resetting in Weather-Interrupted T20 Matches},
  year         = {2026},
  howpublished = {\url{[https://github.com/js10112006/ipl-resource-table](https://github.com/js10112006/ipl-resource-table)}}
}
