import pathlib
s = pathlib.Path('c1340.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("for (let i = 0; i < 5 * (S.ally || 0); i++) put(null);", "for (let i = 0; i < 5 * (1 /* c1341: 기본 동료 5마리는 세팅과 상관없이 무조건 */ + (S.ally || 0)); i++) put(null);")
import pathlib; pathlib.Path('c1341_patch.py').write_text('C1341_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
