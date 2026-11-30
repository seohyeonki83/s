import pathlib
s = pathlib.Path('c686.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c687: 머리 줄 — 왼쪽 '스테이지 1 쉬움' · 오른쪽 맵 이름 (★)
rep('let h = `<div class="hd one"><div class="l">스테이지 ${n}</div><div class="r">${I.nm} <span class="df ${d}">${CH_DIF_NM[d]}</span>${cleared(key) ? \' <span class="ck">★</span>\' : \'\'}</div></div>`;',
    'let h = `<div class="hd one"><div class="l">스테이지 ${n} <span class="df ${d}">${CH_DIF_NM[d]}</span></div><div class="r">${I.nm}${cleared(key) ? \' <span class="ck">★</span>\' : \'\'}</div></div>`;')
pathlib.Path('c687_patch.py').write_text('C687_R = ' + repr(R) + '\n'); print(len(R))
