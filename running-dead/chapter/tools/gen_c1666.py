# c1666: 판 안 레벨업 — 5에서 시작해 레벨마다 2씩 계속 늘어난다
s = open('c1665.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
i = s.index("  const chXp0 = (L) =>"); j = s.index("\n", i)
rep(s[i:j], "  const CH_XP_0 = 5, CH_XP_UP = 2;   // c1666: 첫 레벨업에 필요한 수 · 레벨마다 더 필요한 수")
i = s.index("(L <= 6 ? chXp0(L)"); j = s.index("/* c1097:", i)
rep(s[i:j], "CH_XP_0 + CH_XP_UP * L /* c1666: 5 · 7 · 9 · 11 … 계속 2씩 */ ")
open('c1666_patch.py', 'w').write('C1666_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
