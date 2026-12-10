import pathlib
s = pathlib.Path('c1232.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 빨강 · 노랑 · 주황 · 일반 경찰 빼고 적 1% ↓ (체력 · 공격) — c1224 와 같은 대상
POL = "c.police && !c.sg && !c.military && !c.soldier && !c.sniper"
rep("/* c1230: 경찰만 1% ↓ */", "/* c1230: 경찰만 1% ↓ */ * (" + POL + " ? 1 : 0.99) /* c1233: 빨강 · 노랑 · 주황 · 경찰 빼고 1% ↓ */")
rep("? 0.99 : 1) /* c1230 */)", "? 0.99 : 1) /* c1230 */ * (" + POL.replace('c.', 'a.') + " ? 1 : 0.99) /* c1233 */)")
rep("/* c1230: 경찰 1% ↓ 는 진압 로봇엔 안 감 */", "/* c1230: 경찰 1% ↓ 는 진압 로봇엔 안 감 */ * 0.99 /* c1233: 진압 로봇 1% ↓ */")
rep("0.99 * 1.01 * 0.99 /* c1171", "0.99 * 1.01 * 0.99 * 0.99 /* c1171")
rep("c1226 · c1229 */", "c1226 · c1229 · c1233 */")
rep("0.99 * 0.99 * 1.01 * 0.99,", "0.99 * 0.99 * 1.01 * 0.99 * 0.99,")
rep("1.01 /* c1226 */ * 0.99 /* c1229 */;", "1.01 /* c1226 */ * 0.99 /* c1229 */ * 0.99 /* c1233 */;")
pathlib.Path('c1233_patch.py').write_text('C1233_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
