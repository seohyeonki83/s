import pathlib, re
s = pathlib.Path('c1071.mjs').read_text()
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

# c1072: 보스 체력 10% ↑ (전부) · 팀 Z = 바리케이트 3 + 터렛 1 + 군사 로봇 1 + 군인 1
rep("car.hpK *= CH_SK * 1.15 /* c1057: 보스 체력 15% ↑ */;", "car.hpK *= CH_SK * 1.15 /* c1057: 보스 체력 15% ↑ */ * 1.1 /* c1072: 10% 더 */;")
rep("const CH_TZ_MEN = [['tur', -0.4, -1.5], ['robot', -0.4, 0], ['tur', -0.4, 1.5], ['soldier', -1.7, -0.8], ['soldier', -1.7, 0.8]];   // c1069: 터렛 2 (양옆) · 군사 로봇 (가운데) · 군인 2 (뒤)",
    "const CH_TZ_MEN = [['tur', -0.4, -1.2], ['robot', -0.4, 1.2], ['soldier', -1.6, 0]];   // c1072: 터렛 1 · 군사 로봇 1 (바리케이트 뒤 양옆) · 군인 1 (그 뒤 가운데)")
rep("(바리케이트 3 부채꼴 + 터렛 2 + 군사 로봇 1 + 군인 2)", "(바리케이트 3 부채꼴 + 터렛 1 + 군사 로봇 1 + 군인 1)")

pathlib.Path('c1072_patch.py').write_text('C1072_R = ' + repr(R) + '\n')
print(len(R))
