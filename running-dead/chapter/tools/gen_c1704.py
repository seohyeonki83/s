# c1704: 일반 동료 좀비 기본 공격력 5% ↑ (덩치 · 히드라 · 나는 그대로)
import io
S = io.open('c1703.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* 1.03 * 1.02 /* c906: 동료 2%", "* 1.03 * 1.02 * (a.mut || a.rotten ? 1 : 1.05) /* c1704: 일반 동료 5% (덩치 · 히드라 · 부패 좀비 빼고) */ /* c906: 동료 2%")
io.open('c1704_patch.py', 'w', encoding='utf-8').write('C1704_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
