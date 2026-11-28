# Black-Scholes

**Engines:** Steady Drift + Stock Noise (volatility frozen)

## Engine diagram

```
dS =  [Steady Drift]  +  [Stock Noise]
       r · S · dt         σ · S · dW
```

## Analogy

Imagine a boat on a lake. There is a steady wind pushing it forward at a constant rate, and the waves have a fixed height that never changes. The boat never hits a rock; the waves never suddenly get bigger.

**The math version:** under the risk-neutral measure the drift is the risk-free rate \(r\), and volatility \(\sigma\) is a constant.

## Colour-coded SDE

\[
dS = \textcolor{#0072B2}{\mu S\, dt} + \textcolor{#E69F00}{\sigma S\, dW}
\]

Under the pricing measure \(\mu\) is replaced by \(r\).

## Term-by-term table

| Symbol | Engine | Plain-English meaning | Typical value |
|--------|--------|-----------------------|---------------|
| \(S\) | — | Current stock price | 100 |
| \(\mu\) | <span class="engine-drift">Steady Drift</span> | Real-world expected return | 0.08 |
| \(r\) | <span class="engine-drift">Steady Drift</span> | Risk-free rate (pricing) | 0.03 |
| \(\sigma\) | <span class="engine-noise">Stock Noise</span> | Volatility (frozen) | 0.20 |
| \(dW\) | <span class="engine-noise">Stock Noise</span> | Wiener process increment | — |
| \(K\) | — | Strike | 100 |
| \(T\) | — | Time to expiry (years) | 1.0 |

## Pricing formula

Call price:

\[
C = S\, N(d_1) - K e^{-rT} N(d_2)
\]

\[
d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}, \quad
d_2 = d_1 - \sigma\sqrt{T}
\]

## Smile shape

Flat. The model produces a single implied volatility for every strike.

## Where it breaks

- Cannot produce a volatility smile or skew.
- Underprices out-of-the-money puts (crash risk).
- Assumes continuous paths and constant volatility.

## Desk use

Baseline for quick approximations, sanity checks, and as the limiting case of every richer model.

## Interactive simulator

<div id="bs-plot"></div>
<button onclick="runBS()">Regenerate paths</button>
<label><input type="checkbox" id="bs-realworld"> Real-world (μ) instead of pricing (r)</label>

<script>
function runBS() {
  const useMu = document.getElementById('bs-realworld')?.checked || false;
  const drift = useMu ? 0.08 : 0.03;
  const sigma = 0.20;
  const S0 = 100;
  const T = 1.0;
  const nSteps = 252;
  const nPaths = 20;
  const dt = T / nSteps;
  const times = Array.from({length: nSteps+1}, (_, i) => i * dt);
  const traces = [];
  for (let p = 0; p < nPaths; p++) {
    const path = [S0];
    for (let t = 0; t < nSteps; t++) {
      const z = Math.sqrt(-2 * Math.log(Math.random())) * Math.cos(2 * Math.PI * Math.random());
      path.push(path[t] * Math.exp((drift - 0.5*sigma*sigma)*dt + sigma*Math.sqrt(dt)*z));
    }
    traces.push({x: times, y: path, mode: 'lines', line: {width: 1}, showlegend: false});
  }
  Plotly.newPlot('bs-plot', traces, {title: 'Black-Scholes paths', xaxis: {title: 'Time (years)'}, yaxis: {title: 'Price'}}, {responsive: true});
}
document.addEventListener('DOMContentLoaded', runBS);
</script>

## Python code

See [`src/engineroom/black_scholes.py`](https://github.com/PrakharQuant/option-engine-room/blob/main/src/engineroom/black_scholes.py).

**Default parameters:** \(S_0=100\), \(r=0.03\), \(\sigma=0.20\), \(\mu=0.08\).
