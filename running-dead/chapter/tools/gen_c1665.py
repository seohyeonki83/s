# c1665: 타입 E 나오는 시간 100 · 195 · 320초
s = open('c1664.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("late: { first: 20, boss: 30 } /* c1661: 첫 불도저 · 보스를 타입 A 시간보다 늦추는 초 */", "at: [100, 195, 320] /* c1665: 차례마다 나오는 시간 (초) — 중간 보스 1 · 2 · 보스 */")
rep("chSfAt0(n) + (CH_TYPEE ? (n === 1 ? CH_TEC.late.first : n === chBossN() ? CH_TEC.late.boss : 0) : 0);   /* c1661 */", "CH_TYPEE && CH_TEC.at[n - 1] || chSfAt0(n);   /* c1665 */")
open('c1665_patch.py', 'w').write('C1665_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
