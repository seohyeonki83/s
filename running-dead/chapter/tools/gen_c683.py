import pathlib
s = pathlib.Path('c682.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c683: 스테이지 칸 머리 — 한 줄로: 왼쪽 '스테이지 1' · 오른쪽 '외곽 도시 쉬움' (가운데는 비운다)
rep('let h = `<div class="hd"><div><div class="t1">스테이지 ${n} · <span class="df ${d}">${CH_DIF_NM[d]}</span>${cleared(key) ? \' · ★ 클리어\' : \'\'}</div><div class="t2">${I.nm}</div></div></div>`;',
    'let h = `<div class="hd one"><div class="l">스테이지 ${n}</div><div class="r">${I.nm} <span class="df ${d}">${CH_DIF_NM[d]}</span>${cleared(key) ? \' <span class="ck">★</span>\' : \'\'}</div></div>`;')
rep('if (!n) return `<div class="hd"><div><div class="t1">튜토리얼</div><div class="t2">생체 연구소</div></div></div>`',
    'if (!n) return `<div class="hd one"><div class="l">튜토리얼</div><div class="r">생체 연구소</div></div>`')
a = "#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}"
rep(a, a + "#outg .pn .hd.one{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:8px}#outg .pn .hd.one .l{font-size:20px;font-weight:900}#outg .pn .hd.one .r{font-size:18px;font-weight:900;text-align:right;white-space:nowrap}#outg .pn .hd.one .ck{color:#ffd34d}")
pathlib.Path('c683_patch.py').write_text('C683_R = ' + repr(R) + '\n'); print(len(R))
