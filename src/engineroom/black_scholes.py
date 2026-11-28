"""Black-Scholes closed-form pricer and Greeks.

Engines: Steady Drift (r under pricing measure) + Stock Noise (frozen vol).
"""

from __future__ import annotations

import numpy as np
from scipy.stats import norm


def black_scholes_call(S: float, K: float, T: float, r: float, sigma: float) -> float:
    """European call price under Black-Scholes."""
    if T <= 0 or sigma <= 0:
        return max(S - K * np.exp(-r * T), 0.0)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return float(S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2))


def black_scholes_put(S: float, K: float, T: float, r: float, sigma: float) -> float:
    """European put price under Black-Scholes."""
    if T <= 0 or sigma <= 0:
        return max(K * np.exp(-r * T) - S, 0.0)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return float(K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1))


def black_scholes_greeks(S: float, K: float, T: float, r: float, sigma: float) -> dict:
    """Delta, Gamma, Vega, Theta, Rho for a European call."""
    if T <= 0 or sigma <= 0:
        return {"delta": 1.0 if S > K else 0.0, "gamma": 0.0, "vega": 0.0, "theta": 0.0, "rho": 0.0}

    sqrt_T = np.sqrt(T)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * sqrt_T)
    d2 = d1 - sigma * sqrt_T
    pdf_d1 = norm.pdf(d1)

    delta = float(norm.cdf(d1))
    gamma = float(pdf_d1 / (S * sigma * sqrt_T))
    vega = float(S * pdf_d1 * sqrt_T)
    theta = float(
        -S * pdf_d1 * sigma / (2 * sqrt_T)
        - r * K * np.exp(-r * T) * norm.cdf(d2)
    )
    rho = float(K * T * np.exp(-r * T) * norm.cdf(d2))
    return {"delta": delta, "gamma": gamma, "vega": vega, "theta": theta, "rho": rho}


def put_call_parity_check(S: float, K: float, T: float, r: float, sigma: float, tol: float = 1e-8) -> bool:
    """Verify C - P = S - K e^{-rT}."""
    C = black_scholes_call(S, K, T, r, sigma)
    P = black_scholes_put(S, K, T, r, sigma)
    forward = S - K * np.exp(-r * T)
    return abs(C - P - forward) < tol
