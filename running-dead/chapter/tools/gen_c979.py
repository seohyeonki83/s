import pathlib, re
s = pathlib.Path('c978.mjs').read_text()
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

sub("  const allyMaxHp = () => (CHAPTER ? 0.95 /* c978: 5% ↓ */ * 1.02", "0.95 /* c978: 5% ↓ */ * ", "")
sub("    if (CHAPTER && a && v && (v === me || isZombie(v)) && !a.mad && a.police && !a.sg", "dmg *= 1.05;   /* c977: 일반 경찰 공격 5% ↑ */", "dmg *= 1.05 * 1.15;   /* c979: 15% 더 · c977: 일반 경찰 공격 5% ↑ */")
pathlib.Path('c979_patch.py').write_text('C979_R = ' + repr(R) + '\n')
print(len(R))
