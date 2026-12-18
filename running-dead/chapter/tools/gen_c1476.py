import pathlib
s = pathlib.Path('c1475.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("  if (!CH_SV.t1461) { CH_SV.t1461 = 1; for (const g of ['gun', 'helmet', 'shoes', 'bag']) chCharAdd(g); chSave(); }   /* c1461: 테스트용 캐릭터 4마리 (나중에 지움) */",
    "  if (!CH_SV.t1476) { if (CH_SV.t1461) for (const g of ['gun', 'helmet', 'shoes', 'bag']) { const L = chChars(), c = L.filter((q) => q.g.length === 1 && q.g[0] === g).sort((a, b) => a.id - b.id)[0]; if (c) { L.splice(L.indexOf(c), 1); if (CH_SV.chU === c.id) CH_SV.chU = 0; } } CH_SV.t1476 = 1; chSave(); }   /* c1476: c1461에 공짜로 준 테스트 캐릭터 4마리 회수 (그 장비 1개짜리 중 가장 먼저 생긴 것) — 새로 주지 않는다 */")
pathlib.Path('c1476_patch.py').write_text('C1476_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
