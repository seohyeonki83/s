import pathlib, re
s = pathlib.Path('c1051.mjs').read_text()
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

# c1052: 침투 화면 — 보스 그림 · 전부 가운데 정렬
rep("chBossI(CH_STG, CH_DIF)[0] + ' 물리치기') + '</div><div class=\"k\">서브 미션</div>'",
    "chBossI(CH_STG, CH_DIF)[0] + ' 물리치기') + '</div>' + ((B) => '<img class=\"bi\" src=\"' + (B[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[B[2]] || CH_BOSS_IMG.tank) + '\" alt=\"\">')(chBossI(CH_STG, CH_DIF)) + '<div class=\"k\">서브 미션</div>'")
rep("#ldx .gl{width:min(320px,84vw);text-align:left;letter-spacing:0}", "#ldx .gl{width:min(320px,84vw);text-align:center;letter-spacing:0;display:flex;flex-direction:column;align-items:center}#ldx .gl .bi{width:180px;height:138px;object-fit:cover;border-radius:12px;border:2px solid #3a2020;margin-top:12px}#ldx .st{text-align:center!important}")

# 건트럭 그림도 지금 게임으로 다시 (가운데)
import re, base64
_g = re.search(r'CH_BOSS_IMG\.gtruck = "([^"]+)"', s).group(1)
rep(_g, 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path('boss_gtruck_c1052.jpg').read_bytes()).decode())

pathlib.Path('c1052_patch.py').write_text('C1052_R = ' + repr(R) + '\n')
print(len(R))
