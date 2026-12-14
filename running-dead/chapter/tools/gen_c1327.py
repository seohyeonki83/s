import pathlib
s = pathlib.Path('c1326.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if ((v.kind === 'obj' || v.kind === 'safe') && (a === me || (CHAPTER && a.kind === 'ally')) && owned.crowbar) dmg *= 1 + (CHAPTER ? gE('crowbar') / 100",
    "    if ((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v)) /* c1327: 보스 차량 · 군 차량은 사물이 아니라 적 — 건물 보너스 없음 (기계 보너스만) */ && (a === me || (CHAPTER && a.kind === 'ally')) && owned.crowbar) dmg *= 1 + (CHAPTER ? gE('crowbar') / 100")
import pathlib; pathlib.Path('c1327_patch.py').write_text('C1327_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
