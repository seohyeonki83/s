import pathlib, re
s = pathlib.Path('c837.mjs').read_text()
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

# ══ c838: 보스 차에 받힐 때 흔들림은 돌진 중일 때만 (장갑차 · 불도저 돌진) — 건트럭은 돌진이 없어 흔들림 없음 · 그냥 닿거나 밀릴 때도 없음 ══
rep("    if (b === me) chShake(car.tank ? 'n' : 0.3);", "    if (b === me && (!car.tank || car.tkPh === 'dash')) chShake(car.tank ? 'n' : 0.3);   /* c838: 보스는 돌진 중에만 */")
pathlib.Path('c838_patch.py').write_text('C838_R = ' + repr(R) + '\n')
print(len(R))
