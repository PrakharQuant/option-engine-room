# The Engine Room

Models are machines built from engines. Each term in a model's stochastic differential equation is one engine. Adding or swapping engines turns one model into another.

## Engine legend

| Engine | Colour | Icon | What it does |
|--------|--------|------|--------------|
| Steady Drift | <span class="engine-drift">Blue</span> | → | Constant push. Becomes \(r\) under the pricing measure. |
| Stock / Rate Noise | <span class="engine-noise">Orange</span> | ~ | Random kicks of fixed or state-dependent size. |
| Jump (pothole) | <span class="engine-jump">Red</span> | ⚡ | Sudden discontinuous moves. Independent, no clustering. |
| Rubber-band | <span class="engine-rubber">Green</span> | ➰ | Pulls variance back toward a long-run level. |
| Vol Noise | <span class="engine-volnoise">Purple</span> | 〰 | Random kicks to volatility itself. |
| Linkage (\(\rho\)) | <span class="engine-linkage">Yellow</span> | 🔗 | Couples price noise to vol noise → skew. |
| Scaling gear (\(\beta\)) | <span class="engine-beta">Grey</span> | ⚙ | Chooses absolute vs percentage moves. |

## Summary table

| Model | Engines | Risk-desk use |
|-------|---------|---------------|
| Black-Scholes | Steady Drift + Stock Noise (vol frozen) | Baseline, quick approximations |
| Merton | Drift + Stock Noise + Jump | Sudden 1-day / 10-day crash risk (VaR, ES) |
| Heston | Stock: Drift + Noise. Vol: Rubber-band + Vol Noise. Linkage. | Equity/FX where panic persists |
| SABR | Rate Noise + Vol Noise + Scaling gear + Linkage | Rates: swaptions, caps, floors |

## Evolution

```
Black-Scholes
  ├── add Jump engine          → Merton
  ├── replace frozen vol with
  │   Rubber-band + Vol Noise  → Heston
  └── (rates world)
      Rate Noise + Vol Noise
      + Scaling gear           → SABR
```

The **Linkage** engine (\(\rho\)) is present in both Heston and SABR. It creates the leverage effect: prices fall → volatility rises.

---

**Built by [Prakhar Gupta](https://github.com/PrakharQuant)**  
[![Gmail](https://img.shields.io/badge/Gmail-bestofprakhar@gmail.com-red?logo=gmail)](mailto:bestofprakhar@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Prakhar%20Gupta-blue?logo=linkedin)](https://www.linkedin.com/in/prakhar-gupta-5b7250372)
[![@PrakharQuant](https://img.shields.io/badge/@PrakharQuant-black?logo=x&logoColor=white)](https://x.com/PrakharQuant)
