import pathlib, re
s = pathlib.Path('c1049.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1050: 보스 그림 다시 찍음 — 불도저 · 장갑차가 '내가 노리는 대상' 빨강으로 찍혀 있던 것 · 장갑차 가운데로
import json, base64
i = s.index('const CH_BOSS_IMG = {'); j = s.index('};', i); D = json.loads(s[i + len('const CH_BOSS_IMG = '):j + 1])
for k in ['dozer', 'tank']:
    rep(D[k], 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path('boss_%s_c1050.jpg' % k).read_bytes()).decode())

pathlib.Path('c1050_patch.py').write_text('C1050_R = ' + repr(R) + '\n')
print(len(R))
