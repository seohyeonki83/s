import pathlib
s = pathlib.Path('c1333.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  const chLimFast = (b, x, z) => CH_LIM && b.limW && me && Math.hypot(x - me.foot.x, z - me.foot.z) > me.sense ? 5 : 1;", "  const CH_LIM_FR = 2;   // c1334: 빠른 구역 = 내 시야보다 2칸 바깥부터\n  const chLimFast = (b, x, z) => CH_LIM && b.limW && me && Math.hypot(x - me.foot.x, z - me.foot.z) > me.sense + CH_LIM_FR ? 5 : 1;")
rep("  function updateCitizen(c, dt) {\n", "  function updateCitizen(c, dt) {\n    if (CH_LIM && c.limW) { const f = chLimFast(c, c.foot.x, c.foot.z) > 1; if (c.limFv && !f) { const l = c.vel.length(), m = copSpeed(c); if (l > m) c.vel.multiplyScalar(m / l); } c.limFv = f; }   /* c1334: 빠른 구역을 벗어나는 순간 보통 속도로 (미끄러지지 않게 — 감속 없이 즉시) */\n")
rep("    steer(c.vel, wantV, accelOf(c) * dt);", "    steer(c.vel, wantV, accelOf(c) * dt); if (c.limFv && c.mopHunt) c.vel.copy(wantV);   /* c1334: 빠른 구역에선 가속 없이 바로 그 속도 */")
import pathlib; pathlib.Path('c1334_patch.py').write_text('C1334_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
