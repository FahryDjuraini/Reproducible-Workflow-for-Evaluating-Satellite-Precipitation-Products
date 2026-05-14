# Evaluating Satellite Precipitation Products in a Tropical Watershed  
### A Multi-Metric Spatial Assessment Framework for the Limboto Watershed, Indonesia

---

## Overview

This repository provides a fully reproducible workflow for evaluating Satellite Precipitation Products (SPPs) in tropical watershed environments using:

- Continuous statistical metrics
- Categorical rainfall detection metrics
- Principal Component Analysis (PCA)
- Composite Performance Index (CPI)
- Probability Density Function (PDF) overlap analysis
- Spatial performance assessment

The workflow was developed for the study:

> **Evaluating Satellite Precipitation Products for Rainfall Representation in a Tropical Watershed: A Multi-Metric Spatial Assessment**

### Study Area
- Limboto Watershed, Gorontalo, Indonesia

### Evaluated Satellite Precipitation Products
- CHIRPS
- ERA5
- GPM

---

# Objectives

This workflow aims to:

- Evaluate the performance of multiple satellite precipitation products
- Identify representative evaluation metrics using PCA
- Reduce metric redundancy
- Develop a multi-metric performance ranking framework
- Assess rainfall distribution similarity using PDF overlap
- Support hydrological and climate applications in tropical watersheds

---

# Repository Structure

```text
project/
│
├── data/
│   ├── Biyonga.xlsx
│   ├── Bunggalo.xlsx
│   ├── Dulamayo.xlsx
│   └── ...
│
├── outputs/
│   ├── figures/
│   └── tables/
│
├── scripts/
│   ├── 01_load_data.py
│   ├── 02_metrics.py
│   ├── 03_station_metrics.py
│   ├── 04_aggregation_normalization.py
│   ├── 05_pca_analysis.py
│   ├── 06_cpi_analysis.py
│   └── 07_pdf_analysis.py
│
└── README.md
```

---

# Input Data Format

Each Excel file represents one rainfall station.

### Required Columns

| DATE | OBSERVED | CHIRPS | ERA5 | GPM |
|---|---|---|---|---|

### Requirements

- Sheet name must be `Sheet1`
- Rainfall units should be consistent (e.g., mm/day)
- Missing values are allowed
- Date format must be readable by pandas

---

# Methods

## 1. Continuous Statistical Metrics

The following metrics are calculated:

- MAE
- RMSE
- NRMSE
- PBIAS
- NSE
- RSR
- R²
- KGE

---

## 2. Categorical Rainfall Detection Metrics

Rainfall occurrence metrics include:

- POD
- FAR
- CSI

### Threshold
- Rainfall event ≥ 1 mm/day

---

## 3. Principal Component Analysis (PCA)

PCA is used to:

- identify redundant metrics,
- reduce dimensionality,
- and select representative evaluation indicators.

---

## 4. Composite Performance Index (CPI)

CPI integrates selected metrics into a single multi-dimensional performance score.

### Interpretation
- Lower CPI values indicate better overall performance.

---

## 5. Probability Density Function (PDF) Analysis

PDF overlap analysis evaluates:

- rainfall distribution similarity,
- rainfall variability representation,
- and statistical consistency between observations and SPPs.

---

# Workflow

### Recommended Execution Order

```text
01_load_data.py
02_metrics.py
03_station_metrics.py
04_aggregation_normalization.py
05_pca_analysis.py
06_cpi_analysis.py
07_pdf_analysis.py
```

---

# Required Libraries

Install dependencies using:

```bash
pip install pandas numpy scipy matplotlib seaborn scikit-learn openpyxl
```

---

# Outputs

## Tables

| File | Description |
|---|---|
| Station_Based_Metrics.csv | Metrics for each station |
| Aggregated_Metrics.csv | Product-level aggregated metrics |
| Correlation_Matrix.csv | Correlation among evaluation metrics |
| PCA_Explained_Variance.csv | PCA variance summary |
| PCA_Loadings.csv | PCA loading matrix |
| Aggregated_Performance_CPI.csv | Final CPI ranking |
| Distribution_OVL.csv | PDF overlap results |

---

## Figures

| Figure | Description |
|---|---|
| Correlation Heatmap | Inter-metric correlation structure |
| PCA Scree Plot | Explained variance |
| PCA Biplot | Metric relationships and product clustering |
| CPI Ranking | Overall product performance |
| PDF Comparison | Rainfall distribution similarity |
| Spatial Interpolation Maps | Spatial metric variability |

---

# Key Features

- Fully reproducible workflow
- Publication-style scientific visualization
- Multi-metric evaluation framework
- PCA-based metric selection
- Spatial and statistical assessment integration
- Suitable for tropical hydrology studies

---

# Study Area

### Limboto Watershed, Indonesia

The Limboto Watershed is a tropical watershed characterized by:

- complex rainfall variability,
- convective precipitation systems,
- and strong hydroclimatic heterogeneity.

---

# Citation

If you use this workflow, please cite:

```text
Djuraini, M. F. (2026). Satellite Precipitation Product Evaluation Framework for Tropical Watersheds Using Multi-Metric Spatial Analysis Approach. Zenodo. https://doi.org/10.5281/zenodo.20189645
```

---

# Author

Moh. Fahry Djuraini  
Master of Geography, Faculty of Geography, Universitas Gadjah Mada 

---

# License

This project is released under the MIT License.

---

# Acknowledgements

This workflow was developed using:

- Python scientific ecosystem
- pandas
- scikit-learn
- scipy
- matplotlib
- seaborn

Special thanks to:

- satellite precipitation data providers
- rainfall station operators
- open-source scientific computing community
