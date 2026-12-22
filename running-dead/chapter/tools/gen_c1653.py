import pathlib
s = pathlib.Path('c1652.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1653: 공장이 터지면 3개 — 무기 하나 + 장비 하나 + 무기 · 장비 중 랜덤 하나 ──
rep("chTcDrop(M.x + 0.8, M.z, 'g') /* c1595: 보스 몸통 — 무기 하나 + 장비 하나 */", "chTcDrop(M.x + 0.8, M.z, 'g') /* c1595: 보스 몸통 — 무기 하나 + 장비 하나 */; chTcDrop(M.x, M.z + 1.4, false) /* c1653: + 무기 · 장비 중 랜덤 하나 */")
pathlib.Path('c1653_patch.py').write_text('C1653_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
