import pathlib
s = pathlib.Path('c1645.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1646: 타입 B도 실제 스테이지 번호로 세진다 (전: 늘 1스테이지 세기) ──
rep("const chStgNo = () => CH_BR && !CH_TB ? ", "const chStgNo = () => CH_BR /* c1646: 타입 B도 */ ? ")
pathlib.Path('c1646_patch.py').write_text('C1646_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
