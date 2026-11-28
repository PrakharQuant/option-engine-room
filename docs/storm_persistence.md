# Storm Persistence

Same shock, two models, 60 trading days.

- **Merton:** one −10% jump on day 1. Volatility stays frozen at 20%.
- **Heston:** start the day after the shock at \(v_0=0.25\) (50% vol) with \(\theta=0.04\) (20% long-run vol). The rubber band pulls variance back exponentially. Half-life \(\approx \ln 2 / \kappa\).

## What you should see

- Merton vol is a flat line at 20% after the single jump.
- Heston vol starts high and decays toward 20%, with noise around the expected exponential path.
- Daily returns in Heston stay larger for longer because volatility lingers.

<div id="storm-plot"></div>
<button onclick="runStorm()">Regenerate</button>

<script>
function runStorm() {
  const days = 60;
  const dt = 1/252;
  const times = Array.from({length:days+1}, (_,i)=>i);
  let S_m = [100];
  for (let t=0;t<days;t++) {
    const z = Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
    const jump = (t===0) ? 0.9 : 1.0;
    S_m.push(S_m[t] * jump * Math.exp((-0.5*0.2*0.2)*dt + 0.2*Math.sqrt(dt)*z));
  }
  let S_h=[100], v=[0.25];
  const kappa=2, theta=0.04, xi=0.3, rho=-0.7;
  for (let t=0;t<days;t++) {
    const z1=Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
    const z2=rho*z1+Math.sqrt(1-rho*rho)*Math.sqrt(-2*Math.log(Math.random()))*Math.cos(2*Math.PI*Math.random());
    const vp=Math.max(v[t],0);
    S_h.push(S_h[t]*Math.exp((-0.5*vp)*dt + Math.sqrt(vp)*Math.sqrt(dt)*z1));
    v.push(Math.max(v[t]+kappa*(theta-vp)*dt + xi*Math.sqrt(vp)*Math.sqrt(dt)*z2,0));
  }
  const vol_h = v.map(x=>Math.sqrt(Math.max(x,0))*100);
  const expected = v.map((_,t)=> Math.sqrt(theta + (0.25-theta)*Math.exp(-kappa*t*dt))*100);

  Plotly.newPlot('storm-plot', [
    {x:times, y:S_m, name:'Merton price', yaxis:'y1'},
    {x:times, y:S_h, name:'Heston price', yaxis:'y1'},
    {x:times, y:vol_h, name:'Heston vol %', yaxis:'y2', line:{dash:'dot'}},
    {x:times, y:expected, name:'Expected Heston vol', yaxis:'y2', line:{dash:'dash'}}
  ], {
    title:'Storm Persistence — 60 trading days',
    xaxis:{title:'Trading day'},
    yaxis:{title:'Price'},
    yaxis2:{title:'Vol %', overlaying:'y', side:'right'},
    legend:{orientation:'h'}
  }, {responsive:true});
}
document.addEventListener('DOMContentLoaded', runStorm);
</script>

The expected-decay curve is marked; the half-life for \(\kappa=2\) is roughly 4 months (about 84 trading days), so in 60 days you still see elevated volatility.
