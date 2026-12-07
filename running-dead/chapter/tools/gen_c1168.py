import pathlib
s = pathlib.Path('c1167.mjs').read_text()
a = "for (let i = 0; i < k; i++) if (Math.random() < 2 / 3 && live(true) < 6) chBarAdd(X, e, true);"
assert s.count(a) == 1
R = [(a, "for (let i = 0; i < k; i++) if (Math.random() < (CHAPTER ? 1 / 6 /* c1168: 건널목마다 바리케이트 평균 1개 ↓ (양끝 0.5개씩) */ : 2 / 3) && live(true) < 6) chBarAdd(X, e, true);")]
pathlib.Path('c1168_patch.py').write_text('C1168_R = ' + repr(R) + '\n'); print('GEN_OK')
