import pathlib
s = pathlib.Path('c1308.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("=> 4 + 0.5 * L /* c1308: 무기 강화 0 → +5초 */ + 0.2 * Math.max(0, Math.min(10, n));", "=> 4 + 0.5 * L /* c1308: 무기 강화 0 → +5초 */ + 0.3 * Math.max(0, Math.min(10, n)) /* c1309: 판 안 4 → 7초 */;")
pathlib.Path('c1309_patch.py').write_text('C1309_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
