"""
STEP 6 — COMPOSITE PERFORMANCE INDEX (CPI)
"""

import numpy as np

# =========================================================
# FINAL SELECTED METRICS
# =========================================================

final_metrics = ['RMSE', 'PBIAS', 'CSI', 'R2', 'POD']

norm_sel = norm[final_metrics].copy()

# =========================================================
# IDEAL SOLUTION
# =========================================================

ideal = norm_sel.min()

# =========================================================
# CPI CALCULATION
# =========================================================

cpi_scores = []

for i in range(len(norm_sel)):

    row = norm_sel.iloc[i]

    dist = np.sqrt(
        np.sum((row - ideal) ** 2)
    )

    cpi_scores.append(dist)

# =========================================================
# FINAL TABLE
# =========================================================

table5 = agg.copy()

table5['CPI'] = cpi_scores

table5 = table5.sort_values(
    by='CPI',
    ascending=True
)

table5['Rank'] = range(1, len(table5)+1)

print(table5.round(3))
