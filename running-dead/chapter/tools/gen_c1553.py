import pathlib
s = pathlib.Path('c1552.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("""    let far = -1, F = []; for (const q of L) { const d = Math.hypot(q.x - w.mx, q.z - w.mz); if (d > far + 1e-4) { far = d; F = [q]; } else if (d > far - 1e-4) F.push(q); }
    const Q = F[Math.floor(Math.random() * F.length)], [x, z] = chTcW(Q, Q.hx + 3.6, 0);
    teamsSpawned++; chBanner.push('tcb' + w.u);
    if (w.u === 'b') chBossSpawn({ at: [x, z] }, 'gtruck'); else if (w.u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z);
    Q.pop = 0.6;""", """    /* c1553: 중간 보스 2마리 — 부서진 공장에서 먼 살아 있는 공장 2곳 · 1곳만 남으면 나머지 1마리는 부서진 공장 자리 중 랜덤 한 곳 (지금 공장이 와 있을 거리) */
    const A = L.map((q) => [Math.hypot(q.x - w.mx, q.z - w.mz) + Math.random() * 1e-3, q]).sort((a, b) => b[0] - a[0]).slice(0, 2).map((e) => e[1]);
    if (A.length < 2) { const Dd = CH_TC_D0 + (CH_TC_D1 - CH_TC_D0) * Math.min(1, chC.T / CH_TC_MOVE), G = chC.fac.filter((q) => q.dead && Math.hypot(q.x - w.mx, q.z - w.mz) > 1e-3), P = G.length ? G : chC.fac.filter((q) => q.dead), q = P[Math.floor(Math.random() * P.length)]; A.push({ x: -q.ux * Dd, z: -q.uz * Dd, g: q.g, sc: q.sc, hx: q.hx, ghost: true }); }
    teamsSpawned++; chBanner.push('tcb' + w.u);
    for (const Q of A) { const [x, z] = chTcW(Q, Q.hx + 3.6, 0);
      if (w.u === 'b') chBossSpawn({ at: [x, z] }, 'gtruck'); else if (w.u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z);
      if (!Q.ghost) Q.pop = 0.6; }""")
rep("/ L.length * Math.pow(0.9,", "/ L.length * 0.8 /* c1553: 출동 20% 빠르게 */ * Math.pow(0.9,")
pathlib.Path('c1553_patch.py').write_text('C1553_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
