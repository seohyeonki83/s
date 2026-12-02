import pathlib, re
s = pathlib.Path('c855.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c856: 산성 자폭 — 느려짐 20 ~ 90% · 새끼 번식 20 ~ 50% · 포식 회복 +20 ~ +100% (시작만 20으로, 끝은 그대로) ══
rep("v: (L) => L ? `${chP(L, 10, 90)}% 느려짐` : '느려지지 않음' }", "v: (L) => L ? `${chP(L, 20, 90)}% 느려짐` : '느려지지 않음' }")
rep("v: (L) => L ? `확률 ${5 * L}%` : '생기지 않음' }", "v: (L) => L ? `확률 ${chP(L, 20, 50)}%` : '생기지 않음' }")
rep("v: (L) => L ? `회복 +${10 * L}%` : '추가 회복 없음' }", "v: (L) => L ? `회복 +${chP(L, 20, 100)}%` : '추가 회복 없음' }")
rep("chEuNew('bomb_stk', 0.10, 0.90)", "chEuNew('bomb_stk', 0.20, 0.90)")
rep("1 + 0.1 * chEu('bomb_heal')", "1 + chEuNew('bomb_heal', 0.2, 1.0)")
rep("if (Math.random() * 100 < 5 * chEu('bomb_baby')) chParasite(c);", "if (Math.random() * 100 < chEuNew('bomb_baby', 20, 50)) chParasite(c);   /* c856: 20~50% */")
rep("chEuNew('bomb_stk', 10, 90)", "chEuNew('bomb_stk', 20, 90)")
rep("` · 새끼 ${5 * chEu('bomb_baby')}%`", "` · 새끼 ${Math.round(chEuNew('bomb_baby', 20, 50))}%`")
rep("` · 포식 +${10 * chEu('bomb_heal')}%`", "` · 포식 +${Math.round(100 * chEuNew('bomb_heal', 0.2, 1.0))}%`")
pathlib.Path('c856_patch.py').write_text('C856_R = ' + repr(R) + '\n')
print(len(R))
