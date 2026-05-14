"""
STEP 2 — DEFINE PERFORMANCE METRICS
"""

import numpy as np
from scipy.stats import pearsonr

# =========================================================
# CONTINUOUS METRICS
# =========================================================

def mae(obs, sim):
    return np.mean(np.abs(sim - obs))


def rmse(obs, sim):
    return np.sqrt(np.mean((sim - obs) ** 2))


def nrmse(obs, sim):
    return rmse(obs, sim) / (np.mean(obs) + 1e-9)


def pbias(obs, sim):
    return 100 * np.sum(sim - obs) / (np.sum(obs) + 1e-9)


def nse(obs, sim):
    return 1 - np.sum((sim - obs) ** 2) / (
        np.sum((obs - np.mean(obs)) ** 2) + 1e-9
    )


def rsr(obs, sim):
    return rmse(obs, sim) / (np.std(obs) + 1e-9)


def r2(obs, sim):
    return pearsonr(obs, sim)[0] ** 2


def kge(obs, sim):

    r = pearsonr(obs, sim)[0]

    alpha = np.std(sim) / (np.std(obs) + 1e-9)

    beta = np.mean(sim) / (np.mean(obs) + 1e-9)

    return 1 - np.sqrt(
        (r - 1) ** 2 +
        (alpha - 1) ** 2 +
        (beta - 1) ** 2
    )

# =========================================================
# CATEGORICAL METRICS
# =========================================================

def categorical_metrics(obs, sim, thr=1.0):

    obs_event = obs >= thr
    sim_event = sim >= thr

    hits = np.sum((obs_event == 1) & (sim_event == 1))

    misses = np.sum((obs_event == 1) & (sim_event == 0))

    false_alarm = np.sum((obs_event == 0) & (sim_event == 1))

    POD = hits / (hits + misses) if (hits + misses) != 0 else np.nan

    FAR = false_alarm / (hits + false_alarm) if (hits + false_alarm) != 0 else np.nan

    CSI = hits / (hits + misses + false_alarm) if (hits + misses + false_alarm) != 0 else np.nan

    return POD, FAR, CSI
