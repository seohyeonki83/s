# c1679: 타입 E 길거리 인구 20% 줄이기 (c1674) 취소
s = open('c1678.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep(" * 0.8 /* c1674: 20% 더 줄임 */", "")
open('c1679_patch.py', 'w').write('C1679_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
