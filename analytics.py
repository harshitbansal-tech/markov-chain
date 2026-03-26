import numpy as np

def quasi_stationary_distribution(occupancy, alive):
    mask = alive
    occ = occupancy[mask]
    dist = occ.sum(axis=0)
    if dist.sum() == 0:
        return dist
    return dist / dist.sum()

def absorption_times(times, alive):
    return times[~alive]

def survival_probability(alive):
    return np.mean(alive)

def expected_absorption_time(times, alive):
    t = times[~alive]
    if len(t) == 0:
        return 0.0
    return t.mean()