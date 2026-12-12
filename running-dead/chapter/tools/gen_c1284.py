import pathlib
s = pathlib.Path('c1283.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 0.99 /* c1280: 빨강 · 노랑 · 주황 빼고 1% ↓ */)", "* 0.99 /* c1280: 빨강 · 노랑 · 주황 빼고 1% ↓ */ * (c.police && !c.sg && !c.military && !c.soldier && !c.sniper ? 1 : 0.99) /* c1284: 빨강 · 노랑 · 주황 · 경찰 빼고 1% ↓ */)")
rep("* 0.99 /* c1280 */);", "* 0.99 /* c1280 */ * (a.police && !a.sg && !a.military && !a.soldier && !a.sniper ? 1 : 0.99) /* c1284 */);")
rep("* 0.99 /* c1280 */,", "* 0.99 /* c1280 */ * 0.99 /* c1284 */,")
rep("* 0.99 /* c1280 */ * 1.01 /* c1250", "* 0.99 /* c1280 */ * 0.99 /* c1284 */ * 1.01 /* c1250")
rep("c.maxHp * 1.25 /* c1268: 진압 로봇 체력 25% ↑ */", "c.maxHp * 0.99 /* c1284: 진압 로봇 1% ↓ (경찰로 만들어져서 위에서 빠짐) */ * 1.25 /* c1268: 진압 로봇 체력 25% ↑ */")
pathlib.Path('c1284_patch.py').write_text('C1284_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
