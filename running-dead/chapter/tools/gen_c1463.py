import pathlib
s = pathlib.Path('c1462.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 캐릭터 화면 분해 버튼: 회색 (못 누르는 것처럼 보임) → 빨강
rep('<button class="mbt g dz" data-cdis="1">분해</button>', '<button class="mbt r dz" data-cdis="1">분해</button>')
rep('#outg .mbt.dz{flex:none;width:76px;font-size:16px;background:#3a4452;box-shadow:0 4px 0 #1c232c}', '#outg .mbt.dz{flex:none;width:76px;font-size:16px}')
pathlib.Path('c1463_patch.py').write_text('C1463_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
