import pathlib, re
s = pathlib.Path('c1052.mjs').read_text()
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

# c1053: 판 시작에 에너지 5 (카피바라 · 탕탕처럼) — 소탕과 같은 값
rep("(ok ? `<button class=\"go\" data-go=\"1\">시작하기</button>`",
    "(ok ? `<button class=\"go\" data-go=\"1\" ${chEn() < CH_EN_RUN ? 'disabled data-why=\"에너지가 부족합니다\"' : ''}>시작하기<small class=\"gc\">${CH_EN_I(15)}${CH_EN_RUN}</small></button>`")
rep("CH_EN_SW = 5;", "CH_EN_SW = 5, CH_EN_RUN = 5 /* c1053: 판 시작 */;")
rep("/* c592 */ CH_SV.last = selN + selD; chSave();",
    "/* c592 */ if (chEn() < CH_EN_RUN) return; CH_SV.en -= CH_EN_RUN; /* c1053 */ CH_SV.last = selN + selD; chSave();")
sub("if (+a >= 1 && +a <= 4 && CH_DIF_NM[b] && chUnlocked(+a, b))",
    "chUnlocked(+a, b)) { CH_STG = +a;", "chUnlocked(+a, b) && chEn() >= CH_EN_RUN) { CH_SV.en -= CH_EN_RUN; chSave(); /* c1053 */ CH_STG = +a;")
# 결과 창 '다시 하기' — 에너지 표시, 모자라면 회색
sub('<button data-a="again" style="flex:1;',
    '<button data-a="again" style="flex:1;font:900 17px system-ui;color:#2b1400;background:linear-gradient(#ffb547,#f07b12);border:none;border-radius:14px;padding:13px 0">다시 하기</button>',
    '${CH_TUT ? `<button data-a="again" style="flex:1;font:900 17px system-ui;color:#2b1400;background:linear-gradient(#ffb547,#f07b12);border:none;border-radius:14px;padding:13px 0">다시 하기</button>` : chEn() >= CH_EN_RUN ? `<button data-a="again" style="flex:1;font:900 17px system-ui;color:#2b1400;background:linear-gradient(#ffb547,#f07b12);border:none;border-radius:14px;padding:13px 0;display:flex;align-items:center;justify-content:center;gap:6px">다시 하기<small style="display:flex;align-items:center;gap:2px;font:900 13px system-ui">${CH_EN_I(14)}${CH_EN_RUN}</small></button>` : `<button data-a="map" style="flex:1;font:900 15px system-ui;color:#8a93a3;background:#3a4250;border:none;border-radius:14px;padding:13px 0;display:flex;align-items:center;justify-content:center;gap:6px">에너지 부족<small style="display:flex;align-items:center;gap:2px;font:900 13px system-ui;filter:grayscale(1);opacity:.7">${CH_EN_I(14)}${CH_EN_RUN}</small></button>`}')
rep("#outg .gor .go{flex:1;min-width:0;margin:0}",
    "#outg .gor .go{flex:1;min-width:0;margin:0}#outg .go .gc{display:inline-flex;align-items:center;gap:2px;margin-left:8px;font:900 14px/1 system-ui;opacity:.9}#outg .go:disabled .gc svg{filter:grayscale(1);opacity:.6}")

pathlib.Path('c1053_patch.py').write_text('C1053_R = ' + repr(R) + '\n')
print(len(R))
