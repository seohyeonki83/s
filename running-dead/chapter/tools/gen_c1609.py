import pathlib
s = pathlib.Path('c1608.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("chToolCap() >= SLOT_A.length && items.filter((it) => CH_WPN5.includes(it.kind)).length >= SLOT_A.length && !items.some", "items.filter((it) => CH_WPN5.includes(it.kind)).length >= chToolCap() && !items.some")
pathlib.Path('c1609_patch.py').write_text('C1609_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
