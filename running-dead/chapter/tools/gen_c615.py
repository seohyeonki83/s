import pathlib
s = pathlib.Path('c614.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); R.append((a, b))
L = s.split('\n')
# 1) 전부 리셋 (v5)
rep("    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();",
    "    if (!o.v5) { o = { genes: 0, clr: {}, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: false, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1 }; }   /* c615: 전부 리셋 (성장 · 특성 개편) */\n    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();")
rep("tut: t2, mig: 1, v2: 1, v3: 1, v4: 1 }", "tut: t2, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, tr: {}, seen: {} }")
# 2) 성장: 클릭 20 · +1 = +1%
rep([l for l in L if l.startswith("  const CH_UP_COST = 10;")][0], "  const CH_UP_COST = 20;   /* c615: 10 → 20 */")
rep([l for l in L if l.startswith("  const CH_UP_K = 0.005;")][0], "  const CH_UP_K = 0.01;   /* c615: +1 = +1% */")
rep("10번 채우면 +1 (능력 +0.5%)", "10번 채우면 +1 (능력 +1%)")
# 3) 특성: 시작 동료 · 괴력만 · 비용 5부터 +1
for k in ['leech', 'bat', 'bomb', 'cash', 'mut']:
    ln = [l for l in L if l.startswith("    { k: '%s'," % k)]; assert len(ln) == 1, k
    rep(ln[0] + "\n", "")
rep("  const chTrCost = (lv) => lv + 1;", "  const chTrCost = (lv) => 5 + lv;   /* c615: 5 · 6 · 7 … */")
rep("reduce((n, lv) => n + lv * (lv + 1) / 2, 0);", "reduce((n, lv) => n + 5 * lv + lv * (lv - 1) / 2, 0);   /* c615 */")
pathlib.Path('c615_patch.py').write_text('C615_R = ' + repr(R) + '\n')
print(len(R))
