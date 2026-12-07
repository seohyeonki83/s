import pathlib
s = pathlib.Path('c1112.mjs').read_text()
L = [l for l in s.split('\n') if l.startswith("  const chSfAt = (n) => 80 + (n - 1) * 100 - (CH_RUN && n > 1 && n === chBossN()")]
assert len(L) == 1
R = [(L[0], "  const chSfAt = (n) => CH_RUN && n > 1 && n === chBossN() ? ({ e: 160, n: 250, h: 350 })[CH_DIF] || 350 : 80 + (n - 1) * 90;   /* c1113: 특공대 간격 100 → 90초 (80 · 170 · 260) · 보스 10초 당김 (쉬움 170 → 160 · 보통 260 → 250 · 어려움 360 → 350) */   /* c1107: 쉬움 -10 · 보통 · 어려움 -20 */")]
pathlib.Path('c1113_patch.py').write_text('C1113_R = ' + repr(R) + '\n'); print('GEN_OK')
