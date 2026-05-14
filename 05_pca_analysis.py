"""
STEP 5 — PCA ANALYSIS
"""

import numpy as np
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# =========================================================
# CORRELATION MATRIX
# =========================================================

corr = norm.corr()

print(corr.round(3))

# =========================================================
# STANDARDIZATION
# =========================================================

scaler = StandardScaler()

scaled = scaler.fit_transform(norm)

# =========================================================
# PCA
# =========================================================

pca = PCA()

pca_result = pca.fit_transform(scaled)

explained_var = pca.explained_variance_ratio_

cum_var = np.cumsum(explained_var)

# =========================================================
# PCA LOADINGS
# =========================================================

loadings = pd.DataFrame(
    pca.components_.T,
    index=norm.columns,
    columns=[f'PC{i+1}' for i in range(pca.components_.shape[0])]
)

print(loadings.round(3))
