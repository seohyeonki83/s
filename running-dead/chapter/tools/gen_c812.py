import pathlib, re
s = pathlib.Path('c811.mjs').read_text()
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

# ══ c812: 유닛 콜라이더 배율 1.25 → 1.2 (기본 0.4 → 0.48 · 다른 유닛도 같은 비율 · 작은 좀비 0.3 · 보스 · 차 · 터렛 그대로) ══
rep("  const CH_UK = CHAPTER ? 1.25 : 1;   /* c808: 유닛 콜라이더 배율 */", "  const CH_UK = CHAPTER ? 1.2 : 1;   /* c812: 0.4 → 0.48 · c808: 1.25 */")
pathlib.Path('c812_patch.py').write_text('C812_R = ' + repr(R) + '\n')
print(len(R))
