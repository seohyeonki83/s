import pathlib
s = pathlib.Path('c1553.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.tcTur || c.tcRoof ? 2 * 2 * 2 / 3", "c.tcTur || c.tcRoof ? 2 * 2 * 2 / 3 * 0.7 /* c1554: 보스 터렛 공격 30% ↓ */", 2)
rep("c.tcHalf ? 0.5 /*", "c.tcHalf ? c.tcHalf /* c1554: 보스 저격 터렛 — 지붕 0.7 · 4단계 0.5 × 0.7 */ /*")
rep("b.tcHalf = !!P.me1;", "b.tcHalf = P.me1 ? 0.5 * 0.7 : 0.7;")
rep("* 7000 / 10065.288258667504 * 2 / 3 /* c1543", "* 7000 / 10065.288258667504 * 2 / 3 * 0.8 /* c1554: 보스 체력 20% ↓ */ /* c1543")
rep("t.maxHp * 3 * 5000 / 2571.6689857686706 * 2 / 3 /* c1543", "t.maxHp * 3 * 5000 / 2571.6689857686706 * 2 / 3 * 0.8 /* c1554: 보스 기관포 체력 20% ↓ */ /* c1543")
pathlib.Path('c1554_patch.py').write_text('C1554_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
