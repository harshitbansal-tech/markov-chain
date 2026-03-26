import numpy as np
from config import MAX_STATE, START_STATE, BIRTH_RATES, DEATH_RATES

def simulate_batch(n_runs, max_steps, seed=42):
    rng = np.random.default_rng(seed)
    states = np.full(n_runs, START_STATE, dtype=int)
    alive = np.ones(n_runs, dtype=bool)
    times = np.zeros(n_runs, dtype=int)
    occupancy = np.zeros((n_runs, MAX_STATE + 1))

    for t in range(max_steps):
        if not alive.any():
            break

        active = np.where(alive)[0]
        s = states[active]

        b = BIRTH_RATES[s]
        d = DEATH_RATES[s]
        total = b + d

        u = rng.random(len(active))
        birth = u < (b / total)
        death = ~birth

        s_new = s.copy()
        s_new[birth] = np.minimum(s[birth] + 1, MAX_STATE)
        s_new[death] = np.maximum(s[death] - 1, 0)

        states[active] = s_new
        times[active] += 1

        absorbed = s_new == 0
        alive[active[absorbed]] = False

        occupancy[active, s_new] += 1

    return states, times, occupancy, alive