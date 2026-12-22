# c1670: 타입 E — 60마리부터 10마리마다 끝없이 군사 2 · 진압 1
s = open('c1669.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("5: [1, 1], 6: [2, 2], 7: [2, 2], 8: [3, 3], 9: [3, 4] }, rbOn: [5, 5] /* c1669:", "5: [1, 1] }, rbOn: [2, 1] /* c1670: 60부터 전부 2 · 1 · c1669:")
open('c1670_patch.py', 'w').write('C1670_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
