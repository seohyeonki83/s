import pathlib
s = pathlib.Path('c1223.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 빨강 · 노랑 · 주황 · 일반 경찰 빼고 적 1% ↓ (체력 · 공격) — c1218 과 같은 대상
POL = "c.police && !c.sg && !c.military && !c.soldier && !c.sniper"
rep("/* c1218: 빨강 · 노랑 · 주황 · 경찰 빼고 2% ↓ */", "/* c1218: 빨강 · 노랑 · 주황 · 경찰 빼고 2% ↓ */ * (" + POL + " ? 1 : 0.99) /* c1224: 빨강 · 노랑 · 주황 · 경찰 빼고 1% ↓ */")
rep("? 1 : 0.98) /* c1218 */", "? 1 : 0.98) /* c1218 */ * (" + POL.replace('c.', 'a.') + " ? 1 : 0.99) /* c1224 */")
rep("c.sg = true; c.hp = c.maxHp = c.maxHp * 0.98 /* c1218", "c.sg = true; c.hp = c.maxHp = c.maxHp * 0.99 /* c1224: 진압 로봇 1% ↓ */ * 0.98 /* c1218")
rep("c1218 · c1222 */", "c1218 · c1222 · c1224 */")
rep("0.98 * 0.98 * 0.99 * 0.99 * 0.98 * 0.99 /*", "0.98 * 0.98 * 0.99 * 0.99 * 0.98 * 0.99 * 0.99 /*")
rep("0.98 * 0.99,", "0.98 * 0.99 * 0.99,")
rep("0.98 /* c1218 */ * 0.99 /* c1222 */;", "0.98 /* c1218 */ * 0.99 /* c1222 */ * 0.99 /* c1224 */;")
pathlib.Path('c1224_patch.py').write_text('C1224_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
