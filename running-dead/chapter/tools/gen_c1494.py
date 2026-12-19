import pathlib
s = pathlib.Path('c1493.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 무기 강화제 비용 — 마지막 단계 300개, 중간은 단계마다 1~5단계 그대로
rep("const chEuCost = (lv) => 10 + 5 * lv;",
    "const CH_EU_COST = [10, 15, 20, 25, 30, 40, 50, 65, 80, 100];   /* c1494: 마지막 단계 100 · 1~5단계는 그대로 (합 435) */\n  const chEuCost = (lv) => CH_EU_COST[Math.max(0, Math.min(9, lv))];")
# 예전 세이브: 이미 찍은 칸은 그때 쓴 강화제(10 + 5×단계)로 다시 계산 — 모자라면 칸을 줄이고, 남는 건 강화제로 돌려준다 (c1264와 같은 방식)
rep("    CH_SV.e1263 = CH_SV.e1264 = 1; chSave(); }",
    "    CH_SV.e1263 = CH_SV.e1264 = CH_SV.e1494 = 1; chSave(); }\n"
    "  if (!CH_SV.e1494) {   /* c1494: 비용 10 + 5×단계 → CH_EU_COST */\n"
    "    const old = (lv) => 10 + 5 * lv; CH_SV.eu = CH_SV.eu || {}; CH_SV.enh = CH_SV.enh || {};\n"
    "    for (const k of Object.keys(CH_EU)) for (const u of CH_EU[k]) { const L = Math.max(0, Math.min(10, CH_SV.eu[u.id] || 0)); if (!L) continue; let paid = 0; for (let l = 0; l < L; l++) paid += old(l);\n"
    "      let n = 0; while (n < L && paid >= chEuCost(n)) { paid -= chEuCost(n); n++; } CH_SV.eu[u.id] = n; CH_SV.enh[k] = (CH_SV.enh[k] || 0) + paid; }\n"
    "    CH_SV.e1494 = 1; chSave(); }")
pathlib.Path('c1494_patch.py').write_text('C1494_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
