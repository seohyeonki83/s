import pathlib
s = pathlib.Path('c1288.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  function chObjText() {", """  let chMeSec = -1;   /* c1289: 내가 마지막으로 있던 단락 */
  function chSecIdx(x, z) { for (let i = 0; i < chSecs.length; i++) { const S = chSecs[i]; if (x >= S.x0 && x <= S.x1 && z >= S.z0 && z <= S.z1) return i; } return -1; }
  function chMopFar(e) {   /* c1289: 보스를 깬 뒤 다른 단락에 있는 적은 잔당에서 뺀다 (단락 사이 틈 · 건널목에 있으면 센다) */
    if (!chSecs.length || !me) return false; const m = chSecIdx(me.foot.x, me.foot.z); if (m >= 0) chMeSec = m; if (chMeSec < 0) return false;
    const p = e.foot || e; const x = p.x !== undefined ? p.x : e.x, z = p.z !== undefined ? p.z : e.z; if (x === undefined) return false;
    const s = chSecIdx(x, z); return s >= 0 && s !== chMeSec;
  }
  function chObjText() {""")
rep("const n = bodies.filter((b) => b.kind === 'citizen' && (b.tkU || b.cvy || (b.disp && !chBossAlive()))).length + cars.filter((c) => c.disp && !c.wreck && c.state !== 'parked' && !chBossAlive()).length + chDrones.filter((d) => d.cvy && !d.dead).length + chTanks.filter((t) => !t.wreck).length + chCvy.filter((c) => !c.wreck && !c.crewOut).length;",
"const ba = chBossAlive(), fr = (e) => !ba && chMopFar(e), n = bodies.filter((b) => b.kind === 'citizen' && (b.tkU || b.cvy || (b.disp && !ba)) && !fr(b)).length + cars.filter((c) => c.disp && !c.wreck && c.state !== 'parked' && !ba && !fr(c)).length + chDrones.filter((d) => d.cvy && !d.dead && !fr(d)).length + chTanks.filter((t) => !t.wreck && !fr(t)).length + chCvy.filter((c) => !c.wreck && !c.crewOut && !fr(c)).length;   /* c1289: 다른 단락 적 빼고 */")
rep("!cars.some((c) => c.tkWave && !c.wreck && !c.crewOut && c.state !== 'parked') && !bodies.some((b) => b.kind === 'citizen' && (b.tkU || b.cvy || b.disp)) && !cars.some((c) => c.disp && !c.wreck && c.state !== 'parked')) chSf.won = true;",
"!cars.some((c) => c.tkWave && !c.wreck && !c.crewOut && c.state !== 'parked' && !chMopFar(c)) && !bodies.some((b) => b.kind === 'citizen' && (b.tkU || b.cvy || b.disp) && !chMopFar(b)) && !cars.some((c) => c.disp && !c.wreck && c.state !== 'parked' && !chMopFar(c))) chSf.won = true;   /* c1289: 다른 단락 잔당은 빼고 */")
pathlib.Path('c1289_patch.py').write_text('C1289_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
