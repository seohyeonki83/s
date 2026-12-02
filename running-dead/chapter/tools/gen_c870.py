import pathlib, re
s = pathlib.Path('c869.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c870: 바깥(건물 밖) 하양 · 노랑의 21%를 바꾼다 — 경찰 7% · 빨강 7% · 주황 7%. 장소 상관없이 지도 전체에 골고루 (12칸 칸마다 21%씩) ══
rep("chCull15(); chOrange10(); chMixOut(); }", "chCull15(); chOrange10(); chStreetMix(); chMixOut(); }")
rep("  function chMixOut() {", r'''  function chStreetMix() {                     /* c870: 바깥 하양 · 노랑의 21% → 경찰 · 빨강 · 주황 각 7% (같은 자리에 새로 세우고 원래 사람은 뺀다) */
    const R = 12, K = 0.21;
    const L = bodies.filter((b) => b.kind === 'citizen' && !b.police && !b.attacker && !b.robot && !b.boss && !b.fixed && b !== me && !b.space && !spaceOf(b.foot.x, b.foot.z));
    const cell = (b) => Math.floor(b.foot.x / R) * 8192 + Math.floor(b.foot.z / R), C = new Map();
    for (const b of L) { const k = cell(b); let a = C.get(k); if (!a) C.set(k, a = []); a.push(b); }
    const pick = []; let q = Math.random();
    for (const k of [...C.keys()].sort((a, b) => a - b)) { const a = C.get(k).sort(() => Math.random() - 0.5); for (const b of a) { q += K; if (q >= 1) { q -= 1; pick.push(b); } } }   // 칸마다 21%씩 — 몰린 곳에도 그만큼 섞인다
    const T = []; for (let i = 0; i < pick.length; i++) T.push(['police', 'vig', 'attacker'][i % 3]); T.sort(() => Math.random() - 0.5);
    const gone = new Set(); chExact = true;
    pick.forEach((s, i) => {
      const x = s.foot.x, z = s.foot.z, t = T[i];
      const c = t === 'police' ? chPut(x, z, chRoamArea(x, z), 'police') : chPut(x, z, s.area, t); if (t === 'police') c.street = true;   /* 배회 경찰 (chCop의 노랑 섞기는 빼고) */
      if (s.spotK) c.spotK = s.spotK;
      for (const o of [s.mesh, s.hpBar, s.icon, s.gauge, s.mark, s.tracer, s.tracer2]) if (o && o.parent) o.parent.remove(o);
      s.kind = 'gone'; gone.add(s);
      if (chPop) { for (const Z of chPop.one) for (const k of ['', 'guard']) { const P = Z[k], j = P.list.indexOf(s); if (j >= 0) { P.list.splice(j, 1); P.want = Math.max(0, P.want - 1); } }
        for (const G of [...chPop.gangs, ...chPop.wg]) { const j = G.members ? G.members.indexOf(s) : -1; if (j >= 0) { G.members.splice(j, 1); if (G.types && G.types.length > G.members.length) G.types.splice(Math.min(j, G.types.length - 1), 1); } } }
    });
    chExact = false;
    if (chPop) { chPop.gangs = chPop.gangs.filter((G) => !G.members || G.members.length); chPop.wg = chPop.wg.filter((G) => !G.members || G.members.length); }
    let w = 0; for (const b of bodies) if (!gone.has(b)) bodies[w++] = b; bodies.length = w;
    chStreetMixN = [L.length, pick.length];
  }
  let chStreetMixN = [0, 0];
  function chMixOut() {''')
pathlib.Path('c870_patch.py').write_text('C870_R = ' + repr(R) + '\n')
print(len(R))
