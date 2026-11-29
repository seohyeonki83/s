import pathlib
s = pathlib.Path('c654.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c655: 특성 한 단계 비용 10 · 11 · 12 … (전 5 · 6 · 7) · 찍은 특성 한 번 리셋 (포인트는 전부 돌려받는다)
rep("const chTrCost = (lv) => 5 + lv;", "const chTrCost = (lv) => 10 + lv;   /* c655: 10 · 11 · 12 … */")
rep("return n + 5 * lv + lv * (lv - 1) / 2; }, 0);", "return n + 10 * lv + lv * (lv - 1) / 2; }, 0);   /* c655 */")
rep("    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();", "    if (!o.t655) { o.tr = {}; o.t655 = 1; }   /* c655: 특성만 리셋 (유전자 · 성장 · 클리어 기록은 그대로) */\n    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();")
pathlib.Path('c655_patch.py').write_text('C655_R = ' + repr(R) + '\n')
print(len(R))
