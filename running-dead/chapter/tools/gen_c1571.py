import pathlib
s = pathlib.Path('c1570.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("4.78 + 13.166 / 3", "4.78 + 13.166 / 3 * 0.75 /* c1571: 4분의 1 더 줄임 */", 2)
rep("x = rand(x0 + 1.4, x1 - 1.4), z = rand(z0 + 1.4, z1 - 1.4), ok = (dx, dz)", "x = CH_TD ? sx * (Q - 1.3) : rand(x0 + 1.4, x1 - 1.4), z = CH_TD ? sz * (Q - 1.3) : rand(z0 + 1.4, z1 - 1.4) /* c1571: 타입 D — 구역 바깥 모서리 끝 */, ok = (dx, dz)")
rep("        if (!ok(0, 0) || !ok(m, 0)", "        if (CH_TD) {} else if (!ok(0, 0) || !ok(m, 0)")
rep("if (CH_TYPEC && !CH_TD) { chTcSafes(); chTcOutSafes(); }", "if (CH_TYPEC && !CH_TD) { chTcSafes(); chTcOutSafes(); } if (CH_TD) chTcOutSafes() /* c1571: 타입 D — 모서리 상자 4개 */;")
rep('t.hp = t.maxHp = t.maxHp * 3 * 5000 / 2571.6689857686706 * 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */', 't.hp = t.maxHp = t.maxHp * 3 * 5000 / 2571.6689857686706 * 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */ * 1.2 /* c1571: 기본 체력 20% ↑ */')
pathlib.Path('c1571_patch.py').write_text('C1571_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
