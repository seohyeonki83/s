import pathlib
s = pathlib.Path('c1346.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chLimCost = (k) => k === 'hyd' || k === 'arm' ? 3 : 2 /* c1346: 일반 동료 5마리 1 → 2 */;",
    "const chLimCost = (k, n = (chLimSv().s[k] || 0)) => k === 'hyd' || k === 'arm' ? 3 + n : k === 'ally' ? 1 + n : 2;   /* c1347: 다음 한 칸 비용 — 히드라 · 덩치 3 · 4 · 5 … · 일반 동료 5마리 1 · 2 · 3 … (넣을 때마다 +1) · 무기 · 장비 2 */")
rep("const chLimUsed = () => Object.entries(chLimSv().s).reduce((n, [k, v]) => n + (v || 0) * chLimCost(k), 0);",
    "const chLimUsed = () => Object.entries(chLimSv().s).reduce((n, [k, v]) => { for (let i = 0; i < (v || 0); i++) n += chLimCost(k, i); return n; }, 0);   /* c1347: 칸마다 비용이 달라서 하나씩 더한다 */")
import pathlib; pathlib.Path('c1347_patch.py').write_text('C1347_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
