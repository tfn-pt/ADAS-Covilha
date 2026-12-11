
import numpy as np
from adas.stats import ic_t


def test_coverage():
    rng = np.random.default_rng(42)

    true_mean = 10.0
    true_std = 2.0
    sample_sizes = [6, 8, 10]
    simulations = 5000

    for n in sample_sizes:
        covered = 0

        for _ in range(simulations):
            sample = rng.normal(true_mean, true_std, size=n)
            _, (lower, upper) = ic_t(sample, conf=0.95)

            if lower <= true_mean <= upper:
                covered += 1

        coverage = covered / simulations
        assert coverage >= 0.93, (
            f"Cobertura inferior a 93% para n={n}: {coverage:.4f}"
        )
