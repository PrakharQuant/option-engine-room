# SABR

**Engines:** Rate Noise (zero drift) + Vol Noise + Scaling gear (\(\beta\)) + Linkage. No rubber band.

## Engine diagram

```
dF = α F^β dW1          ← forward (rate)
dα = ν α dW2            ← volatility
dW1 dW2 = ρ dt          ← linkage
```

## Analogy

You are pricing interest-rate options. The forward rate is pushed by noise whose size depends on the level of the rate itself (the gear \(\beta\)). Volatility wanders freely — there is no spring pulling it back. That is why SABR is calibrated separately for each expiry and is not used for long multi-year simulations.

**The math version:** \(\beta=0\) is normal (absolute basis-point moves), \(\beta=1\) is lognormal (percentage moves), values in between are CEV. Because there is no mean reversion, volatility can wander without bound.

## Colour-coded SDEs

\[
dF = \textcolor{#E69F00}{\alpha F^{\beta}\, dW_1}, \quad
d\alpha = \textcolor{#CC79A7}{\nu \alpha\, dW_2}, \quad
d\langle W_1,W_2\rangle = \textcolor{#F0E442}{\rho\, dt}
\]

## Term-by-term table

| Symbol | Engine | Plain-English meaning | Typical value |
|--------|--------|-----------------------|---------------|
| \(F_0\) | — | Forward rate | 0.03 |
| \(\alpha\) | — | Initial volatility | ~0.035 (chosen so ATM ≈ 20%) |
| \(\beta\) | <span class="engine-beta">Scaling gear</span> | CEV exponent | 0.5 |
| \(\nu\) | <span class="engine-volnoise">Vol Noise</span> | Vol-of-vol | 0.40 |
| \(\rho\) | <span class="engine-linkage">Linkage</span> | Correlation | −0.30 |

## Pricing formula

Hagan et al. (2002) approximation for the Black-76 implied volatility \(\sigma_B(K,F,T)\), then plug into the Black-76 formula.

**Note:** the approximation can give negative densities at very low strikes or long expiries. For negative rates use shifted SABR.

## Smile shape

Flexible smile/skew controlled mainly by \(\beta\) and \(\rho\). Commonly used in the rates market.

## Where it breaks

- No mean reversion → not suitable for long path simulations.
- Hagan formula can produce arbitrage (negative densities) far from ATM or for long tenors.
- Mainly for rates (and FX); less common for equities.

## Desk use

Swaptions, caps, floors. The market standard for interest-rate volatility.

## Interactive

<div id="sabr-plot"></div>
<button onclick="runSABR()">Regenerate</button>

<script>
function runSABR() {
  const F0=0.03, T=1, nSteps=100, nPaths=12, alpha=0.035, beta=0.5, nu=0.4, rho=-0.3;
  const dt=T/nSteps;
  const times=Array.from({length:nSteps+1},(_,i)=>i*dt);
  const traces=[];
  for (let p=0;p<nPaths;p++) {
    let F=[F0], a=[alpha];
    for (let t=0;t<nSteps;t++) {
      const z1=Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
      const z2=rho*z1 + Math.sqrt(1-rho*rho)*Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
      const Fp=Math.max(F[t],1e-8);
      F.push(F[t] + a[t]*Math.pow(Fp,beta)*Math.sqrt(dt)*z1);
      a.push(Math.max(a[t] + nu*a[t]*Math.sqrt(dt)*z2, 1e-8));
    }
    traces.push({x:times, y:F, mode:'lines', line:{width:1}, showlegend:false});
  }
  Plotly.newPlot('sabr-plot', traces, {title:'SABR forward paths (no mean reversion)', xaxis:{title:'Time'}, yaxis:{title:'Forward'}}, {responsive:true});
}
document.addEventListener('DOMContentLoaded', runSABR);
</script>

**Defaults:** \(F_0=0.03\), \(\beta=0.5\), \(\nu=0.4\), \(\rho=-0.3\), \(\alpha\approx 0.035\).

Python: [`sabr.py`](https://github.com/PrakharQuant/option-engine-room/blob/main/src/engineroom/sabr.py)
