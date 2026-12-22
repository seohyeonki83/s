# c1668: 판 안 최고 레벨 20
s = open('c1667.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("CH_LV_MAX = 30 /* c1667: 최고 레벨 */", "CH_LV_MAX = 20 /* c1668: 30 → 20 · c1667: 최고 레벨 */")
open('c1668_patch.py', 'w').write('C1668_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
