import pathlib
s = pathlib.Path('c1337.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  const chLimFast = (b, x, z) => CH_LIM && b.limW && me && Math.hypot(x - me.foot.x, z - me.foot.z) > me.sense + CH_LIM_FR ? 5 : 1;   // c1333: 내 시야 밖 웨이브 적은 5배 빠르게 (시야 안에 들어오면 보통)",
    "  const chLimFar = (b, x, z) => !!(CH_LIM && b.limW && me && Math.hypot(x - me.foot.x, z - me.foot.z) > me.sense + CH_LIM_FR);   // c1338: 내 시야 밖 웨이브 적은 내 달리기 속도와 똑같이 (운동화 · 변이까지 그대로 — 시야 안에 들어오면 보통) · c1333: 5배")
rep("const f = chLimFast(c, c.foot.x, c.foot.z) > 1;", "const f = chLimFar(c, c.foot.x, c.foot.z);")
rep("      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, copSpeed(c) * chLimFast(c, c.foot.x, c.foot.z));", "      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, chLimFar(c, c.foot.x, c.foot.z) ? me.speed : copSpeed(c));")
rep("      toward(c, me.foot.x, me.foot.z, copSpeed(c) * chLimFast(c, c.foot.x, c.foot.z));", "      toward(c, me.foot.x, me.foot.z, chLimFar(c, c.foot.x, c.foot.z) ? me.speed : copSpeed(c));")
rep("if (c.limFv && c.mopHunt) c.vel.copy(wantV);", "if (c.limFv && c.mopHunt) { c.vel.copy(wantV); const l = c.vel.length(); if (l > 1e-6) c.vel.multiplyScalar(me.speed / l); }   /* c1338: 수비형 · 하양 배수 없이 딱 내 속도 */")
rep("      const sp = CH_DRONE_SPEED * dt * (!t || dist > CH_DRONE_RANGE * 0.8 ? chLimFast(d, d.x, d.z) : 1)   /* c1333: 다가갈 때만 */", "      const sp = ((!t || dist > CH_DRONE_RANGE * 0.8) && chLimFar(d, d.x, d.z) ? me.speed : CH_DRONE_SPEED) * dt   /* c1338: 시야 밖에서 다가갈 때는 내 속도 */")
import pathlib; pathlib.Path('c1338_patch.py').write_text('C1338_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
