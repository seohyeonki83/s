import pathlib
s = pathlib.Path('c695.mjs').read_text()
a = '<span style="font-size:22px;display:flex">${chMisIcon(i)}</span>'
assert s.count(a) == 1
# c696: 서브 미션 자세히 창 — 보물상자 그림(크기 없는 SVG)이 0으로 접혀 안 보이던 것 → 크기를 정해 준다
R = [(a, '<span style="font-size:22px;display:flex;flex:none">${chMisIcon(i).replace(\'class="mi"\', \'class="mi" width="26" height="22"\')}</span>')]
pathlib.Path('c696_patch.py').write_text('C696_R = ' + repr(R) + '\n'); print(len(R))
