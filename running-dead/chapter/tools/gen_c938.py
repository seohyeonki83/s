import pathlib, re
s = pathlib.Path('c937.mjs').read_text()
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

rep("    g.lineCap = 'round'; draw(9, 'rgba(40, 0, 0, 0.8)'); draw(5, '#ff2a2a');",
    "    if (CHAPTER) { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.22, '#ff3030'); gr.addColorStop(0.5, 'rgba(255, 30, 30, 0.9)'); gr.addColorStop(0.62, 'rgba(255, 30, 30, 0.35)'); gr.addColorStop(1, 'rgba(255, 30, 30, 0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); }   /* c938: 십자 대신 밝은 빨간 점 하나 */\n    else { g.lineCap = 'round'; draw(9, 'rgba(40, 0, 0, 0.8)'); draw(5, '#ff2a2a'); }")
rep("c.mark.scale.set(1.3 * 0.7 * 0.7, 1.3 * 0.7 * 0.7, 1);   /* c937 · c936: 30% 축소 두 번 */", "c.mark.scale.set(0.5, 0.5, 1);   /* c938: 빨간 점 (번짐 포함 지름 0.5칸) */")
pathlib.Path('c938_patch.py').write_text('C938_R = ' + repr(R) + '\n')
print(len(R))
