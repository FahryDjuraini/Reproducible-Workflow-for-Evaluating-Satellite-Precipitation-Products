"""
STEP 4 — AGGREGATION AND NORMALIZATION
"""

# =========================================================
# AGGREGATED METRICS
# =========================================================

agg = results_df.groupby('Product').mean(numeric_only=True)

print(agg.round(3))

# =========================================================
# MIN-MAX NORMALIZATION
# =========================================================

norm = agg.copy()

for col in norm.columns:

    # Cost metrics
    if col in ['MAE', 'RMSE', 'NRMSE', 'PBIAS', 'RSR', 'FAR']:

        norm[col] = (
            norm[col] - norm[col].min()
        ) / (
            norm[col].max() - norm[col].min() + 1e-9
        )

    # Benefit metrics
    else:

        norm[col] = (
            norm[col].max() - norm[col]
        ) / (
            norm[col].max() - norm[col].min() + 1e-9
        )

print(norm.round(3))
