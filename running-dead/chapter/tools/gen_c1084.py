import pathlib, re
s = pathlib.Path('c1083.mjs').read_text()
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
# c1084: 새끼 좀비가 변이 주사를 맞으면 — 변이 동안은 다 큰 괴물 (크기 · 체력 · 공격력 · 덮치기 모두 어른 동료와 같다), 풀리면 다시 새끼
rep("    const type = force || (TEST_ARMOR || CAR_TEST ? 'armor' : Math.random() < 0.5 ? 'armor' : 'hydra');",
    "    const type = force || (TEST_ARMOR || CAR_TEST ? 'armor' : Math.random() < 0.5 ? 'armor' : 'hydra');\n"
    "    if (z.mini) { z.miniMut = z.maxHp; z.mini = false; z.maxHp *= 3; z.r = BODY * CH_UK; z.mesh.scale.setScalar(1); z.force = 1; }   // c1084: 새끼도 주사를 맞으면 다 큰 괴물 — 크기 · 체력 · 공격력 모두 어른 동료와 같다 (풀리면 다시 새끼)")
rep("    z.mut = null;\n    if (z.catK) {",
    "    z.mut = null; if (z.miniMut) z.mini = true;   // c1084: 주사로 컸던 새끼는 다시 새끼로 (아래 chMini가 크기 · 색 · 미는 힘을 되돌린다)\n    if (z.catK) {")
rep("    if (z.baseMaxHp) { z.maxHp = z.baseMaxHp; delete z.baseMaxHp; }   // v302: 덩치 3배 체력 원래대로",
    "    if (z.baseMaxHp) { z.maxHp = z.baseMaxHp; delete z.baseMaxHp; }   // v302: 덩치 3배 체력 원래대로\n"
    "    if (z.miniMut) { z.maxHp = z.miniMut; delete z.miniMut; if (z.mode === 'pounce') stopPounce(z); }   // c1084: 새끼 체력으로 — 덮치던 중이면 멈춘다 (새끼는 감염 못 시킨다)")
# c1084: 에너지 안내 — 실제 회복 간격을 그대로 (c1073에서 12분이 됐는데 글자는 24분이었다)
rep("`24분마다 에너지 1 회복 · 다음 ${chMmSs(chEnLeft())}`", "`${Math.round(CH_EN_T / 60000)}분마다 에너지 1 회복 · 다음 ${chMmSs(chEnLeft())}`")
pathlib.Path('c1084_patch.py').write_text('C1084_R = ' + repr(R) + '\n')
