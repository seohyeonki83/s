import pathlib, re
s = pathlib.Path('c838.mjs').read_text()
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

# ══ c839: 쉬움 — 샷건 · 사각 섞임 (+ 출동 25% · 건널목 터렛) 시작 = 비상 도달 (감염 160) ══
rep("const chMixAt = () => ((CH_MIXL >= 2 ? CH_AL_AT[CH_MIXL - 2] : 0) + CH_AL_AT[CH_MIXL - 1]) / 2;", "const chMixAt = () => CH_RUN && CH_DIF === 'e' ? CH_AL_AT[2] /* c839: 쉬움 = 비상 */ : ((CH_MIXL >= 2 ? CH_AL_AT[CH_MIXL - 2] : 0) + CH_AL_AT[CH_MIXL - 1]) / 2;")
pathlib.Path('c839_patch.py').write_text('C839_R = ' + repr(R) + '\n')
print(len(R))
