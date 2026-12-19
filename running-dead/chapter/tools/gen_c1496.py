import pathlib
s = pathlib.Path('c1495.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 무기 강화제 비용 — 1단계부터 단계마다 똑같이 +15 (15 · 30 · … · 150)
rep("const chEuCost = (lv) => CH_EU_COST2[Math.max(0, Math.min(9, lv))];",
    "const chEuCost = (lv) => 15 * (Math.max(0, Math.min(9, lv)) + 1);   /* c1496: 단계마다 +15 똑같이 (15 · 30 · … · 150, 합 825) · CH_EU_COST2 (c1495 비용)는 예전 세이브 정리에만 쓴다 */")
# 예전 세이브 정리 — 앞 단계 정리를 거친 세이브는 한 번에 새 비용으로 (플래그를 같이 세운다), c1495 세이브는 c1495 비용표로 낸 만큼 다시 계산
rep("CH_SV.e1263 = CH_SV.e1264 = CH_SV.e1494 = CH_SV.e1495 = 1; chSave(); }", "CH_SV.e1263 = CH_SV.e1264 = CH_SV.e1494 = CH_SV.e1495 = CH_SV.e1496 = 1; chSave(); }")
rep("    CH_SV.e1494 = CH_SV.e1495 = 1; chSave(); }", "    CH_SV.e1494 = CH_SV.e1495 = CH_SV.e1496 = 1; chSave(); }")
rep("    CH_SV.e1495 = 1; chSave(); }",
    "    CH_SV.e1495 = CH_SV.e1496 = 1; chSave(); }\n"
    "  if (!CH_SV.e1496) {   /* c1496: c1495 비용표 → 15×단계 (모자라면 칸을 줄이고, 남는 건 강화제로 돌려준다) */\n"
    "    CH_SV.eu = CH_SV.eu || {}; CH_SV.enh = CH_SV.enh || {};\n"
    "    for (const k of Object.keys(CH_EU)) for (const u of CH_EU[k]) { const L = Math.max(0, Math.min(10, CH_SV.eu[u.id] || 0)); if (!L) continue; let paid = 0; for (let l = 0; l < L; l++) paid += CH_EU_COST2[l];\n"
    "      let n = 0; while (n < L && paid >= chEuCost(n)) { paid -= chEuCost(n); n++; } CH_SV.eu[u.id] = n; CH_SV.enh[k] = (CH_SV.enh[k] || 0) + paid; }\n"
    "    CH_SV.e1496 = 1; chSave(); }")
pathlib.Path('c1496_patch.py').write_text('C1496_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
