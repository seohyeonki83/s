import pathlib, re
s = pathlib.Path('c743.mjs').read_text()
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


# ══ c744: 처음 발견 보정에 주황도 — 바뀐 주황 6명까지 (빨강 · 경찰과 같은 70% · 노랑 35% · 하양 35%) ══
sub("  const CH_DISC_N = 6, CH_DISC_P = 6;", "const CH_DISC_N = 6, CH_DISC_P = 6;", "const CH_DISC_N = 6, CH_DISC_P = 6, CH_DISC_O = 6;   /* c744: 주황 6 */")
rep("    if (chDiscR >= CH_DISC_N && chDiscP >= CH_DISC_P) return;\n", "    if (chDiscR >= CH_DISC_N && chDiscP >= CH_DISC_P && chDiscO >= CH_DISC_O) return;\n")
rep("      const red = c.attacker && c.vig && chDiscR < CH_DISC_N, cop = c.police && !c.military && c.street && chDiscP < CH_DISC_P;\n      if (!red && !cop) continue;\n",
    "      const red = c.attacker && c.vig && chDiscR < CH_DISC_N, cop = c.police && !c.military && c.street && chDiscP < CH_DISC_P, org = c.attacker && !c.vig && chDiscO < CH_DISC_O;   /* c744: 주황 */\n      if (!red && !cop && !org) continue;\n")
rep("chDemote(c, r < 0.35 ? 'guard' : ''); if (red) chDiscR++; else chDiscP++; }", "chDemote(c, r < 0.35 ? 'guard' : ''); if (red) chDiscR++; else if (org) chDiscO++; else chDiscP++; }")
pathlib.Path('c744_patch.py').write_text('C744_R = ' + repr(R) + '\n')
print(len(R))
