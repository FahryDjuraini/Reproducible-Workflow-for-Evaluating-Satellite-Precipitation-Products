"""
STEP 1 — LOAD AND MERGE RAINFALL DATASETS
"""

import os
import pandas as pd

DATA_FOLDER = r"data"

files = [f for f in os.listdir(DATA_FOLDER) if f.endswith('.xlsx')]

dfs = []

for f in files:

    fp = os.path.join(DATA_FOLDER, f)

    df = pd.read_excel(fp, sheet_name='Sheet1')

    # Remove unnamed columns
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

    # Convert date
    df['DATE'] = pd.to_datetime(df['DATE'])

    # Station name
    df['Station'] = f.replace('.xlsx', '')

    # Ensure numeric
    for col in ['OBSERVED', 'CHIRPS', 'ERA5', 'GPM']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

print(data.head())
print(data.shape)
