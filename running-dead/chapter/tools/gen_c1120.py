import pathlib
s = pathlib.Path('c1119.mjs').read_text()
A = "  function chShotgun(c, z) {"
B = "      landHit(c, t, t === me && hasVest ? dmg * vestK(lvE('vest')) : dmg);\n      if (CHAPTER) chBloodHit(t.foot.x - (ex / e) * RADIUS * 0.5, t.foot.z - (ez / e) * RADIUS * 0.5, Math.atan2(ez, ex), 0.5);"
C = "      landHit(c, t, dmg); chBloodHit(t.foot.x - (ex / e) * RADIUS * 0.5, t.foot.z - (ez / e) * RADIUS * 0.5, Math.atan2(ez, ex), 0.5, t);"
for x in (A, B, C): assert s.count(x) == 1, x
R = [(A, "  const chSgBand = (e, R) => e < R / 3 ? 1.5 : e < R * 2 / 3 ? 1 : 0.5;   /* c1120: 진압 샷건 3단계 — 가까움 1.5 · 중간 1 · 멂 0.5 (3배 차, 세 단계 평균 = 예전) */\n" + A),
     (B, B.replace("landHit(c, t, t === me && hasVest ? dmg * vestK(lvE('vest')) : dmg);", "landHit(c, t, (t === me && hasVest ? dmg * vestK(lvE('vest')) : dmg) * chSgBand(e, R) /* c1120 */);")),
     (C, C.replace("landHit(c, t, dmg);", "landHit(c, t, dmg * chSgBand(e, R) /* c1120 */);"))]
pathlib.Path('c1120_patch.py').write_text('C1120_R = ' + repr(R) + '\n'); print('GEN_OK')
