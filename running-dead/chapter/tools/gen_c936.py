import pathlib, re
s = pathlib.Path('c935.mjs').read_text()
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

import colorsys
def hx(h): return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
SH, _, SS = colorsys.rgb_to_hls(*hx('7d6a3c'))
def brown(h):
    H, L, S = colorsys.rgb_to_hls(*hx(h)); r = colorsys.hls_to_rgb(SH, L, max(S, SS * 0.8))
    return ''.join('%02x' % round(x * 255) for x in r)
MAP = {}
def mb(h, n, pre='0x'):
    b = brown(h); MAP[h] = b; rep(pre + h, pre + b, n)
# 터렛 (c932 갈색 섞인 회색 → 군인 갈색 색조)
mb('5a5246', 7)
# 공격 드론 — 팔 · 몸통 (검은 테두리 · 날개는 그대로)
sub("g.strokeStyle = '#5a6270'; g.lineWidth = 6; g.stroke();", "'#5a6270'", "'#" + brown('5a6270') + "'")
sub("g.fillStyle = '#3a414d'; g.fillRect(46, 50, 36, 28);", "'#3a414d'", "'#" + brown('3a414d') + "'")
print(MAP, brown('5a6270'), brown('3a414d'))
# 저격수 빨간 십자 30% 축소
sub("c.mark = new THREE.Sprite(diamondMat); c.mark.scale.set(1.3, 1.3, 1);", "c.mark.scale.set(1.3, 1.3, 1);", "c.mark.scale.set(1.3 * 0.7, 1.3 * 0.7, 1);   /* c936: 30% 축소 */")
pathlib.Path('c936_patch.py').write_text('C936_R = ' + repr(R) + '\n')
print(len(R))
