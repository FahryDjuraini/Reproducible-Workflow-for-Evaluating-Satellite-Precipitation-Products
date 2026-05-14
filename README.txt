REPRODUCIBLE SATELLITE PRECIPITATION EVALUATION WORKFLOW

This repository contains a reproducible workflow for evaluating
satellite precipitation products (SPPs) using:

1. Continuous statistical metrics
2. Categorical rainfall detection metrics
3. Principal Component Analysis (PCA)
4. Composite Performance Index (CPI)
5. Probability Density Function (PDF) overlap analysis

Study Area:
Limboto Watershed, Indonesia

Evaluated Products:
- CHIRPS
- ERA5
- GPM

Suggested workflow order:

1. 01_load_data.py
2. 02_metrics.py
3. 03_station_metrics.py
4. 04_aggregation_normalization.py
5. 05_pca_analysis.py
6. 06_cpi_analysis.py
7. 07_pdf_analysis.py
