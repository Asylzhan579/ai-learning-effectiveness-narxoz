"""Monte Carlo check of the paired analysis at n = 20 (simulated data, not study results)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

N, REPS, BOOT, SEED = 20, 5000, 2000, 2026
AI_FIRST = 14


def scenario(rng: np.random.Generator, dz: float, period: float = 0.0, carry: float = 0.0,
             dropped: int = 0) -> dict:
    order = np.r_[np.full(AI_FIRST, -1.0), np.full(N - AI_FIRST, 1.0)]
    x = rng.normal(dz, 1.0, (REPS, N)) + period * order + carry * (order > 0)
    x = x[:, dropped:]
    order = order[dropped:]
    n = x.shape[1]
    mean, sd = x.mean(1), x.std(1, ddof=1)
    half = stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n)
    boots = np.empty((REPS, BOOT))
    for start in range(0, BOOT, 100):
        idx = rng.integers(0, n, (100, n))
        boots[:, start:start + 100] = x[:, idx].mean(2)
    lo, hi = np.quantile(boots, [0.025, 0.975], axis=1)
    design = np.column_stack([np.ones(n), order])
    pinv = np.linalg.pinv(design)
    beta = x @ pinv.T
    resid = x - beta @ design.T
    se = np.sqrt((resid ** 2).sum(1) / (n - 2) * np.linalg.inv(design.T @ design)[0, 0])
    adj_p = 2 * stats.t.sf(np.abs(beta[:, 0] / se), n - 2)
    return {"reject_t": np.mean(np.abs(mean) > half), "reject_adjusted": np.mean(adj_p < 0.05),
            "cover_t": np.mean(np.abs(mean - dz) <= half),
            "cover_percentile": np.mean((lo <= dz) & (dz <= hi)), "bias": np.mean(mean - dz)}


def run(out_dir: str | Path = "results") -> pd.DataFrame:
    rng = np.random.default_rng(SEED)
    cases = [("null", {"dz": 0.0}), ("effect 0.2", {"dz": 0.2}), ("effect 0.5", {"dz": 0.5}),
             ("effect 0.8", {"dz": 0.8}), ("null + period 0.5", {"dz": 0.0, "period": 0.5}),
             ("null + carry-over 0.5", {"dz": 0.0, "carry": 0.5}),
             ("null + 3 pairs lost", {"dz": 0.0, "dropped": 3})]
    table = pd.DataFrame([{"scenario": name, **scenario(rng, **kw)} for name, kw in cases])
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    table.round(4).to_csv(Path(out_dir) / "monte_carlo.csv", index=False)
    return table


def detectable_dz(power: float = 0.8, alpha: float = 0.05, n: int = N) -> float:
    crit = stats.t.ppf(1 - alpha / 2, n - 1)
    lo, hi = 0.0, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        got = stats.nct.sf(crit, n - 1, mid * np.sqrt(n)) + stats.nct.cdf(-crit, n - 1, mid * np.sqrt(n))
        lo, hi = (mid, hi) if got < power else (lo, mid)
    return lo


if __name__ == "__main__":
    print(run().round(3).to_string(index=False))
    print(f"minimum detectable dz at 80% power: {detectable_dz():.2f}")
