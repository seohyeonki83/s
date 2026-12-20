import pathlib
s = pathlib.Path('c1561.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CHAPTER && CH_RUN && c.tank && !c.bossLoot) {", "if (CHAPTER && CH_RUN && c.tank && !c.gbike /* c1562: 건바이크는 보스 강화제 없음 (무기 · 장비 하나만) */ && !c.bossLoot) {")
rep("if (CHAPTER && CH_TYPEC && c.gt && !c.tcDrop) {", "if (CHAPTER && CH_TYPEC && c.gt && !c.gbike /* c1562: 건바이크는 chGtBoom에서 하나만 */ && !c.tcDrop) {")
rep("    if (CH_RUN && !car.dozer) { chSf.chk = 1; return; }", "    if (car.gbike) return;   /* c1562: 건바이크 — 증원 없음 */\n    if (CH_RUN && !car.dozer) { chSf.chk = 1; return; }")
pathlib.Path('c1562_patch.py').write_text('C1562_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
