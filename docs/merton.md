# Merton Jump Diffusion

**Engines:** Steady Drift + Stock Noise + Jump (pothole). Volatility still frozen.

## Engine diagram

```
dS/S = [Drift] + [Stock Noise] + [Jump]
       (r − λk) dt   σ dW        (J−1) dN
```

## Analogy

The same boat, but every so often it hits a hidden rock (or gets a sudden gust). The rocks appear at random times and the size of the bump is random. After the bump the waves go back to their normal size — there is no lasting storm.

**The math version:** a Poisson process \(N\) with intensity \(\lambda\) adds jumps whose log-size is normal. The compensator \(k\) keeps the drift correct under the pricing measure. Jumps are independent (no clustering) and do not change volatility.

## Colour-coded SDE

\[
\frac{dS}{S} = \textcolor{#0072B2}{(r - \lambda k)\, dt} + \textcolor{#E69F00}{\sigma\, dW} + \textcolor{#D55E00}{(J-1)\, dN}
\]

where \(\ln J \sim \mathcal{N}(\mu_J, \delta^2)\) and \(k = e^{\mu_J + \delta^2/2} - 1\).

## Term-by-term table

| Symbol | Engine | Plain-English meaning | Typical value |
|--------|--------|-----------------------|---------------|
| \(\lambda\) | <span class="engine-jump">Jump</span> | Expected number of jumps per year | 0.5 |
| \(\mu_J\) | <span class="engine-jump">Jump</span> | Average log-jump size (negative = crash bias) | −0.10 |
| \(\delta\) | <span class="engine-jump">Jump</span> | Std. dev. of log-jump size | 0.15 |
| \(k\) | <span class="engine-jump">Jump</span> | Expected relative jump size (compensator) | ≈ −0.09 |
| \(\sigma\) | <span class="engine-noise">Stock Noise</span> | Diffusion volatility (frozen) | 0.20 |

## Pricing formula

\[
C = \sum_{n=0}^{\infty} \frac{e^{-\lambda' T} (\lambda' T)^n}{n!} \, C_{\text{BS}}(S, K, T, r_n, \sigma_n)
\]

with \(\lambda' = \lambda(1+k)\), \(\sigma_n^2 = \sigma^2 + n\delta^2/T\), \(r_n = r - \lambda k + n\ln(1+k)/T\).

## Smile shape

Produces a smile that is roughly symmetric when \(\mu_J=0\), and a downward skew when \(\mu_J < 0\).

## Where it breaks

- No volatility clustering (after a jump, vol is unchanged).
- Jumps are independent — cannot model multi-day crises.
- Still assumes continuous diffusion between jumps.

## Desk use

Sudden one-day or short-horizon crash risk. Useful for VaR and Expected Shortfall calculations that need fat tails.

## Interactive

<div id="merton-plot"></div>
<button onclick="runMerton()">Regenerate</button>

<script>
function runMerton() {
  const S0=100, T=1, nSteps=252, nPaths=15, sigma=0.2, lam=0.5, muJ=-0.1, delta=0.15, r=0.03;
  const k = Math.exp(muJ + 0.5*delta*delta) - 1;
  const dt = T/nSteps;
  const times = Array.from({length:nSteps+1}, (_,i)=>i*dt);
  const traces = [];
  for (let p=0; p<nPaths; p++) {
    let path=[S0];
    for (let t=0; t<nSteps; t++) {
      const z = Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
      const N = Math.random() < lam*dt ? 1 : 0;
      const jump = N ? Math.exp(muJ + delta*Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random())) : 1;
      path.push(path[t] * Math.exp((r - lam*k - 0.5*sigma*sigma)*dt + sigma*Math.sqrt(dt)*z) * jump);
    }
    traces.push({x:times, y:path, mode:'lines', line:{width:1}, showlegend:false});
  }
  Plotly.newPlot('merton-plot', traces, {title:'Merton paths (jumps visible)', xaxis:{title:'Time'}, yaxis:{title:'Price'}}, {responsive:true});
}
document.addEventListener('DOMContentLoaded', runMerton);
</script>

**Defaults:** \(\lambda=0.5\)/yr, \(\mu_J=-0.10\), \(\delta=0.15\).

Python: [`merton.py`](https://github.com/PrakharQuant/option-engine-room/blob/main/src/engineroom/merton.py)
