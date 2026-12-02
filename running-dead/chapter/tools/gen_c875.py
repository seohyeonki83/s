import pathlib, re
s = pathlib.Path('c874.mjs').read_text()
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


# ══ c875: 보석 보상 — 어려움 첫 클리어(= 챕터 클리어) 30 · 서브 미션 하나 5 (전엔 10 · 3). 스테이지 설명 칸 보상 줄에도 보석 표시 ══
rep("(CH_DIF === 'h' ? ' · 💎+10' : ''), g, true]); if (CH_DIF === 'h') CH_SV.gem = (CH_SV.gem || 0) + 10;   /* c843: 어려움 첫 클리어 보석 10 */",
    "(CH_DIF === 'h' ? ' · 💎+' + CH_GEM_CLR : ''), g, true]); if (CH_DIF === 'h') CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_CLR;   /* c875: 어려움 첫 클리어 보석 30 · c843: 10 */")
rep("' · ✦+' + chTpSub(CH_STG) + ' · 💎+3', CH_SUB_G, true]); CH_SV.gem = (CH_SV.gem || 0) + 3;   /* c843: 서브 미션 보석 3 */",
    "' · ✦+' + chTpSub(CH_STG) + ' · 💎+' + CH_GEM_SUB, CH_SUB_G, true]); CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_SUB;   /* c875: 서브 미션 보석 5 · c843: 3 */")
rep("<div class=\"gi\">${CH_GENE_I()}${g} · ${CH_TP_I(14)}${CH_TP_CLR}</div>", "<div class=\"gi\">${CH_GENE_I()}${g} · ${CH_TP_I(14)}${CH_TP_CLR}${d === 'h' ? ` · ${CH_GEM_I(14)}${CH_GEM_CLR}` : ''}</div>")
rep("<div class=\"gi\">${CH_GENE_I()}${CH_SUB_G} · ${CH_TP_I(14)}${chTpSub(n, d)}</div>", "<div class=\"gi\">${CH_GENE_I()}${CH_SUB_G} · ${CH_TP_I(14)}${chTpSub(n, d)} · ${CH_GEM_I(14)}${CH_GEM_SUB}</div>")
rep("const CH_TP_CLR = 5, CH_TP_SUB = 1;", "const CH_TP_CLR = 5, CH_TP_SUB = 1;\n  const CH_GEM_CLR = 30, CH_GEM_SUB = 5;   /* c875: 보석 — 어려움 첫 클리어 30 · 서브 미션 하나 5 (어느 난이도든) */")
pathlib.Path('c875_patch.py').write_text('C875_R = ' + repr(R) + '\n')
print(len(R))
