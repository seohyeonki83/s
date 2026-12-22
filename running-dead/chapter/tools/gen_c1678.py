# c1678: 타입 E 길거리 노랑 10% → 경찰 (c1674) 취소 — 노랑 그대로
s = open('c1677.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep(", cop: 0.1 /* c1674: 길거리 노랑 중 경찰로 바꿀 몫 */", "")
rep(" chTeCop(); /* c1674 */", "")
i = s.index("  function chTeCop() {"); j = s.index("  function chTeYellow() {"); rep(s[i:j], "")
assert 'chTeCop(' not in s and 'CH_TEC.cop' not in s
open('c1678_patch.py', 'w').write('C1678_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
