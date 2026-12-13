import pathlib
s = pathlib.Path('c1306.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if ((c.gooLeft -= dt) <= 0) { if (c.gooS)", "if ((c.gooLeft -= dt) <= -0.05 /* c1307: 마지막 초 도트까지 (4초 = 4번) */) { if (c.gooS)")
rep("for (let k = e.acid.length - 1; k >= 0; k--) if ((e.acid[k] -= dt) <= 0) e.acid.splice(k, 1);", "for (let k = e.acid.length - 1; k >= 0; k--) if ((e.acid[k] -= dt) <= -0.05 /* c1307: 마지막 초 도트까지 (3초 = 3번) */) e.acid.splice(k, 1);")
pathlib.Path('c1307_patch.py').write_text('C1307_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
