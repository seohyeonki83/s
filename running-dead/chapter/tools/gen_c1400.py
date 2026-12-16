import pathlib
s = pathlib.Path('c1399.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.tgT = 0.3; let b = null, bd = c.sense || SENSE; for (const z of zombies) { if (!ok(z)) continue; const e = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (e < bd) { bd = e; b = z; } } c.tgZ = b; }", "let b = null, bd = c.sense || SENSE; for (const z of zombies) { if (!ok(z)) continue; const e = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (e < bd) { bd = e; b = z; } } c.tgZ = b; c.tgT = b ? 2 : 0.3; }   /* c1400: 한번 정한 타겟은 2초 동안 못 바꾼다 (죽거나 좀비가 아니게 되면 바로 다시) · 못 찾았으면 0.3초마다 다시 본다 */")
import pathlib; pathlib.Path('c1400_patch.py').write_text('C1400_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
