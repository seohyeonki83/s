import pathlib
s = pathlib.Path('c1229.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 일반 경찰만 1% ↓ (체력 · 공격) — 진압 로봇은 그대로 (경찰로 만들어질 때 깎인 것 되돌림)
POL = "c.police && !c.sg && !c.military && !c.soldier && !c.sniper"
rep("/* c1229: 빨강 · 노랑 · 주황 빼고 1% ↓ */", "/* c1229: 빨강 · 노랑 · 주황 빼고 1% ↓ */ * (" + POL + " ? 0.99 : 1) /* c1230: 경찰만 1% ↓ */")
rep("* 0.99 /* c1229 */)", "* 0.99 /* c1229 */ * (" + POL.replace('c.', 'a.') + " ? 0.99 : 1) /* c1230 */)")
rep("c.sg = true; c.hp = c.maxHp = c.maxHp * 0.99 /* c1224", "c.sg = true; c.hp = c.maxHp = c.maxHp / 0.99 /* c1230: 경찰 1% ↓ 는 진압 로봇엔 안 감 */ * 0.99 /* c1224")
pathlib.Path('c1230_patch.py').write_text('C1230_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
