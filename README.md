# Option Engine Room

Teach Black-Scholes, Merton Jump Diffusion, Heston and SABR through an **engine** mental model.

Models are machines. Each term in the SDE is an engine. Adding or swapping engines turns one model into another.

**Live site:** [https://prakharquant.github.io/option-engine-room/](https://prakharquant.github.io/option-engine-room/)

## Important: GitHub Pages source

For the full interactive site with rendered equations and working navigation:

1. Go to **Settings → Pages**
2. Under **Build and deployment** set **Source** to **GitHub Actions**
3. The workflow in `.github/workflows/pages.yml` will then deploy the built MkDocs site automatically on every push to `main`.

(Deploying from the `docs/` folder only serves raw Markdown and produces 404s on subpages.)

## Quick start

```bash
git clone https://github.com/PrakharQuant/option-engine-room.git
cd option-engine-room
pip install -e .
pytest
```

## Run the site locally

```bash
pip install mkdocs-material
mkdocs serve
```

## What is inside

- `src/engineroom/` — tested Python package (closed-form + Monte Carlo)
- `tests/` — validation suite
- `notebooks/` — one notebook per model
- `docs/` — MkDocs Material site with colour-coded equations, term tables and client-side Plotly simulators

## License

MIT

---

**Built by Prakhar Gupta**

[![Gmail](https://img.shields.io/badge/Gmail-bestofprakhar@gmail.com-D14836?logo=gmail&logoColor=white)](mailto:bestofprakhar@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Prakhar%20Gupta-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prakhar-gupta-5b7250372)
[![X](https://img.shields.io/badge/X-@PrakharQuant-000000?logo=x&logoColor=white)](https://x.com/PrakharQuant)
[![GitHub](https://img.shields.io/badge/GitHub-PrakharQuant-181717?logo=github&logoColor=white)](https://github.com/PrakharQuant)
