import pathlib
s = pathlib.Path('c1494.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 무기 강화제 비용 — 10에서 150까지 단계마다 약 1.35배 (뒤로 갈수록 가파르게)
rep("const chEuCost = (lv) => CH_EU_COST[Math.max(0, Math.min(9, lv))];",
    "const CH_EU_COST2 = [10, 15, 20, 25, 35, 45, 60, 80, 110, 150];   /* c1495: 마지막 단계 150 · 단계마다 약 1.35배씩 (합 550) */\n  const chEuCost = (lv) => CH_EU_COST2[Math.max(0, Math.min(9, lv))];")
rep("const CH_EU_COST = [10, 15, 20, 25, 30, 40, 50, 65, 80, 100];",
    "const CH_EU_COST = [10, 15, 20, 25, 30, 40, 50, 65, 80, 100];   /* c1495: c1494 비용 — 이제 예전 세이브 정리에만 쓴다 */")
# 예전 세이브 정리 — 아주 옛날 세이브와 c1494 전 세이브는 바로 새 비용으로, c1494 세이브는 c1494 비용표로 낸 만큼 다시 계산
rep("CH_SV.e1263 = CH_SV.e1264 = CH_SV.e1494 = 1; chSave(); }", "CH_SV.e1263 = CH_SV.e1264 = CH_SV.e1494 = CH_SV.e1495 = 1; chSave(); }")
rep("    CH_SV.e1494 = 1; chSave(); }",
    "    CH_SV.e1494 = CH_SV.e1495 = 1; chSave(); }\n"
    "  if (!CH_SV.e1495) {   /* c1495: c1494 비용표 → CH_EU_COST2 (모자라면 칸을 줄이고, 남는 건 강화제로 돌려준다) */\n"
    "    CH_SV.eu = CH_SV.eu || {}; CH_SV.enh = CH_SV.enh || {};\n"
    "    for (const k of Object.keys(CH_EU)) for (const u of CH_EU[k]) { const L = Math.max(0, Math.min(10, CH_SV.eu[u.id] || 0)); if (!L) continue; let paid = 0; for (let l = 0; l < L; l++) paid += CH_EU_COST[l];\n"
    "      let n = 0; while (n < L && paid >= chEuCost(n)) { paid -= chEuCost(n); n++; } CH_SV.eu[u.id] = n; CH_SV.enh[k] = (CH_SV.enh[k] || 0) + paid; }\n"
    "    CH_SV.e1495 = 1; chSave(); }")
pathlib.Path('c1495_patch.py').write_text('C1495_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
