import pathlib
s = pathlib.Path('c1427.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (CHAPTER && a && (a === me || a.kind === 'ally') && owned.crowbar && chMach(v)) dmg *=", "if (CHAPTER && a && (a === me || a.kind === 'ally') && owned.crowbar && chMach(v) && !v.tbFac /* c1428: 공장은 건물 (아래 건물 보너스) */) dmg *=")
rep("if ((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v)) /* c1327", "if ((((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v))) || (CHAPTER && v.tbFac) /* c1428: 타입 B 공장 = 건물 */) /* c1327")
import pathlib; pathlib.Path('c1428_patch.py').write_text('C1428_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
