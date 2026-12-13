import pathlib
s = pathlib.Path('c1316.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("0.75 /* c1301: 히드라 기본 사거리 25% ↓ (나 · 동료 · 맵 전부) */", "0.5625 /* c1301: 히드라 기본 사거리 25% ↓ (나 · 동료 · 맵 전부) · c1317: 거기서 25% 더 ↓ (0.75 × 0.75) */")
rep("      for (const d of chDrones) if (d.cvy && !d.dead) P.push([d.x, d.z]);\n    }\n    return P;",
    "      for (const d of chDrones) if (d.cvy && !d.dead) P.push([d.x, d.z]);\n      if (!chBossAlive()) return P.filter((q) => !chMopFar({ x: q[0], z: q[1] }));   /* c1317: 보스를 깬 뒤 다른 단락 적은 미니맵 해골에서도 뺀다 (잔당 수 · 가장자리 해골과 같은 규칙) */\n    }\n    return P;")
import pathlib
pathlib.Path('c1317_patch.py').write_text('C1317_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
