import pathlib
s = pathlib.Path('c1327.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if ((v.kind === 'obj' || v.kind === 'safe') && a.mut === 'armor') dmg *= CHAPTER ? 1.5 : 2;",
    "    if ((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v)) /* c1328: 보스 차량 · 군 차량은 기계 적 — 덩치의 사물 1.5배 없음 */ && a.mut === 'armor') dmg *= CHAPTER ? 1.5 : 2;")
rep("&& !chTzHit && v && (v.kind === 'citizen' || v.kind === 'drone') && !v.dead && v.hp > 0) {   // c1018: 분노 — 흡혈 · 치명타",
    "&& !chTzHit && v && (v.kind === 'citizen' || v.kind === 'drone' || (v.kind === 'obj' && chMach(v)) /* c1328: 보스 차량 · 군 차량도 적 */) && !v.dead && v.hp > 0) {   // c1018: 분노 — 흡혈 · 치명타")
import pathlib; pathlib.Path('c1328_patch.py').write_text('C1328_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
