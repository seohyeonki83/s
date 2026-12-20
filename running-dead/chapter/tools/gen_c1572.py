import pathlib
s = pathlib.Path('c1571.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("for (let i = 0; i < 3; i++) { const a = a0 + i * Math.PI * 2 / 3 + rand(-0.5, 0.5); chTcTrainee(Math.cos(a) * R, Math.sin(a) * R).mopHunt = true; } }",
    "for (let i = 0; i < 5; i++) { const a = a0 + i * Math.PI * 2 / 5 + rand(-0.3, 0.3) /* c1572: 3 → 5 */; chTcTrainee(Math.cos(a) * R, Math.sin(a) * R).mopHunt = true; } }\n"
    "    chC.mid = []; for (const M of chC.fac) { const mx = M.x / 2, mz = M.z / 2;   /* c1572: 보스와 나 사이 가운데 — 훈련 로봇 2 · 훈련병 2 (서 있다가 1분 뒤 나에게 돌진 · 그 전에 다가가면 싸운다) */\n"
    "      [[-0.9, -0.9, 'trbot'], [0.9, 0.9, 'trbot'], [-0.9, 0.9, 'tr'], [0.9, -0.9, 'tr']].forEach(([dx, dz, t]) => { const c = t === 'tr' ? chTcTrainee(mx + dx, mz + dz) : chTcTrBot(mx + dx, mz + dz); c.met = false; c.sleep = true; chC.mid.push(c); }); }")
rep("if (live) { C.T += dt; chB.actT += dt; }", "if (live) { C.T += dt; chB.actT += dt; }\n    if (C.mid && C.T >= 60) { for (const c of C.mid) if (c.kind === 'citizen' && c.hp > 0 && bodies.includes(c)) { c.met = true; c.sleep = false; c.mopHunt = true; } C.mid = null; }   /* c1572: 1분 뒤 가운데 무리가 나에게 돌진 */")
pathlib.Path('c1572_patch.py').write_text('C1572_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
