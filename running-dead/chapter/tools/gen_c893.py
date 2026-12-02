import pathlib, re
s = pathlib.Path('c892.mjs').read_text()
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


# ══ c893: 사건 경찰(경보 출동으로 오는 경찰 · 샷건 빼고) — 스테이지 1 체력 301.9 → 420 · 한 방 30.68 → 18 · 공격 거리 15% ↓ ══
rep("if (CHAPTER) { (car.crew = car.crew || []).push(c); c.met = true; if (car.disp) c.disp = true; }", "if (CHAPTER) { (car.crew = car.crew || []).push(c); c.met = true; if (car.disp) { c.disp = true; chDispCop(c); } }")
rep("const c = addCitizen(x, z, null, 'police'); c.calls.push(site.clone()); c.met = true; c.disp = true;", "const c = addCitizen(x, z, null, 'police'); c.calls.push(site.clone()); c.met = true; c.disp = true; chDispCop(c);")
rep("  function chDispReset() {", "  function chDispCop(c) { if (c.sg || c.military || c.dc893) return; c.dc893 = true; c.hp = c.maxHp = c.maxHp * 420 / 301.9186994897014; }   /* c893: 사건 경찰 체력 420 (스테이지 1) */\n  function chDispReset() {")
# 한 방 피해 — 경찰 줄(두 군데)에 사건 경찰 배율
rep("37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 * 0.93 * 1.05 * 0.95 * 0.95 /* c888 · c863 · c837: 5%", "37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 * 0.93 * 1.05 * 0.95 * 0.95 * (c.dc893 ? 18 / 30.67591941356659 : 1) /* c893: 사건 경찰 한 방 18 · c888 · c863 · c837: 5%", 2)
# 공격 거리
rep("const range = (c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight) * (c.sg ? 0.5 * 0.85 : 1);", "const range = (c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight) * (c.sg ? 0.5 * 0.85 : 1) * (c.dc893 ? 0.85 : 1);   /* c893: 사건 경찰 공격 거리 15% ↓ */")
pathlib.Path('c893_patch.py').write_text('C893_R = ' + repr(R) + '\n')
print(len(R))
