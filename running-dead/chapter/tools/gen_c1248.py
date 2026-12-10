import pathlib
s = pathlib.Path('c1247.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1248: 전체 1% ↓ (보스 제외: 장갑차 · 불도저 · 건트럭 · 보스 인간)
rep("c.maxHp *= CH_SK * CH_E7H * 0.97 * 0.99 /* c1191", "c.maxHp *= (c.boss ? 1 : 0.99) /* c1248: 보스 빼고 전체 1% ↓ */ * CH_SK * CH_E7H * 0.97 * 0.99 /* c1191")
rep("dmg *= 0.97 * 0.99 /* c1191: 전체 1% ↓ */", "dmg *= (a.boss || a.gtCar || a.kind === 'tank' ? 1 : 0.99) /* c1248: 보스 빼고 전체 1% ↓ */ * 0.97 * 0.99 /* c1191: 전체 1% ↓ */")
rep("0.99 * 1.01 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99 /* c1171", "0.99 * 1.01 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99 /* c1171")
rep("c1244 · c1245 · c1246 */", "c1244 · c1245 · c1246 · c1248 */")
pathlib.Path('c1248_patch.py').write_text('C1248_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
