"""Heston stochastic volatility pricer (characteristic function + MC).

Engines:
- Stock: Steady Drift + Stock Noise (sqrt(v))
- Variance: Rubber-band pull + Vol Noise
- Linkage: rho between the two Brownian motions

Uses the Albrecher et al. (2007) \"little Heston trap\" formulation for stability.
Feller condition: 2*kappa*theta > xi**2
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import quad

from .black_scholes import black_scholes_call


def _heston_cf(
    phi: complex,
    S: float,
    T: float,
    r: float,
    v0: float,
    kappa: float,
    theta: float,
    xi: float,
    rho: float,
    j: int,
) -> complex:
    """Characteristic function for the Heston model (little trap form)."""
    x = np.log(S)
    a = kappa * theta
    u = 0.5 if j == 1 else -0.5
    b = kappa - rho * xi if j == 1 else kappa

    d = np.sqrt((rho * xi * phi * 1j - b) ** 2 - xi**2 * (2 * u * phi * 1j - phi**2))
    g = (b - rho * xi * phi * 1j + d) / (b - rho * xi * phi * 1j - d)

    c = 1.0 / g
    D = (b - rho * xi * phi * 1j - d) / xi**2 * ((1 - np.exp(-d * T)) / (1 - c * np.exp(-d * T)))
    C = (r * phi * 1j * T + a / xi**2 * (
        (b - rho * xi * phi * 1j - d) * T - 2 * np.log((1 - c * np.exp(-d * T)) / (1 - c))
    ))

    return np.exp(C + D * v0 + 1j * phi * x)


def heston_call(
    S: float,
    K: float,
    T: float,
    r: float,
    v0: float,
    kappa: float,
    theta: float,
    xi: float,
    rho: float,
) -> float:
    """European call via Fourier inversion of the characteristic function."""
    if T <= 0:
        return max(S - K, 0.0)

    def integrand_P1(phi: float) -> float:
        cf = _heston_cf(phi, S, T, r, v0, kappa, theta, xi, rho, j=1)
        return np.real(np.exp(-1j * phi * np.log(K)) * cf / (1j * phi))

    def integrand_P2(phi: float) -> float:
        cf = _heston_cf(phi, S, T, r, v0, kappa, theta, xi, rho, j=2)
        return np.real(np.exp(-1j * phi * np.log(K)) * cf / (1j * phi))

    eps = 1e-6
    upper = 100.0
    P1 = 0.5 + (1 / np.pi) * quad(integrand_P1, eps, upper, limit=200)[0]
    P2 = 0.5 + (1 / np.pi) * quad(integrand_P2, eps, upper, limit=200)[0]

    return float(S * P1 - K * np.exp(-r * T) * P2)


def heston_call_mc(
    S: float,
    K: float,
    T: float,
    r: float,
    v0: float,
    kappa: float,
    theta: float,
    xi: float,
    rho: float,
    n_paths: int = 50_000,
    n_steps: int = 252,
    seed: int | None = 42,
) -> tuple[float, float]:
    """Monte Carlo European call using full-truncation Euler scheme."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    sqrt_dt = np.sqrt(dt)

    S_paths = np.full(n_paths, float(S))
    v_paths = np.full(n_paths, float(v0))

    for _ in range(n_steps):
        Z1 = rng.standard_normal(n_paths)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * rng.standard_normal(n_paths)

        v_pos = np.maximum(v_paths, 0.0)
        S_paths *= np.exp((r - 0.5 * v_pos) * dt + np.sqrt(v_pos) * sqrt_dt * Z1)
        v_paths += kappa * (theta - v_pos) * dt + xi * np.sqrt(v_pos) * sqrt_dt * Z2
        v_paths = np.maximum(v_paths, 0.0)

    payoffs = np.maximum(S_paths - K, 0.0)
    discount = np.exp(-r * T)
    price = discount * np.mean(payoffs)
    se = discount * np.std(payoffs) / np.sqrt(n_paths)
    return float(price), float(se)


def feller_satisfied(kappa: float, theta: float, xi: float) -> bool:
    """True if the Feller condition 2*kappa*theta > xi**2 holds."""
    return 2 * kappa * theta > xi**2
