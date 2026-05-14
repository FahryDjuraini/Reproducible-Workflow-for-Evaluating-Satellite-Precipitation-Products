"""
STEP 3 — CALCULATE STATION-BASED METRICS
"""

import pandas as pd

products = ['CHIRPS', 'ERA5', 'GPM']

rows = []

for station in data['Station'].unique():

    station_data = data[data['Station'] == station]

    obs = station_data['OBSERVED'].values

    for product in products:

        sim = station_data[product].values

        mask = ~np.isnan(obs) & ~np.isnan(sim)

        o = obs[mask]
        s = sim[mask]

        POD, FAR, CSI = categorical_metrics(o, s)

        rows.append({
            'Station': station,
            'Product': product,
            'MAE': mae(o, s),
            'RMSE': rmse(o, s),
            'NRMSE': nrmse(o, s),
            'PBIAS': pbias(o, s),
            'NSE': nse(o, s),
            'RSR': rsr(o, s),
            'R2': r2(o, s),
            'KGE': kge(o, s),
            'POD': POD,
            'FAR': FAR,
            'CSI': CSI
        })

results_df = pd.DataFrame(rows)

print(results_df.head())
