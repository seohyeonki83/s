import pathlib
s = pathlib.Path('c1262.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chEuCost = (lv) => 10 + 3 * lv;   /* c1262: 단계마다 +3 (10 · 13 · … · 37) */", "const chEuCost = (lv) => 10 + 4 * lv;   /* c1263: 단계마다 +4 (10 · 14 · … · 46) */")
rep("  const chEuCan = () =>", """  if (!CH_SV.e1263) {   /* c1263: 비용이 단계마다 +2 → +4 로 바뀌어서, 이미 찍은 칸은 그때 쓴 강화제로 다시 계산 — 모자라면 칸을 줄이고, 남는 건 강화제로 돌려준다 */
    const old = (lv) => 10 + 2 * lv; CH_SV.eu = CH_SV.eu || {}; CH_SV.enh = CH_SV.enh || {};
    for (const k of Object.keys(CH_EU)) for (const u of CH_EU[k]) { const L = chEu(u.id); if (!L) continue; let paid = 0; for (let l = 0; l < L; l++) paid += old(l);
      let n = 0; while (n < L && paid >= chEuCost(n)) { paid -= chEuCost(n); n++; } CH_SV.eu[u.id] = n; CH_SV.enh[k] = (CH_SV.enh[k] || 0) + paid; }
    CH_SV.e1263 = 1; chSave(); }
  const chEuCan = () =>""")
pathlib.Path('c1263_patch.py').write_text('C1263_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
