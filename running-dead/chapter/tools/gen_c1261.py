import pathlib
s = pathlib.Path('c1260.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("        `<div class=\"sq\">쓰는 것</div><div class=\"sqr use\"><span>${CH_EN_I(20)}-${CH_EN_SW}</span><small>남은 에너지 ${chEn()} → ${chEn() - CH_EN_SW}</small></div>` +\n", "        /* c1261: 쓰는 것 줄 없앰 */\n")
pathlib.Path('c1261_patch.py').write_text('C1261_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
