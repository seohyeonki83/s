import pathlib, re
s = pathlib.Path('c990.mjs').read_text()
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


# 클리어 연출: 새로 열린 스테이지로 간 카메라가 되돌아갔다가 순간이동하던 것 → 그 자리에 머문다
rep("        await wait(1300);\n        await pan(x0, 900);\n", "        await wait(1300);   /* c991: 되돌아가지 않고 새로 열린 스테이지에 머문다 (전: 제자리로 갔다가 다시 그릴 때 순간이동) */\n")
sub("    if (anim) chOgAnim(ov, anim, pre, () => {", "mode = null; closeSheet(); draw(); });",
    "mode = null; closeSheet(); { const m0 = ov.querySelector('.map'); draw(m0 ? m0.scrollLeft : 0); }   /* c991: 지도는 보던 자리 그대로 다시 그리고, 고른 곳이 화면 밖이면 부드럽게 옮긴다 */\n      { const m = ov.querySelector('.map'), nd = ov.querySelector(selN ? `.nd[data-st=\"${selN}\"]` : '.nd[data-tn]'); if (m && nd) { const to = Math.max(0, Math.min(m.scrollWidth - m.clientWidth, nd.offsetLeft + nd.offsetParent.offsetLeft - m.clientWidth / 2)), x0 = m.scrollLeft, t0 = performance.now(); if (Math.abs(to - x0) > 2) { const f = (t) => { const k = Math.min(1, (t - t0) / 700), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; m.scrollLeft = x0 + (to - x0) * e; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); } } } });")
pathlib.Path('c991_patch.py').write_text('C991_R = ' + repr(R) + '\n')
print(len(R))
