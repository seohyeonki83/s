import pathlib, re
s = pathlib.Path('c992.mjs').read_text()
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


# 클리어 연출: 어려움을 깼을 때만 다음 스테이지에 머문다. 쉬움 · 보통은 남은 난이도가 있으니 깬 스테이지로 돌아와 다음 난이도를 고른 채로
rep("        await wait(1300);   /* c991:", "        await wait(1300);\n        if (!anim.t && anim.d !== 'h') await pan(x0, 900);   /* c993: 어려움이 아니면 남은 난이도가 있으니 깬 스테이지로 돌아온다 */   /* c991:")
subs("    if (anim) chOgAnim(ov, anim, pre, () => {", [("() => { anim = null;", "() => { const a0 = anim; anim = null;"), ("selN = curN; selD = defD(curN);", "selN = curN; selD = defD(curN); if (!a0.t && a0.d !== 'h') { selN = a0.n; selD = defD(a0.n); }   /* c993: 어려움이 아니면 깬 스테이지의 다음 난이도 */")])
pathlib.Path('c993_patch.py').write_text('C993_R = ' + repr(R) + '\n')
print(len(R))
