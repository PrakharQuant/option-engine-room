"""Unified path simulator. Every engine can be switched on or off.

Discretisation matches the Monte Carlo schemes used in the individual pricers
so the website interactives stay consistent with the Python package.
"""

from __future__ import annotations

import numpy as np


def simulate_paths(
    S0: float,
    T: float,
    n_steps: int,
    n_paths: int,
    r: float = 0.03,
    mu: float = 0.08,
    use_pricing_measure: bool = True,
    sigma: float = 0.20,
    use_jumps: bool = False,
    lam: float = 0.5,
    mu_J: float = -0.10,
    delta: float = 0.15,
    use_heston: bool = False,
    v0: float = 0.04,
    kappa: float = 2.0,
    theta: float = 0.04,
    xi: float = 0.3,
    rho: float = -0.7,
    use_sabr: bool = False,
    F0: float = 0.03,
    beta: float = 0.5,
    nu: float = 0.4,
    sabr_rho: float = -0.3,
    alpha: float = 0.035,
    seed: int | None = 42,
) -> dict:
    """Simulate paths with selectable engines."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)
    times = np.linspace(0, T, n_steps + 1)

    drift_rate = r if use_pricing_measure else mu

    if use_sabr:
        F = np.full((n_paths, n_steps + 1), F0)
        a = np.full((n_paths, n_steps + 1), alpha)
        for t in range(n_steps):
            Z1 = rng.standard_normal(n_paths)
            Z2 = sabr_rho * Z1 + np.sqrt(1 - sabr_rho**2) * rng.standard_normal(n_paths)
            F_pos = np.maximum(F[:, t], 1e-8)
            F[:, t + 1] = F[:, t] + a[:, t] * (F_pos ** beta) * sqrt_dt * Z1
            a[:, t + 1] = np.maximum(a[:, t] + nu * a[:, t] * sqrt_dt * Z2, 1e-8)
        return {"times": times, "paths": F, "vol_paths": a}

    S = np.full((n_paths, n_steps + 1), S0)
    v = np.full((n_paths, n_steps + 1), v0 if use_heston else sigma**2)

    for t in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        if use_heston:
            Z2 = rho * Z1 + np.sqrt(1 - rho**2) * rng.standard_normal(n_paths)
            v_pos = np.maximum(v[:, t], 0.0)
            vol = np.sqrt(v_pos)
            S[:, t + 1] = S[:, t] * np.exp(
                (drift_rate - 0.5 * v_pos) * dt + vol * sqrt_dt * Z1
            )
            v[:, t + 1] = np.maximum(
                v[:, t] + kappa * (theta - v_pos) * dt + xi * np.sqrt(v_pos) * sqrt_dt * Z2,
                0.0,
            )
        else:
            jump = 0.0
            if use_jumps:
                N = rng.poisson(lam * dt, n_paths)
                jump = rng.normal(N * mu_J, np.sqrt(np.maximum(N, 0)) * delta)
            compensator = lam * (np.exp(mu_J + 0.5 * delta**2) - 1) if use_jumps else 0.0
            S[:, t + 1] = S[:, t] * np.exp(
                (drift_rate - compensator - 0.5 * sigma**2) * dt
                + sigma * sqrt_dt * Z1
                + jump
            )
            v[:, t + 1] = sigma**2

    return {"times": times, "paths": S, "vol_paths": np.sqrt(np.maximum(v, 0.0))}
