import pathlib
s = pathlib.Path('c1563.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("* 2 / 3 * 0.8 /* c1554: 보스 체력 20% ↓ */", "* 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */ /* c1554: 보스 체력 20% ↓ */")
rep("* 2 / 3 * 0.8 /* c1554: 보스 기관포 체력 20% ↓ */", "* 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */ /* c1554: 보스 기관포 체력 20% ↓ */")
rep("    M.lv = k; M.sc = CH_TC_SC[k];", """    if (k > (M.hpLv || 0)) { const up = CH_TC_LV.filter((j) => j > (M.hpLv || 0) && j <= k).length; M.hpLv = k; for (const b of [M.body].concat(M.tur)) if (b && b.kind === 'citizen' && b.hp > 0) { b.hp0 = b.hp0 || b.maxHp; const a = b.hp0 * 0.1 * up; b.maxHp += a; b.hp += a; } }   /* c1564: 변신마다 최대 체력 +10% (처음 체력 기준) · 늘어난 만큼 회복 */
    M.lv = k; M.sc = CH_TC_SC[k];""")
pathlib.Path('c1564_patch.py').write_text('C1564_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
