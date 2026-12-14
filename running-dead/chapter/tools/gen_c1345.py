import pathlib
s = pathlib.Path('c1344.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chLimCost = (k) => CH_LIM_W.includes(k) || k === 'bag' ? 3 : k === 'hyd' || k === 'arm' ? 5 : 2;   /* 동료는 5마리에 2 */",
    "const chLimCost = (k) => k === 'hyd' || k === 'arm' ? 3 : k === 'ally' ? 1 : 2;   /* c1345: 무기 2 · 장비 2 · 히드라 3 · 덩치 3 · 일반 동료 5마리에 1 (전: 무기 3 · 히드라 · 덩치 5 · 동료 2) */")
rep("for (let i = 0; i < 5 * (1 /* c1341: 기본 동료 5마리는 세팅과 상관없이 무조건 */ + (S.ally || 0)); i++) put(null);", "for (let i = 0; i < 5 * (S.ally || 0); i++) put(null);   /* c1345: 기본 동료 없음 — 세팅에서 고른 만큼만 (c1341의 기본 5마리 되돌림) */")
import pathlib; pathlib.Path('c1345_patch.py').write_text('C1345_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
