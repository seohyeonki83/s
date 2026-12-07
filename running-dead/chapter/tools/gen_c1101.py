import pathlib
s = pathlib.Path('c1100.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("rw.card && [chWpImg('taser', rw.card[0], s + 4), rw.card[1]]].filter(Boolean).map(([i, n]) => `<span class=\"ri\">${i}<b>${n}</b></span>`).join('');",
    "rw.card && [null, rw.card[1]]].filter(Boolean).map(([i, n]) => i === null ? `<span class=\"ri rtx\" style=\"white-space:nowrap\"><b style=\"color:${(CH_GR[rw.card[0]] || CH_GR[2]).col}\">${(CH_GR[rw.card[0]] || CH_GR[2]).nm} 무기 ${n}개</b></span>` /* c1101: 테이저 그림 대신 글로 (무작위 무기라서) */ : `<span class=\"ri\">${i}<b>${n}</b></span>`).join('');")
pathlib.Path('c1101_patch.py').write_text('C1101_R = ' + repr(R) + '\n'); print('GEN_OK')
