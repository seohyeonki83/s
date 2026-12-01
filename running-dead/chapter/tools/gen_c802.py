import pathlib, re
s = pathlib.Path('c801.mjs').read_text()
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

# ══ c802: 샷건 · 사각 섞임 · 출동 25% · 건널목 터렛 — 정해진 경보 단계보다 반 단계 먼저 (앞 단계 문턱과 그 단계 문턱의 한가운데 감염 수) ══
rep("  const chALv = () =>", "  const chMixAt = () => ((CH_MIXL >= 2 ? CH_AL_AT[CH_MIXL - 2] : 0) + CH_AL_AT[CH_MIXL - 1]) / 2;   /* c802: 반 단계 앞 */\n  const chMixOn = () => CHAPTER && deaths >= chMixAt();\n  const chALv = () =>")
rep("if (CHAPTER && chAL >= CH_MIXL && !chNoMix)", "if (CHAPTER && chMixOn() /* c802 */ && !chNoMix)")
rep("if (!(CHAPTER && chAL >= CH_MIXL)) return;", "if (!(CHAPTER && chMixOn() /* c802 */)) return;")
rep("* (chAL >= CH_MIXL ? CH_MORE : 1)", "* (chMixOn() /* c802 */ ? CH_MORE : 1)")
rep("if (CHAPTER && s === CH_MIXL) chBarTurret(X);", "if (CHAPTER && s === CH_MIXL && !chBar.tDone) chBarTurret(X);   /* c802: 보통은 반 단계 앞에서 이미 놓였다 */")
rep("    if (chBL > chBar.stage) { for (let s = chBar.stage + 1; s <= chBL; s++) chBarGrow(s); chBar.stage = chBL; }\n  }",
    "    if (chBL > chBar.stage) { for (let s = chBar.stage + 1; s <= chBL; s++) chBarGrow(s); chBar.stage = chBL; }\n    if (CHAPTER && !chBar.tDone && chMixOn()) { chBar.tDone = true; for (const X of chBar.X) { if (CH_MAP.world && CH_SEC && !chSecAwake(X.cx, X.cz)) { (X.pend = X.pend || []).push('T'); continue; } chBarTurret(X); chBarForm(X); } updateCarObs(); }   /* c802: 건널목 터렛 + 샷건 2 — 반 단계 앞 */\n  }")
pathlib.Path('c802_patch.py').write_text('C802_R = ' + repr(R) + '\n')
print(len(R))
