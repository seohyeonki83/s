import pathlib, re
s = pathlib.Path('c987.mjs').read_text()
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

# 특공대 어려움 로봇 +1 없앰
sub("    if (CH_DIF === 'e') return; groups[0].push('soldier'); if (CH_DIF === 'h') groups[0].push('robot');", " if (CH_DIF === 'h') groups[0].push('robot');", " /* c988: 어려움 로봇 +1 없앰 — 어려움 = 보통 구성 */")
# 진압 로봇 보통 25부터
sub("  const chSgAt = () =>", "CH_DIF === 'h' ? CH_AL_AT[0] : CH_AL_AT[1]", "CH_DIF === 'h' ? CH_AL_AT[0] : CH_DIF === 'n' ? 25 /* c988: 보통 감염 25부터 */ : CH_AL_AT[1]")
# 터렛: 어려움 수상함 · 보통 경계 · 쉬움 비상
sub("  const chMixAt = () =>", "CH_RUN && CH_DIF === 'e' ? CH_AL_AT[2] /* c839: 쉬움 = 비상 */ :", "CH_RUN ? CH_AL_AT[{ h: 0, n: 1, e: 2 }[CH_DIF] || 0] /* c988: 건널목 터렛 — 어려움 수상함 · 보통 경계 · 쉬움 비상 (c839: 쉬움 비상) */ :")
sub("      if (CHAPTER && s === CH_MIXL && !chBar.tDone) chBarTurret(X);", "if (CHAPTER && s === CH_MIXL", "if (CHAPTER && !CH_RUN /* c988: 런 맵은 위 감염 수 기준만 */ && s === CH_MIXL")
# 수비대 증원 로봇: 어려움 경계 · 보통 비상 · 쉬움 비상~팬데믹 사이
sub("      const add = s === 1 ? { police: 2 }", "const add = s === 1 ? { police: 2 } : s === 2 ? { police: N(2, 4) } : CHAPTER && s > CH_MIXL ? { soldier: 2, sniper: 1 } : { soldier: 2 };", "const add = s === 1 ? { police: 2 } : s === 2 ? { police: N(2, 4) } : CHAPTER && !CH_RUN && s > CH_MIXL ? { soldier: 2, sniper: 1 } : { soldier: 2 }; if (CHAPTER && CH_RUN && deaths >= (CH_DIF === 'h' ? CH_AL_AT[1] : CH_DIF === 'n' ? CH_AL_AT[2] : (CH_AL_AT[2] + CH_AL_AT[3]) / 2)) add.sniper = 1;   /* c988: 증원에 로봇 1 — 어려움 경계 · 보통 비상 · 쉬움 비상~팬데믹 사이 */")
pathlib.Path('c988_patch.py').write_text('C988_R = ' + repr(R) + '\n')
print(len(R))
