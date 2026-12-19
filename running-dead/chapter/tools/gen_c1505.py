import pathlib
s = pathlib.Path('c1504.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 1. 빨간 점 — 보석으로 뽑을 수 있으면 무기 탭 · 뽑기 탭에도 (전: 합성할 수 있을 때만)
rep("w = chWpCanMg(); dotSet(",
    "w = chWpCanMg() || (CH_SV.gem || 0) >= CH_GC_COST /* c1505: 보석 10개 이상이면 뽑기도 */; dotSet(")
# ── 2. 뽑기 버튼에도 — ×1은 보석 10개 이상 · ×5는 50개 이상
rep("<span class=\"cost\">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST * n}</s><b>무료</b>` : `<b>${CH_GC_COST * n}</b>`}</span></button>`).join('')}",
    "<span class=\"cost\">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST * n}</s><b>무료</b>` : `<b>${CH_GC_COST * n}</b>`}</span>${(CH_SV.gem || 0) >= CH_GC_COST * n ? '<span class=\"bd2 dot\"></span>' /* c1505 */ : ''}</button>`).join('')}")
rep("#outg .gc2 .gcb.g2 .pull.x5:active{box-shadow:0 2px 0 #7a1f8e}",
    "#outg .gc2 .gcb.g2 .pull.x5:active{box-shadow:0 2px 0 #7a1f8e}\n#outg .gc2 .gcb.g2 .pull{position:relative;overflow:visible}#outg .gc2 .gcb.g2 .pull .bd2.dot{position:absolute;top:-5px;left:-3px;right:auto;width:14px;height:14px;padding:0;border-radius:50%;background:#ff3b5c;border:2px solid #0d1117;box-shadow:0 2px 4px rgba(0,0,0,.5);box-sizing:content-box;pointer-events:none}")
# ── 3. 지도 아래 무기 탭 · 무기 안 뽑기 탭을 처음 그릴 때도 같은 조건
rep("무기${chEuCan() > 0 || CH_EU_TABS.some(chEuFree) || chWpCanMg() ?", "무기${chEuCan() > 0 || CH_EU_TABS.some(chEuFree) || chWpCanMg() || (CH_SV.gem || 0) >= CH_GC_COST /* c1505 */ ?")
rep("['eqs', CH_GEM_I(18), '뽑기', chWpCanMg()]", "['eqs', CH_GEM_I(18), '뽑기', chWpCanMg() || (CH_SV.gem || 0) >= CH_GC_COST /* c1505 */]")
pathlib.Path('c1505_patch.py').write_text('C1505_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
