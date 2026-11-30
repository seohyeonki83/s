import pathlib
s = pathlib.Path('c683.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
CK = '<div class="ck" style="border:0;background:none;display:flex;align-items:center;justify-content:center">'
# c684: 보상 줄 = 서브 미션 줄과 같은 꼴 — 마름모 · '첫 클리어' · 오른쪽에 유전자 · 특성 포인트
rep('`<div class="cd"><div class="k">보상</div><div class="rw ${got ? \'got\' : \'\'}"><div class="gi">${CH_GENE_I()}${g}</div><div class="lb">첫 클리어 · ${CH_TP_I(14)}${CH_TP_CLR}${got ? \' · 받음 ✓\' : \'\'}</div></div></div>`;',
    '`<div class="cd"><div class="k">보상</div><div class="rw ${got ? \'got\' : \'\'}">' + CK + '${CH_DIA(got, 20)}</div><div class="lb"></div><div class="gi">${CH_GENE_I()}${g} · ${CH_TP_I(14)}${CH_TP_CLR}</div></div></div>`;')
rep('`<div class="cd"><div class="k">보상</div><div class="rw got"><div class="gi">${CH_GENE_I()}500</div><div class="lb">첫 클리어 · 받음 ✓</div></div></div>`',
    '`<div class="cd"><div class="k">보상</div><div class="rw got">' + CK + '${CH_DIA(true, 20)}</div><div class="lb"></div><div class="gi">${CH_GENE_I()}500</div></div></div>`')
pathlib.Path('c684_patch.py').write_text('C684_R = ' + repr(R) + '\n'); print(len(R))
