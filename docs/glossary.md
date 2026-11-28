# Glossary

**Engine** — one term in a model's stochastic differential equation. Models are built by combining engines.

**Risk-neutral / pricing measure** — the probability measure under which the discounted asset price is a martingale. Drift becomes the risk-free rate \(r\).

**Real-world measure** — the physical probability. Drift is the expected return \(\mu\). Used for VaR and stress tests, not for pricing.

**Variance** \(v = \sigma^2\). 20% volatility means \(v=0.04\); 50% volatility means \(v=0.25\).

**Feller condition** — \(2\kappa\theta > \xi^2\). When it holds, the variance process in Heston stays strictly positive.

**Half-life** — time for the expected distance of variance from its long-run level to halve: \(\ln 2 / \kappa\).

**Linkage \(\rho\)** — instantaneous correlation between the Brownian motions driving the asset and its volatility. Negative \(\rho\) produces the leverage effect (prices down → vol up).

**Compensator** — the adjustment that keeps the jump process a martingale under the pricing measure.

**CEV** — Constant Elasticity of Variance. The \(\beta\) parameter in SABR.

**Little Heston trap** — a numerically stable form of the Heston characteristic function introduced by Albrecher et al. (2007).
