import pathlib
s = pathlib.Path('c1428.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
F = " && !(CHAPTER && v.tbFac) /* c1429: 공장 = 사물 */"
rep("(v.kind === 'citizen' || v.kind === 'drone' || (v.kind === 'obj' && v.car && (v.car.tank || v.car.cvy)))) { chGk", "(v.kind === 'citizen' || v.kind === 'drone' || (v.kind === 'obj' && v.car && (v.car.tank || v.car.cvy)))" + F + ") { chGk")
rep("(v.kind === 'citizen' || v.kind === 'drone' || (v.kind === 'obj' && chMach(v)) /* c1328", "(v.kind === 'citizen' && !(CHAPTER && v.tbFac) /* c1429: 공장 = 사물 — 분노 흡혈 · 치명타 없음 */ || v.kind === 'drone' || (v.kind === 'obj' && chMach(v)) /* c1328")
rep("if ((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v)) /* c1328: 보스 차량 · 군 차량은 기계 적 — 덩치의 사물 1.5배 없음 */ && a.mut === 'armor')", "if ((((v.kind === 'obj' || v.kind === 'safe') && !(CHAPTER && chMach(v))) || (CHAPTER && v.tbFac) /* c1429: 공장 = 사물 — 덩치 1.5배 */) /* c1328: 보스 차량 · 군 차량은 기계 적 — 덩치의 사물 1.5배 없음 */ && a.mut === 'armor')")
rep("&& (v.kind === 'citizen' ||   /* c485", "&& ((v.kind === 'citizen' && !(CHAPTER && v.tbFac) /* c1429: 공장 = 사물 — 덩치 범위 공격 안 퍼진다 */) ||   /* c485")
rep("if (CHAPTER && a && isZombie(a) && (v.kind === 'obj' || (v.kind === 'safe' && !v.dead))) chHitDust(a, v);", "if (CHAPTER && a && isZombie(a) && (v.kind === 'obj' || (v.kind === 'safe' && !v.dead) || v.tbFac /* c1429 */)) chHitDust(a, v);")
rep("  function gooOn(c, T) {", "  function gooOn(c, T) {\n    if (CHAPTER && c.tbFac) return;   /* c1429: 공장 = 사물 — 자폭 산성 안 묻는다 */")
rep("    if (e.goo) return;   // c287", "    if (e.goo || (CHAPTER && e.tbFac) /* c1429: 공장 = 사물 — 산성 안 묻는다 */) return;   // c287")
rep("  function chConfOn(e) {", "  function chConfOn(e) {\n    if (CHAPTER && e.tbFac) return;   /* c1429: 공장 = 사물 — 혼란 없음 */")
rep("if (c.kind !== 'citizen' || c.stunT > 0) continue;", "if (c.kind !== 'citizen' || c.stunT > 0 || (CHAPTER && c.tbFac) /* c1429: 공장 = 사물 — 테이저 대상 아님 */) continue;")
rep("if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); return; }", "if (CHAPTER && c.tbFac) c.stunT = 0;   /* c1429: 공장 = 사물 — 감전 없음 (전기 폭탄 등) */\n    if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); return; }")
import pathlib; pathlib.Path('c1429_patch.py').write_text('C1429_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
