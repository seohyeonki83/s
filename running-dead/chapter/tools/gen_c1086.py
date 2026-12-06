import pathlib, re
s = pathlib.Path('c1085.mjs').read_text()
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

# c1086: 현금 — 알아채는 거리 안에서 돈다발을 본 사람은 경계 없이 바로 달려온다
#   (c427에서 이 줄 가운데에 넣은 // 주석이 뒤의 else(먼 사람: 경계 → 유혹)를 통째로 끊어,
#    돈다발에서 알아채는 거리의 절반보다 먼 사람은 아무 반응이 없었다)
rep(line("        if (bd <= SENSE * cashK()) enterLured(c);   // (c427: 아래 줄 다음에 차 · 기계)") + "\n",
    "        if (CHAPTER) { if (c.sleep) { c.met = true; c.sleep = false; } enterLured(c); continue; }   // c1086: 알아채는 거리 안에서 돈다발을 본 사람은 경계 없이 바로 달려온다 (자던 사람도 깨운다) — 전에는 c427 주석이 이 줄의 else를 끊어, 거리 절반보다 먼 사람은 아무 반응이 없었다\n"
    "        if (bd <= SENSE * cashK()) enterLured(c);   // 테스트맵은 그대로 (가까운 사람만)\n")

# 알아채는 거리 안의 잠든 단락도 깨운다 — 그 안 사람도 돈다발을 보면 달려온다
rep("      for (const c of bodies) {               // v235: 뿌리는 순간 딱 한 번",
    "      if (CH_SEC && !window.__secOff && fresh.length) { const Rw = SIGHT * cashK() + CASH_R[1]; let w = false; for (const S of chSecs) if (!S.live && me.foot.x > S.x0 - Rw && me.foot.x < S.x1 + Rw && me.foot.z > S.z0 - Rw && me.foot.z < S.z1 + Rw) { S.live = true; w = true; } if (w) { chSecWake(false); if (CH_MAP.world) { chBarCatch(); chCopCatch(); } } }   // c1086: 알아채는 거리 안의 잠든 단락도 깨운다 (그 안 사람도 돈다발을 보면 달려온다)\n"
    "      for (const c of bodies) {               // v235: 뿌리는 순간 딱 한 번")

# 처음 발견 보정(빨강 · 경찰 → 노랑 · 하양)으로 바뀌는 순간 유혹이 풀려 멈춰 서던 것 — 홀려 달려오던 중이면 그대로
rep("    c.hpDisp = c.hp; enterNormal(c);\n  }\n  function chDiscTick(dt) {",
    "    c.hpDisp = c.hp; if (c.state !== 'lured') enterNormal(c);   // c1086: 홀려서 달려오던 중이면 그대로 (바뀌는 순간 유혹이 풀려 멈춰 섰다)\n  }\n  function chDiscTick(dt) {")

pathlib.Path('c1086_patch.py').write_text('C1086_R = ' + repr(R) + '\n')
