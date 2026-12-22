# c1681: 타입 E 길거리 인구 5% 올림
s = open('c1680.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
o = "* 0.75 /* c1672: 길거리 전체 4분의 1 줄임 (색마다 같은 비율) */"; rep(o, o + " * 1.05 /* c1681: 5% 올림 */")
open('c1681_patch.py', 'w').write('C1681_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
