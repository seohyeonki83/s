import pathlib, re
s = pathlib.Path('c934.mjs').read_text()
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
SH, _, SS = colorsys.rgb_to_hls(*hx('7d6a3c'))           # 군인 색조
def brown(h):                                              # 밝기 그대로 · 색조와 채도를 군인 쪽으로
    H, L, S = colorsys.rgb_to_hls(*hx(h)); r = colorsys.hls_to_rgb(SH, L, max(S, SS * 0.8))
    return ''.join('%02x' % round(x * 255) for x in r)
MAP = {}
def mb(h, n, pre='0x'):
    b = brown(h); MAP[h] = b; rep(pre + h, pre + b, n)
# 저격수 (COLOR 줄)
sub("const COLOR = { me:", "sniper: 0x556b2f,", "sniper: 0x" + brown('556b2f') + " /* c935: 군사 = 갈색 */,")
# 군인 차 · 장갑차 · 건트럭
mb('4a5a32', 4); mb('2a3320', 4); mb('3c4a2a', 2); mb('222b16', 1); mb('1a2010', 1); mb('2e3a1e', 1); mb('263018', 1); mb('1c2412', 1)
# 군부대 · 군사기지 · 막사 (벽 · 지붕)
mb('5b6b2f', 1, "'#"); mb('4d5b26', 1, "'#"); mb('6b7b3f', 1, "'#"); mb('232b14', 1); mb('2a3218', 3)
# 무기 상자 (군용)
mb('4f6a2c', 2, "'#"); mb('62823a', 1, "'#"); mb('2f4119', 1, "'#")
# 군사 로봇 소개 아이콘
mb('2f5a1a', 1, "'#"); mb('1b3310', 1)   # 군사 로봇 테두리
print(MAP, 'sniper', brown('556b2f'))
pathlib.Path('c935_patch.py').write_text('C935_R = ' + repr(R) + '\n')
print(len(R))
