"""Validation tests for the Engine Room pricers.

Must pass in CI.
"""

import numpy as np
import pytest

from engineroom.black_scholes import black_scholes_call, black_scholes_put, put_call_parity_check
from engineroom.merton import merton_call, merton_call_mc
from engineroom.heston import heston_call, heston_call_mc, feller_satisfied
from engineroom.sabr import sabr_implied_vol, sabr_call, sabr_call_mc, black76_call
from engineroom.implied_vol import implied_vol


class TestBlackScholes:
    def test_known_call_price(self):
        price = black_scholes_call(100, 100, 1.0, 0.05, 0.2)
        assert abs(price - 10.4506) < 0.001

    def test_put_call_parity(self):
        assert put_call_parity_check(100, 100, 1.0, 0.05, 0.2)
        assert put_call_parity_check(110, 100, 0.5, 0.03, 0.25)


class TestMerton:
    def test_lambda_zero_equals_bs(self):
        bs = black_scholes_call(100, 100, 1.0, 0.05, 0.2)
        merton = merton_call(100, 100, 1.0, 0.05, 0.2, lam=0.0, mu_J=-0.1, delta=0.15)
        assert abs(bs - merton) < 1e-6

    def test_series_converges(self):
        p1 = merton_call(100, 100, 1.0, 0.03, 0.2, 0.5, -0.1, 0.15, n_terms=10)
        p2 = merton_call(100, 100, 1.0, 0.03, 0.2, 0.5, -0.1, 0.15, n_terms=50)
        assert abs(p1 - p2) < 0.01

    def test_matches_mc(self):
        series = merton_call(100, 100, 1.0, 0.03, 0.2, 0.5, -0.1, 0.15)
        mc, se = merton_call_mc(100, 100, 1.0, 0.03, 0.2, 0.5, -0.1, 0.15, n_paths=200_000)
        assert abs(series - mc) < 3 * se


class TestHeston:
    def test_feller(self):
        assert feller_satisfied(2.0, 0.04, 0.3) is True
        assert feller_satisfied(1.0, 0.04, 0.5) is False

    def test_approaches_bs_as_xi_to_zero(self):
        bs = black_scholes_call(100, 100, 1.0, 0.03, 0.2)
        hest = heston_call(100, 100, 1.0, 0.03, v0=0.04, kappa=2.0, theta=0.04, xi=1e-6, rho=-0.7)
        assert abs(bs - hest) < 0.05

    def test_matches_mc(self):
        cf = heston_call(100, 100, 1.0, 0.03, 0.04, 2.0, 0.04, 0.3, -0.7)
        mc, se = heston_call_mc(100, 100, 1.0, 0.03, 0.04, 2.0, 0.04, 0.3, -0.7, n_paths=100_000, n_steps=252)
        assert abs(cf - mc) < max(3 * se, 0.15)


class TestSABR:
    def test_beta1_nu0_flat(self):
        vol = sabr_implied_vol(0.03, 0.03, 1.0, alpha=0.2, beta=1.0, nu=0.0, rho=-0.3)
        assert abs(vol - 0.2) < 1e-6

    def test_hagan_vs_mc_near_atm(self):
        hagan = sabr_call(0.03, 0.03, 1.0, 0.03, alpha=0.035, beta=0.5, nu=0.4, rho=-0.3)
        mc, se = sabr_call_mc(0.03, 0.03, 1.0, 0.03, 0.035, 0.5, 0.4, -0.3, n_paths=80_000, n_steps=100)
        assert abs(hagan - mc) < max(3 * se, 0.0005)


class TestImpliedVol:
    def test_roundtrip(self):
        true_sigma = 0.25
        price = black_scholes_call(100, 100, 1.0, 0.05, true_sigma)
        recovered = implied_vol(price, 100, 100, 1.0, 0.05)
        assert abs(recovered - true_sigma) < 1e-4
