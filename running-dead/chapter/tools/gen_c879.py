import pathlib, re
s = pathlib.Path('c878.mjs').read_text()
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


# ══ c879: 스테이지 1 기준 — 군인 체력 635.6 → 600 · 사각 로봇 체력 832.1 → 750 · 사각 로봇 초당 피해 43.9 → 40 (군인과 같은 한 발 피해) ══
rep("0.9 * 1.05 * 1.1 * 1.1 * 0.95 * 1.05 * 0.95 /* c863 · c837 · c814: 5% · c772", "0.95 * 0.95 * 1.05 * 1.1 * 0.95 * 1.05 * 0.95 /* c879: 사각 로봇 = 군인과 같은 한 발 (초당 40) · c863 · c837 · c814: 5% · c772", 2)
rep("c.so865 = true; }", "c.so865 = true; c.hp = c.maxHp = c.maxHp * 600 / 635.618314715161; c.so879 = true; }   /* c879: 군인 600 (스테이지 1) */")
rep("/ (c.so865 ? 0.95 : 1) * 0.9 /* c865: 사각 로봇 10% (군인 5%는 안 물려받음) */", "/ (c.so865 ? 0.95 : 1) * 0.9 /* c865: 사각 로봇 10% (군인 5%는 안 물려받음) */ / (c.so879 ? 600 / 635.618314715161 : 1) * 750 / 832.0821574453016 /* c879: 사각 로봇 750 (스테이지 1) · 군인 조정은 안 물려받음 */")
pathlib.Path('c879_patch.py').write_text('C879_R = ' + repr(R) + '\n')
print(len(R))
