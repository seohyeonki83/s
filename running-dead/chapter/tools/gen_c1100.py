import pathlib
s = pathlib.Path('c1099.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("{ id: 'e1', rw: { enh: 100 }, gem: 15, n: 3 } ];", "{ id: 'e1', rw: { enh: 60 /* c1100: 100 → 60 */ }, gem: 15, n: 3 } ];")
rep("{ id: 'aenh', rw: { enh: 30 }, n: 2 }", "{ id: 'aenh', rw: { enh: 20 /* c1100: 30 → 20 */ }, n: 2 }")
pathlib.Path('c1100_patch.py').write_text('C1100_R = ' + repr(R) + '\n'); print('GEN_OK')
