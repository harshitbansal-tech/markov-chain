import numpy as np

MAX_STATE = 50
START_STATE = 10

BIRTH_RATES = np.linspace(0.4, 0.6, MAX_STATE + 1)
DEATH_RATES = np.linspace(0.3, 0.5, MAX_STATE + 1)

N_RUNS = 1_000_000
MAX_STEPS = 10000
SEED = 42