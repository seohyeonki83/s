import pathlib
s = pathlib.Path('c685.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
CK = '<div class="ck" style="border:0;background:none;display:flex;align-items:center;justify-content:center">'
# c686: 보상 칸 — 작은 '보상' 제목 · 마름모 없이, 흰 글씨 '클리어 보상' (서브 미션 글과 같은 크기 · 왼쪽) + 오른쪽 보상
rep('`<div class="cd"><div class="k">보상</div><div class="rw ${got ? \'got\' : \'\'}">' + CK + '${CH_DIA(got, 20)}</div><div class="lb"></div>',
    '`<div class="cd"><div class="rw ${got ? \'got\' : \'\'}"><div class="lb">클리어 보상</div>')
rep('`<div class="cd"><div class="k">보상</div><div class="rw got">' + CK + '${CH_DIA(true, 20)}</div><div class="lb"></div>',
    '`<div class="cd"><div class="rw got"><div class="lb">클리어 보상</div>')
pathlib.Path('c686_patch.py').write_text('C686_R = ' + repr(R) + '\n'); print(len(R))
