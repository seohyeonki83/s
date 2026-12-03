import pathlib, re
s = pathlib.Path('c955.mjs').read_text()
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


rep("    if (!CHAPTER || !c.sniper) return q;", "    if (!CHAPTER || !(c.sniper || c.sg)) return q;   /* c956: 진압 로봇도 */")
rep("  const SG_KB_CS = Math.cos(Math.PI * (110 - 20) / 360);   /* c954: 진압 넉백 부채꼴 90° (공격 110° 그대로) */", "  const SG_KB_CS = Math.cos(Math.PI * 70 / 360);   /* c956: 넉백 70° · c954: 90° */")
sub("  const SG_ARC = Math.PI * 110 / 180;", "Math.PI * 110 / 180;", "Math.PI * 90 / 180;   /* c956: 90° */")
sub("    const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1 * 1.5 /* c898", "* 1.2 /* c926: 1.2배 */", "* 1.2 /* c926: 1.2배 */ * (5 / 6.785856) /* c956: 평균 시야(7.2)에서 5칸 */")
subs("const D = (ex * ux + ez * uz) / e < SG_KB_CS", [("e > R / 1.2 * 2 / 3 ", "e > R * 0.6 /* c956: 넉백 거리 = 맞는 거리 0.6 (평균 3칸) */ "), ("e / (R / 1.2 / 1.5)", "e / (R * 0.6)")])
rep("const G = !t || t.kind === 'me' || t.kind === 'ally';", "const G = !t || t.kind === 'me' || t.kind === 'ally'; if (m < 1) m = 1;   /* c956: 작은 피격 없앰 — 기관총류 · 진압도 중간 */")
pathlib.Path('c956_patch.py').write_text('C956_R = ' + repr(R) + '\n')
print(len(R))
