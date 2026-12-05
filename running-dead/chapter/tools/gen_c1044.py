import pathlib, re
s = pathlib.Path('c1043.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1044: 소탕 보상 창 — '0개 · 1개 · 2개' 대신 서브 미션 보석 2개 (채운 만큼 노랑)
rep("서브 미션 완료<small>${i}개</small></th>`", "서브 미션 완료<small class=\"dm\">${CH_DIA(i >= 1, 18)}${CH_DIA(i >= 2, 18)}</small></th>`")
rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .swp th small.dm{display:flex;justify-content:center;gap:6px;margin-top:6px}")

pathlib.Path('c1044_patch.py').write_text('C1044_R = ' + repr(R) + '\n')
print(len(R))
