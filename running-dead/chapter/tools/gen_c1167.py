import pathlib
s = pathlib.Path('c1166.mjs').read_text()
a = "    { const sfN = Math.min(chSf.n, chBossN() - 1); n += sfN >= 3 ? 2 : sfN >= 2 ? 1 : 0; }"
assert s.count(a) == 1
R = [(a, "    /* c1167: 특공대 뒤 경찰 추가(c1114) 없앰 */")]
pathlib.Path('c1167_patch.py').write_text('C1167_R = ' + repr(R) + '\n'); print('GEN_OK')
