# Option Engine Room — Project Report

**Built by Prakhar Gupta**

## Summary

A complete teaching project that presents four option-pricing models as machines built from interchangeable engines. The repository contains a tested Python package, Jupyter notebooks, and a polished MkDocs Material site with client-side interactive simulators.

## What was delivered

- Python package (`src/engineroom/`) implementing Black-Scholes, Merton, Heston (Albrecher little-trap CF + full-truncation Euler MC) and SABR (Hagan 2002 + MC).
- Unified path simulator with every engine switchable.
- Implied-volatility solver (Brent).
- Full pytest suite covering all specified validation points (all green).
- MkDocs Material site with colour-coded equations, term-by-term tables, analogies followed by the math version, and Plotly.js interactives that use the same discretisation as the Python code.
- GitHub Actions for tests and GitHub Pages deployment.
- Credits and hyperlinked social icons on every major page and in the README.

## Accuracy guardrails observed

- Real-world (μ) vs pricing (r) distinction made explicit.
- Heston rubber-band acts on variance, exponential decay with half-life shown.
- Merton jumps independent, no vol change after jump.
- SABR has no mean reversion; Hagan caveats noted.

## Live site

https://prakharquant.github.io/option-engine-room/

## Repository

https://github.com/PrakharQuant/option-engine-room

---

Built by Prakhar Gupta  
[Gmail](mailto:bestofprakhar@gmail.com) · [LinkedIn](https://www.linkedin.com/in/prakhar-gupta-5b7250372) · [X](https://x.com/PrakharQuant)
