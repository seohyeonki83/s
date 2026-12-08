import pathlib
s = pathlib.Path('c1182.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("chMixOut(); chWhiteY30(); }", "chMixOut(); chWhiteY30(); chColorUp(); }")
rep("  function chWhiteY30() {", """  function chColorUp() {                       // c1183: 맵 전체 노랑 10% → 주황 · 주황 10% → 빨강 (같은 자리에 새로 세우고 원래 사람은 뺀다)
    const ok = (b) => b.kind === 'citizen' && b !== me && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier;
    const sh = (L) => L.sort(() => Math.random() - 0.5);
    const Y = sh(bodies.filter((b) => ok(b) && b.guard && !b.attacker)), O = sh(bodies.filter((b) => ok(b) && b.attacker && !b.vig));
    const job = [...Y.slice(0, Math.round(Y.length * 0.1)).map((b) => [b, 'attacker']), ...O.slice(0, Math.round(O.length * 0.1)).map((b) => [b, 'vig'])];
    const gone = new Set(); chExact = true;
    for (const [s, t] of job) {
      const c = chPut(s.foot.x, s.foot.z, s.area, t, s.home || undefined); if (s.space) c.space = s.space; if (s.spotK) c.spotK = s.spotK;
      for (const o of [s.mesh, s.hpBar, s.icon, s.gauge, s.mark, s.tracer, s.tracer2]) if (o && o.parent) o.parent.remove(o);
      s.kind = 'gone'; gone.add(s);
      if (chPop) { for (const Z of chPop.one) for (const k of ['', 'guard']) { const P = Z[k], j = P && P.list ? P.list.indexOf(s) : -1; if (j >= 0) { P.list.splice(j, 1); P.want = Math.max(0, P.want - 1); } }
        for (const G of [...chPop.gangs, ...chPop.wg]) { const j = G.members ? G.members.indexOf(s) : -1; if (j >= 0) { G.members.splice(j, 1); if (G.types && G.types.length > G.members.length) G.types.splice(Math.min(j, G.types.length - 1), 1); } } }
    }
    chExact = false;
    if (chPop) { chPop.gangs = chPop.gangs.filter((G) => !G.members || G.members.length); chPop.wg = chPop.wg.filter((G) => !G.members || G.members.length); }
    let w = 0; for (const b of bodies) if (!gone.has(b)) bodies[w++] = b; bodies.length = w;
  }
  function chWhiteY30() {""")
pathlib.Path('c1183_patch.py').write_text('C1183_R = ' + repr(R) + '\n'); print('GEN_OK')
