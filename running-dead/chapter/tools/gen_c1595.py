import pathlib
s = pathlib.Path('c1594.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("CH_TC_STT = [50, 140, 230] /* c1594: 변신 간격 50 · 90 · 90초 */", "CH_TC_STT = [60, 150, 240] /* c1595: 변신 간격 60 · 90 · 90초 */")
pathlib.Path('c1595_patch.py').write_text('C1595_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
