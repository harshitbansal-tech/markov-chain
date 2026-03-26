from process import simulate_batch
from analytics import quasi_stationary_distribution, absorption_times, survival_probability, expected_absorption_time
from export import to_excel, to_pdf
from audit import log
from config import N_RUNS, MAX_STEPS

def run():
    states, times, occupancy, alive = simulate_batch(N_RUNS, MAX_STEPS)

    qsd = quasi_stationary_distribution(occupancy, alive)
    abs_times = absorption_times(times, alive)

    metrics = {
        "survival_probability": survival_probability(alive),
        "expected_absorption_time": expected_absorption_time(times, alive),
        "num_absorbed": int((~alive).sum()),
        "num_alive": int(alive.sum())
    }

    to_excel(qsd, abs_times, "qsbd_output.xlsx")
    to_pdf(metrics, "qsbd_report.pdf")
    log(metrics)

    return metrics

if __name__ == "__main__":
    print(run())