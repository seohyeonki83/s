import pathlib
s = pathlib.Path('c1334.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("      chExact = true; const c = chPut(x, z, { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, '', null); chExact = false; c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (t) mutate(c, t); N++; return; } };\n    for (let i = 0; i < 5 * (S.ally || 0); i++) put(null); for (let i = 0; i < (S.hyd || 0); i++) put('hydra'); for (let i = 0; i < (S.arm || 0); i++) put('armor');",
    "      if (t) { chExact = true; const c = chBoss({ x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, t, x, z); chExact = false; c.sleep = false; c.met = true; makeZombie(c); c.sleep = false;   /* c1335: 맵에서 얻는 덩치 · 히드라와 똑같이 (수감자 → 감염 → 영구 변이 · 보석 표시) — 획득창 · 카메라는 빼고 */\n        { const k = pendingAward.lastIndexOf('mut:' + t); if (k >= 0) pendingAward.splice(k, 1); const m = chMutFoc.indexOf(c); if (m >= 0) chMutFoc.splice(m, 1); } N++; return; }\n      chExact = true; const c = chPut(x, z, { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, '', null); chExact = false; c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; N++; return; } };\n    for (let i = 0; i < (S.hyd || 0); i++) put('hydra'); for (let i = 0; i < (S.arm || 0); i++) put('armor'); for (let i = 0; i < 5 * (S.ally || 0); i++) put(null);   /* c1335: 덩치 · 히드라 먼저 (내 바로 옆) */")
rep("    if (!paused) { const t0 = performance.now(); stepWorld(dt); chPerf(now, performance.now() - t0); }", "    if (!paused && !(CH_LIM && chLdxWait) /* c1335: 한계 도전 — [침투하기]를 누를 때까지 판이 안 돈다 (동료가 먼저 흩어지지 않게) */) { const t0 = performance.now(); stepWorld(dt); chPerf(now, performance.now() - t0); }")
import pathlib; pathlib.Path('c1335_patch.py').write_text('C1335_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
