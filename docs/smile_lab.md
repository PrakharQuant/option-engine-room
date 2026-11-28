# Smile Lab

Implied-volatility smiles from all four models on one chart.

Sliders control the main parameters of each model. The chart updates client-side using simplified approximations consistent with the Python package.

<div id="smile-plot"></div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
  <div>
    <h4>Black-Scholes</h4>
    σ <input type="range" id="bs-sig" min="0.1" max="0.5" step="0.01" value="0.2" oninput="updateSmile()"> <span id="bs-sig-v">0.20</span>
  </div>
  <div>
    <h4>Merton</h4>
    λ <input type="range" id="m-lam" min="0" max="2" step="0.1" value="0.5" oninput="updateSmile()">
    μ<sub>J</sub> <input type="range" id="m-mu" min="-0.3" max="0.1" step="0.01" value="-0.1" oninput="updateSmile()">
  </div>
  <div>
    <h4>Heston</h4>
    ρ <input type="range" id="h-rho" min="-0.9" max="0.5" step="0.05" value="-0.7" oninput="updateSmile()">
    ξ <input type="range" id="h-xi" min="0.1" max="1" step="0.05" value="0.3" oninput="updateSmile()">
  </div>
  <div>
    <h4>SABR</h4>
    β <input type="range" id="s-beta" min="0" max="1" step="0.05" value="0.5" oninput="updateSmile()">
    ρ <input type="range" id="s-rho" min="-0.8" max="0.5" step="0.05" value="-0.3" oninput="updateSmile()">
  </div>
</div>

<script>
function approxSmile() {
  const strikes = [];
  for (let k=70; k<=130; k+=5) strikes.push(k);
  const S=100, T=1, r=0.03;
  const bsSig = parseFloat(document.getElementById('bs-sig').value);
  document.getElementById('bs-sig-v').textContent = bsSig.toFixed(2);

  const mLam = parseFloat(document.getElementById('m-lam').value);
  const mMu = parseFloat(document.getElementById('m-mu').value);
  const hRho = parseFloat(document.getElementById('h-rho').value);
  const hXi = parseFloat(document.getElementById('h-xi').value);
  const sBeta = parseFloat(document.getElementById('s-beta').value);
  const sRho = parseFloat(document.getElementById('s-rho').value);

  const bs = strikes.map(() => bsSig*100);
  const merton = strikes.map(k => {
    const m = Math.log(k/S)/Math.sqrt(T);
    return (bsSig + 0.05*mLam*Math.abs(mMu)*10 + 0.03*mLam*(m**2)) * 100;
  });
  const heston = strikes.map(k => {
    const m = Math.log(k/S);
    return (bsSig + 0.15*hXi*(-hRho)*m + 0.05*hXi*m*m) * 100;
  });
  const sabr = strikes.map(k => {
    const m = Math.log(k/100);
    return (0.20 + 0.1*(1-sBeta)*m + 0.08*sRho*m) * 100;
  });

  return {strikes, bs, merton, heston, sabr};
}

function updateSmile() {
  const {strikes, bs, merton, heston, sabr} = approxSmile();
  Plotly.newPlot('smile-plot', [
    {x:strikes, y:bs, name:'Black-Scholes', line:{color:'#0072B2'}},
    {x:strikes, y:merton, name:'Merton', line:{color:'#D55E00'}},
    {x:strikes, y:heston, name:'Heston', line:{color:'#009E73'}},
    {x:strikes, y:sabr, name:'SABR', line:{color:'#CC79A7'}}
  ], {
    title:'Illustrative implied-vol smiles',
    xaxis:{title:'Strike'},
    yaxis:{title:'Implied vol (%)'},
    legend:{orientation:'h'}
  }, {responsive:true});
}
document.addEventListener('DOMContentLoaded', updateSmile);
</script>

These curves are simplified client-side illustrations that capture the qualitative shape each model produces. The full quantitative smiles come from the Python package.
