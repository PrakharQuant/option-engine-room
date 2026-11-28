"""Merton Jump-Diffusion pricer (series + Monte Carlo).

Engines: Steady Drift + Stock Noise + Jump (independent Poisson).
Vol is frozen; jumps do not change vol and do not cluster.
"""

from __future__ import annotations

import numpy as np
from scipy.stats import poisson

from .black_scholes import black_scholes_call


def merton_call(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    lam: float,
    mu_J: float,
    delta: float,
    n_terms: int = 50,
) -> float:
    """European call under Merton jump-diffusion via series expansion."""
    if T <= 0:
        return max(S - K, 0.0)

    k = np.exp(mu_J + 0.5 * delta**2) - 1.0
    lam_prime = lam * (1.0 + k)

    price = 0.0
    for n in range(n_terms + 1):
        p_n = poisson.pmf(n, lam_prime * T)
        sigma_n = np.sqrt(sigma**2 + n * delta**2 / T)
        r_n = r - lam * k + n * np.log(1.0 + k) / T
        bs = black_scholes_call(S, K, T, r_n, sigma_n)
        price += p_n * bs

    return float(price)


def merton_call_mc(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    lam: float,
    mu_J: float,
    delta: float,
    n_paths: int = 100_000,
    seed: int | None = 42,
) -> tuple[float, float]:
    """Monte Carlo European call under Merton. Returns (price, std_error)."""
    rng = np.random.default_rng(seed)
    k = np.exp(mu_J + 0.5 * delta**2) - 1.0
    drift = (r - lam * k - 0.5 * sigma**2) * T

    Z = rng.standard_normal(n_paths)
    N = rng.poisson(lam * T, n_paths)
    jump_sum = rng.normal(N * mu_J, np.sqrt(N) * delta)

    ST = S * np.exp(drift + sigma * np.sqrt(T) * Z + jump_sum)
    payoffs = np.maximum(ST - K, 0.0)
    discount = np.exp(-r * T)
    price = discount * np.mean(payoffs)
    se = discount * np.std(payoffs) / np.sqrt(n_paths)
    return float(price), float(se)
