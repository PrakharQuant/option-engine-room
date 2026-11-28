"""Implied volatility solver (Brent's method)."""

from __future__ import annotations

from scipy.optimize import brentq

from .black_scholes import black_scholes_call


def implied_vol(
    price: float,
    S: float,
    K: float,
    T: float,
    r: float,
    option_type: str = "call",
    low: float = 1e-4,
    high: float = 5.0,
) -> float:
    """Recover Black-Scholes implied volatility from a market price."""
    if T <= 0:
        return 0.0

    def objective(sigma: float) -> float:
        return black_scholes_call(S, K, T, r, sigma) - price

    try:
        return float(brentq(objective, low, high))
    except ValueError:
        return float("nan")
