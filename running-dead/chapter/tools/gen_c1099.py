import pathlib
s = pathlib.Path('c1098.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("rw: { gem: 90, genes: 2000, en: 30, enh: 60 } }", "rw: { gem: 90, genes: 700 /* c1099: 유전자 1/3 */, en: 30, enh: 60 } }")
rep("rw: { gem: 150, genes: 10000 } }", "rw: { gem: 150, genes: 3300 /* c1099 */ } }")
rep("rw: { gem: 80, en: 45, genes: 1500 } }", "rw: { gem: 80, en: 45, genes: 500 /* c1099 */ } }")
rep("rw: { gem: 150, genes: 3000, enh: 150 } }", "rw: { gem: 150, genes: 1000 /* c1099 */, enh: 150 } }")
rep("{ id: 'g1', rw: { genes: 2000 }, gem: 20, n: 3 }, { id: 'g2', rw: { genes: 6500 }, gem: 60, n: 2 },", "{ id: 'g1', rw: { genes: 700 }, gem: 20, n: 3 }, { id: 'g2', rw: { genes: 2200 }, gem: 60, n: 2 },   /* c1099: 유전자 1/3 (2000 · 6500 → 700 · 2200) */")
rep("{ id: 'agene', rw: { genes: 500 }, n: 3 } ];", "{ id: 'agene', rw: { genes: 170 /* c1099: 500 → 170 */ }, n: 3 } ];")
pathlib.Path('c1099_patch.py').write_text('C1099_R = ' + repr(R) + '\n'); print('GEN_OK')
