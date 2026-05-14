"""
STEP 7 — PDF OVERLAP ANALYSIS
"""

import numpy as np
import pandas as pd

from scipy.stats import gaussian_kde
from numpy import trapezoid

products = ['CHIRPS', 'ERA5', 'GPM']

# =========================================================
# OBSERVED PDF
# =========================================================

obs_all = data['OBSERVED'].dropna().values

kde_obs = gaussian_kde(obs_all, bw_method=0.3)

x = np.linspace(
    obs_all.min(),
    obs_all.max(),
    1000
)

obs_pdf = kde_obs(x)

# =========================================================
# PDF COMPARISON
# =========================================================

pdf_rows = []

for p in products:

    sim = data[p].dropna().values

    kde_sim = gaussian_kde(sim, bw_method=0.3)

    sim_pdf = kde_sim(x)

    ovl = trapezoid(
        np.minimum(obs_pdf, sim_pdf),
        x
    )

    pdf_rows.append({
        'Product': p,
        'OVL': ovl
    })

pdf_df = pd.DataFrame(pdf_rows)

pdf_df = pdf_df.sort_values(
    by='OVL',
    ascending=False
)

print(pdf_df.round(3))
