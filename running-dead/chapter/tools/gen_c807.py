import pathlib, re
s = pathlib.Path('c806.mjs').read_text()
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

# ══ c807: 고정 터렛 — 부딪는 크기(r)를 보이는 테두리(고정대 끝)에 맞춘다 (덩치처럼) · 건트럭 포탑은 고정대가 없어 그대로 ══
rep("c.mesh.add(L); } }   /* c588: 땅에 박힌 고정대 4개 */", "c.mesh.add(L); } }   /* c588: 땅에 박힌 고정대 4개 */ c.r = Math.max(c.r || 0, CH_TUR_EDGE * c.mesh.scale.x);   /* c807: 테두리에 맞는 콜라이더 */")
rep("  const chTurLeg = (() =>", "  const CH_TUR_EDGE = 0.66 + 0.064;   /* c807: 고정대 끝 (터렛 그림 반지름) */\n  const chTurLeg = (() =>")
rep("    for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L);", "    for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L); t.r = BODY * 1.35;   /* c807: 건트럭 포탑은 원래 크기 */")
pathlib.Path('c807_patch.py').write_text('C807_R = ' + repr(R) + '\n')
print(len(R))
