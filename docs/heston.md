# Heston

**Engines:** Stock (Drift + Noise) · Variance (Rubber-band + Vol Noise) · Linkage (\(\rho\))

No jumps.

## Engine diagram

```
dS = r S dt + √v · S · dW1          ← stock
dv = κ(θ − v) dt + ξ √v · dW2       ← variance
dW1 dW2 = ρ dt                      ← linkage
```

## Analogy

The boat now has waves whose height changes. After a big storm the waves slowly calm down (rubber band pulling variance back to its long-run level). The bigger the waves, the more violently they can change. When the boat is pushed down, the waves tend to get bigger (negative \(\rho\) = leverage effect).

**The math version:** the rubber band acts on *variance* \(v = \sigma^2\), not on volatility itself. Expected decay is exponential:

\[
\mathbb{E}[v_t] = \theta + (v_0 - \theta) e^{-\kappa t}, \quad \text{half-life} = \frac{\ln 2}{\kappa}
\]

\(\kappa=2\)/yr gives a half-life of about 4 months. Vol noise keeps firing during the decay.

## Colour-coded SDEs

\[
dS = \textcolor{#0072B2}{r S\, dt} + \textcolor{#E69F00}{\sqrt{v}\, S\, dW_1}
\]

\[
dv = \textcolor{#009E73}{\kappa(\theta - v)\, dt} + \textcolor{#CC79A7}{\xi \sqrt{v}\, dW_2}, \quad
d\langle W_1, W_2\rangle = \textcolor{#F0E442}{\rho\, dt}
\]

## Term-by-term table

| Symbol | Engine | Plain-English meaning | Typical value |
|--------|--------|-----------------------|---------------|
| \(v_0\) | — | Starting variance | 0.04 (20% vol) |
| \(\theta\) | <span class="engine-rubber">Rubber-band</span> | Long-run variance | 0.04 |
| \(\kappa\) | <span class="engine-rubber">Rubber-band</span> | Speed of mean reversion | 2.0 |
| \(\xi\) | <span class="engine-volnoise">Vol Noise</span> | Vol-of-vol | 0.30 |
| \(\rho\) | <span class="engine-linkage">Linkage</span> | Correlation of price and vol shocks | −0.70 |

**Feller condition:** \(2\kappa\theta > \xi^2\). When violated, variance can hit zero.

## Pricing formula

\[
C = S\, P_1 - K e^{-rT} P_2
\]

where \(P_j\) are obtained by Fourier inversion of the characteristic function. We use the Albrecher et al. (2007) “little Heston trap” form for numerical stability.

## Smile shape

Produces a skew (when \(\rho < 0\)) that is more persistent than a pure jump model because high volatility lingers.

## Where it breaks

- Continuous paths only — cannot capture discontinuous crashes.
- Single-factor volatility.
- Can produce negative densities in extreme parameter regions if Feller is badly violated.

## Desk use

Equity and FX options where volatility clustering and the leverage effect matter.

## Interactive

<div id="heston-plot"></div>
<button onclick="runHeston()">Regenerate</button>
<label>κ <input type="range" id="heston-kappa" min="0.5" max="5" step="0.1" value="2" oninput="runHeston()"></label>
<span id="hl"></span>

<script>
function runHeston() {
  const kappa = parseFloat(document.getElementById('heston-kappa').value);
  document.getElementById('hl').textContent = ` half-life ≈ ${(Math.log(2)/kappa*12).toFixed(1)} months`;
  const S0=100, T=1, nSteps=252, nPaths=12, r=0.03, v0=0.04, theta=0.04, xi=0.3, rho=-0.7;
  const dt=T/nSteps;
  const times=Array.from({length:nSteps+1},(_,i)=>i*dt);
  const traces=[];
  for (let p=0;p<nPaths;p++) {
    let S=[S0], v=[v0];
    for (let t=0;t<nSteps;t++) {
      const z1=Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
      const z2=rho*z1 + Math.sqrt(1-rho*rho)*Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
      const vp=Math.max(v[t],0);
      S.push(S[t]*Math.exp((r-0.5*vp)*dt + Math.sqrt(vp)*Math.sqrt(dt)*z1));
      v.push(Math.max(v[t] + kappa*(theta-vp)*dt + xi*Math.sqrt(vp)*Math.sqrt(dt)*z2, 0));
    }
    traces.push({x:times, y:S, mode:'lines', line:{width:1}, showlegend:false});
  }
  Plotly.newPlot('heston-plot', traces, {title:'Heston paths (variance mean-reverts)', xaxis:{title:'Time'}, yaxis:{title:'Price'}}, {responsive:true});
}
document.addEventListener('DOMContentLoaded', runHeston);
</script>

**Defaults:** \(v_0=\theta=0.04\), \(\kappa=2\), \(\xi=0.3\), \(\rho=-0.7\).

Python: [`heston.py`](https://github.com/PrakharQuant/option-engine-room/blob/main/src/engineroom/heston.py)
