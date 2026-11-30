import pathlib, re
s = pathlib.Path('c711.mjs').read_text()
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


# ══ c712: 좀비 외형은 안 변한다 — 뿔(괴물화 · 흡수) · 돌기(돌연변이화) 없음. 붙어 있던 건 chMutLook이 떼어 낸다 ══
rep("    const horn = !!B;   // c448: 괴물 = 뿔 · c453: 흡수도\n", "    const horn = false;   /* c712: 좀비 외형은 안 변한다 (뿔 없음) */   // c448: 괴물 = 뿔 · c453: 흡수도\n")
rep("    const bump = !!z.mut && chEuZ(z, '_mut') > 0;   // c673: 돌연변이화 = 몸 둘레 돌기\n", "    const bump = false;   /* c712: 돌기도 없음 */   // c673: 돌연변이화 = 몸 둘레 돌기\n")
pathlib.Path('c712_patch.py').write_text('C712_R = ' + repr(R) + '\n')
print(len(R))
