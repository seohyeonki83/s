import pathlib
s = pathlib.Path('c1576.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("      for (const c of bodies) {               // v235: 뿌리는 순간 딱 한 번",
    "      const chZ = CHAPTER && fresh.length ? chCashZs[chCashZs.length - 1] : null;   /* c1577: 녹색 원 안이면 홀린다 (원이 돈다발 하나하나의 거리보다 넓게 그려져 원 가장자리 사람은 안 홀렸다) */\n"
    "      for (const c of bodies) {               // v235: 뿌리는 순간 딱 한 번")
rep("          if (d > SIGHT * cashK() || blocked(c.foot.x, c.foot.z, k.x, k.z)) continue;\n          k.who.add(c); bd = Math.min(bd, d);",
    "          if ((chZ ? Math.hypot(c.foot.x - chZ.m.position.x, c.foot.z - chZ.m.position.z) > chZ.R : d > SIGHT * cashK()) || blocked(c.foot.x, c.foot.z, k.x, k.z)) continue;\n          k.who.add(c); bd = Math.min(bd, d);")
rep("    const s = seeCash(c, SIGHT * cashK());\n    if (!s) { enterNormal(c); return; }",
    "    const s = seeCash(c, CHAPTER ? Infinity /* c1577: 원 안에서 홀린 사람은 돈다발이 좀 멀어도 간다 */ : SIGHT * cashK());\n    if (!s) { enterNormal(c); return; }")
pathlib.Path('c1577_patch.py').write_text('C1577_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
