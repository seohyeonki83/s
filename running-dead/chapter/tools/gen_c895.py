import pathlib, re
s = pathlib.Path('c894.mjs').read_text()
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


# ══ c895: c893은 '샷건 경찰'이었다 — 사건 경찰 쪽은 되돌리고, 샷건 경찰(모두): 스테이지 1 체력 449.9 → 420 · 한 알 24.94 → 18 · 공격 거리 15% ↓ ══
rep("  function chDispCop(c) { if (c.sg || c.military || c.dc893) return; c.dc893 = true; c.hp = c.maxHp = c.maxHp * 420 / 301.9186994897014; }   /* c893: 사건 경찰 체력 420 (스테이지 1) */",
    "  function chDispCop(c) { }   /* c895: c893 되돌림 — 사건 경찰은 보통 경찰과 같다 (420 · 18 · 거리는 샷건 경찰로 옮김) */")
rep("/ (c.po95 ? 0.95 * 0.95 : 1) / (c.po866 ? 0.95 : 1) /* c866 · c815: 샷건은 그대로 */", "/ (c.po95 ? 0.95 * 0.95 : 1) / (c.po866 ? 0.95 : 1) /* c866 · c815: 샷건은 그대로 */ * 420 / 449.9495426249999 /* c895: 샷건 경찰 체력 420 */")
rep("const dmg = 25 * 1.05 * 0.95 /* c863 */ / (CH_EMUL * CH_E7);", "const dmg = 25 * 1.05 * 0.95 /* c863 */ * 18 / 24.9375 /* c895: 한 알 18 */ / (CH_EMUL * CH_E7);")
rep("* (c.sg ? 0.5 * 0.85 : 1) * (c.dc893 ? 0.85 : 1);   /* c893: 사건 경찰 공격 거리 15% ↓ */", "* (c.sg ? 0.5 * 0.85 * 0.85 /* c895: 샷건 공격 거리 15% ↓ */ : 1);")
pathlib.Path('c895_patch.py').write_text('C895_R = ' + repr(R) + '\n')
print(len(R))
