import pathlib
s = pathlib.Path('c1481.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 3차: 새끼 번식 — 분열세포가 터졌는데 산성(자폭 스위치)이 묻어 있으면 7%×단계로 3마리 (아니면 1마리)
rep("makeZombie(t); if (CHAPTER) chRotRoll(t);", "const chBbAc = CHAPTER && t.goo;   /* c1482: makeZombie가 산성을 지우니 먼저 기억 */ makeZombie(t); if (CHAPTER) chRotRoll(t);")
rep("(chChr.has('madsci') ? 20 : 0)) / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */) chParasite(t);",
    "(chChr.has('madsci') ? 20 : 0)) / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */) { const n = chBbAc && Math.random() * 100 < 7 * chEu('bomb_baby') ? 3 : 1; for (let i = 0; i < n; i++) chParasite(t); }   /* c1482: 새끼 번식 0~70% → 3마리 */")
rep("      if (CHAPTER && c.maxHp > 0 && c.hp <= 0 && !c.robot && !c.babyT && c.state !== 'held') { c.babyT = 1; if (Math.random() * 100 < chEuNew('bomb_baby', 20, 50)) chParasite(c);   /* c856: 20~50% */ }   /* c844: 새끼 번식 5~50% */\n", "")
rep("{ ds: '산성이 묻은 적이 쓰러지면 확률로 새끼 좀비가 생깁니다.', v: (L) => L ? `확률 ${chP(L, 20, 50)}%` : '생기지 않음' }",
    "{ ds: '산성이 묻은 인간이 분열세포로 새끼 좀비를 낳을 때 확률로 3마리가 나옵니다.', v: (L) => L ? `3마리 확률 ${7 * L}%` : '효과 없음' }")
rep("(chEu('bomb_baby') ? ` · 새끼 ${Math.round(chEuNew('bomb_baby', 20, 50))}%` : '')", "(chEu('bomb_baby') ? ` · 새끼 3마리 ${7 * chEu('bomb_baby')}%` : '')")
rep("if (E('bomb_baby')) R.push(['새끼 번식', P('bomb_baby', 20, 50) + '%']);", "if (E('bomb_baby')) R.push(['새끼 번식', '3마리 ' + 7 * E('bomb_baby') + '%']);")
pathlib.Path('c1482_patch.py').write_text('C1482_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
