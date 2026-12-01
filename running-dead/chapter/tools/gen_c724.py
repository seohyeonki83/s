import pathlib, re
s = pathlib.Path('c723.mjs').read_text()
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


# ══ c724: 실제로 들어가는 한 방 (스테이지 1) — 주황 30 · 빨강 35 (보스는 그대로) ══
sub("if (before < LUNGE_IN && b.lungeT >= LUNGE_IN && b.lungeVictim) {", "(b.vig || b.boss ? CH_DMG_RED : CH_DMG_ORG * 2 /* c723: 주황 2배 */)",
    "(b.boss ? CH_DMG_RED : b.vig ? 35 / (CH_EMUL * CH_E7) : 30 / (CH_EMUL * CH_E7)   /* c724: 실제 한 방 빨강 35 · 주황 30 (landHit 배율을 미리 나눔 · 스테이지 강화는 그대로 곱해진다) */)")
pathlib.Path('c724_patch.py').write_text('C724_R = ' + repr(R) + '\n')
print(len(R))
