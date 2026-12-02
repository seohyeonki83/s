import pathlib, re
s = pathlib.Path('c823.mjs').read_text()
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

# ══ c824: 주유소 주유기를 공격 대상으로 — 금고 · 강화제 박스와 같은 순위 (손 닿으면 친다 · 동료도) · 부서지면 c822 폭파 연출 ══
rep("    }\n    return nsB;\n  }\n  // ── 부술 수 있는 사물 (v239)", "    }\n    if (CHAPTER && !z.space) for (const b of chOutProps) { if (b.prop !== 'pump' || b.dead || b.inv) continue; const nd = Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - b.r; if (nd <= (z !== me && hotObj(b) ? 4 * MELEE : MELEE) && nd < nsD) { nsD = nd; nsB = b; } }   /* c824: 주유기 = 금고와 같은 순위 */\n    return nsB;\n  }\n  // ── 부술 수 있는 사물 (v239)")
pathlib.Path('c824_patch.py').write_text('C824_R = ' + repr(R) + '\n')
print(len(R))
