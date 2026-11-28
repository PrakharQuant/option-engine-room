# Engine Toggle Simulator

Checkboxes turn engines on or off. The path generator uses the same discretisation logic as the Python `simulate.py` module.

<div id="toggle-plot"></div>

<label><input type="checkbox" id="t-drift" checked> Steady Drift</label>
<label><input type="checkbox" id="t-noise" checked> Stock Noise</label>
<label><input type="checkbox" id="t-jump"> Jump</label>
<label><input type="checkbox" id="t-rubber"> Rubber-band (Heston)</label>
<label><input type="checkbox" id="t-volnoise"> Vol Noise</label>
<label><input type="checkbox" id="t-linkage"> Linkage (ρ)</label>

<button onclick="runToggle()">Regenerate (fixed seed)</button>

<script>
function runToggle() {
  const useDrift = document.getElementById('t-drift').checked;
  const useNoise = document.getElementById('t-noise').checked;
  const useJump = document.getElementById('t-jump').checked;
  const useRubber = document.getElementById('t-rubber').checked;
  const useVolNoise = document.getElementById('t-volnoise').checked;
  const useLink = document.getElementById('t-linkage').checked;

  const S0=100, T=1, nSteps=252, nPaths=15;
  const dt = T/nSteps;
  const times = Array.from({length:nSteps+1},(_,i)=>i*dt);
  const traces = [];
  let seed = 42;
  function rnd() { seed = (seed * 16807) % 2147483647; return (seed & 0x7fffffff) / 2147483647; }
  function gauss() { return Math.sqrt(-2*Math.log(rnd())) * Math.cos(2*Math.PI*rnd()); }

  for (let p=0; p<nPaths; p++) {
    let path = [S0];
    let v = 0.04;
    for (let t=0; t<nSteps; t++) {
      const z1 = gauss();
      const z2 = useLink ? -0.7*z1 + Math.sqrt(1-0.49)*gauss() : gauss();
      let vol = useNoise ? 0.20 : 0.0;
      if (useRubber || useVolNoise) {
        const vp = Math.max(v,0);
        vol = Math.sqrt(vp);
        const driftV = useRubber ? 2*(0.04 - vp) : 0;
        const noiseV = useVolNoise ? 0.3*Math.sqrt(vp)*Math.sqrt(dt)*z2 : 0;
        v = Math.max(v + driftV*dt + noiseV, 0);
      }
      const drift = useDrift ? 0.03 : 0;
      let jump = 1;
      if (useJump && rnd() < 0.5*dt) jump = Math.exp(-0.1 + 0.15*gauss());
      path.push(path[t] * Math.exp((drift - 0.5*vol*vol)*dt + vol*Math.sqrt(dt)*z1) * jump);
    }
    traces.push({x:times, y:path, mode:'lines', line:{width:1}, showlegend:false});
  }
  Plotly.newPlot('toggle-plot', traces, {title:'Engine Toggle Simulator', xaxis:{title:'Time (years)'}, yaxis:{title:'Price'}}, {responsive:true});
}
document.addEventListener('DOMContentLoaded', runToggle);
</script>
