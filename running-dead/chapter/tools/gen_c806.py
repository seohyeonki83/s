import pathlib, re
s = pathlib.Path('c805.mjs').read_text()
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

# ══ c806: 사각 로봇 몸통(테두리 포함) 10% 작게 — 기관포 · 회전축 · 부딪는 크기는 그대로 ══
rep("chRBodyOut = chRRect(CH_RB_H * 1.12, CH_RB_H, 0.13), chRBodyIn = chRRect(CH_RB_H * 1.12 - 0.07, CH_RB_H - 0.07, 0.09);", "chRBodyOut = chRRect(CH_RB_H * 1.12, CH_RB_H, 0.13).scale(0.9, 0.9, 1), chRBodyIn = chRRect(CH_RB_H * 1.12 - 0.07, CH_RB_H - 0.07, 0.09).scale(0.9, 0.9, 1);   /* c806: 몸통 10% 작게 */")
pathlib.Path('c806_patch.py').write_text('C806_R = ' + repr(R) + '\n')
print(len(R))
