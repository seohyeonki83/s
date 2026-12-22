# c1663: 타입 E 첫 차례 = 불도저 1 + 건트럭 2
s = open('c1662.mjs').read(); R = []
def rep(o, n, k=1):
    global s
    assert s.count(o) == k, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("wav: [{ d: 2 }, { d: 2, h: 2 }]", "wav: [{ d: 1, g: 2 } /* c1663 */, { d: 2, h: 2 }]")
rep("(d 불도저 · h 박격포", "(d 불도저 · g 건트럭 · h 박격포")
rep("CH_TE_NM = { d: '불도저', ", "CH_TE_NM = { d: '불도저', g: '건트럭', ")
rep("if (w.teK === 'd' || w.teK === 't') { chBossSpawn(w.seg, w.teK === 't' ? 'tank' : undefined); return; }", "const cv = { d: 'dozer', t: 'tank', g: 'gtruck' }[w.teK]; if (cv) { chBossSpawn(w.seg, cv); return; }")
open('c1663_patch.py', 'w').write('C1663_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
