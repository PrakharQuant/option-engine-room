"""SABR model: Hagan et al. (2002) implied-vol approximation + Monte Carlo.

Engines:
- Rate Noise (zero drift on the forward)
- Vol Noise
- Scaling gear (beta)
- Linkage (rho)

No mean reversion — vol can wander without bound. Calibrate per expiry.
"""

from __future__ import annotations

import numpy as np
from scipy.stats import norm


def sabr_implied_vol(
    F: float,
    K: float,
    T: float,
    alpha: float,
    beta: float,
    nu: float,
    rho: float,
) -> float:
    """Hagan et al. (2002) lognormal implied volatility approximation."""
    if T <= 0 or alpha <= 0:
        return 0.0

    if abs(F - K) < 1e-10:
        term1 = alpha / (F ** (1 - beta))
        term2 = ((1 - beta) ** 2 / 24) * alpha**2 / (F ** (2 - 2 * beta))
        term3 = (rho * beta * nu * alpha) / (4 * F ** (1 - beta))
        term4 = (2 - 3 * rho**2) * nu**2 / 24
        return float(term1 * (1 + (term2 + term3 + term4) * T))

    log_FK = np.log(F / K)
    z = (nu / alpha) * (F * K) ** ((1 - beta) / 2) * log_FK
    x_z = np.log((np.sqrt(1 - 2 * rho * z + z**2) + z - rho) / (1 - rho))

    factor = alpha / (
        (F * K) ** ((1 - beta) / 2)
        * (1 + ((1 - beta) ** 2 / 24) * log_FK**2 + ((1 - beta) ** 4 / 1920) * log_FK**4)
    )
    time_factor = 1 + (
        ((1 - beta) ** 2 / 24) * alpha**2 / ((F * K) ** (1 - beta))
        + (rho * beta * nu * alpha) / (4 * (F * K) ** ((1 - beta) / 2))
        + (2 - 3 * rho**2) * nu**2 / 24
    ) * T

    return float(factor * (z / x_z) * time_factor)


def black76_call(F: float, K: float, T: float, r: float, sigma: float) -> float:
    """Black-76 call on a forward."""
    if T <= 0 or sigma <= 0:
        return np.exp(-r * T) * max(F - K, 0.0)

    d1 = (np.log(F / K) + 0.5 * sigma**2 * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    df = np.exp(-r * T)
    return float(df * (F * norm.cdf(d1) - K * norm.cdf(d2)))


def sabr_call(
    F: float,
    K: float,
    T: float,
    r: float,
    alpha: float,
    beta: float,
    nu: float,
    rho: float,
) -> float:
    """Call price = Black-76 with Hagan SABR implied vol."""
    sigma_b = sabr_implied_vol(F, K, T, alpha, beta, nu, rho)
    return black76_call(F, K, T, r, sigma_b)


def sabr_call_mc(
    F: float,
    K: float,
    T: float,
    r: float,
    alpha: float,
    beta: float,
    nu: float,
    rho: float,
    n_paths: int = 50_000,
    n_steps: int = 100,
    seed: int | None = 42,
) -> tuple[float, float]:
    """Monte Carlo call under SABR (log-Euler on the forward)."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    F_paths = np.full(n_paths, F)
    alpha_paths = np.full(n_paths, alpha)

    for _ in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * rng.standard_normal(n_paths)

        F_pos = np.maximum(F_paths, 1e-8)
        F_paths += alpha_paths * (F_pos ** beta) * sqrt_dt * Z1
        alpha_paths += nu * alpha_paths * sqrt_dt * Z2
        alpha_paths = np.maximum(alpha_paths, 1e-8)

    payoffs = np.maximum(F_paths - K, 0.0)
    discount = np.exp(-r * T)
    price = discount * np.mean(payoffs)
    se = discount * np.std(payoffs) / np.sqrt(n_paths)
    return float(price), float(se)
