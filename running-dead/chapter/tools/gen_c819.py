import pathlib, re
s = pathlib.Path('c818.mjs').read_text()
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

# ══ c819: c818 되돌림 — 차 · 보스가 벽 너머 건물 안 것도 원래대로 부술 수 있게 ══
rep("        if (CHAPTER && b.space && b.space.type !== 'lot' && blocked(car.x, car.z, b.foot.x, b.foot.z)) continue;   /* c818: 벽 너머 건물 안은 못 친다 */\n", "")
rep("    if (CHAPTER && b.space && b.space.type !== 'lot' && blocked(car.x, car.z, b.foot.x, b.foot.z)) return;   /* c818: 장갑차도 벽 너머는 못 깬다 */\n", "")
pathlib.Path('c819_patch.py').write_text('C819_R = ' + repr(R) + '\n')
print(len(R))
