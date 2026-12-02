import pathlib, re
s = pathlib.Path('c876.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c877: 뽑기 한 번마다 강화제도 덤으로 — 종류 랜덤(5종 중 하나) · 1 ~ 5개 랜덤. 카드 5장 아래 한 줄로 보여준다 ══
rep("      chSave(); const best = Math.max(...got.map(([, g]) => g)), G = CH_GR[best], up = got.map(([k, g]) => g > before[k] && g === chWpGr(k));",
    "      const ek = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)], en = 1 + Math.floor(Math.random() * 5); CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ek] = (CH_SV.enh[ek] || 0) + en;   /* c877: 덤 강화제 */\n      chSave(); const best = Math.max(...got.map(([, g]) => g)), G = CH_GR[best], up = got.map(([k, g]) => g > before[k] && g === chWpGr(k));")
rep("등급 상승!</div>' : ''}</div>`).join('')}</div><div class=\"tp\">탭해서 닫기</div></div>`;",
    "등급 상승!</div>' : ''}</div>`).join('')}</div><div class=\"ex5\">${chEnhImg(ek, 34)}<span>${CH_ENH[ek].nm}</span><b>+${en}</b></div><div class=\"tp\">탭해서 닫기</div></div>`;")
rep("        rv.querySelectorAll('.c5').forEach((c, i) => an(c,", "        { const e5 = rv.querySelector('.ex5'); if (e5) an(e5, [{ transform: 'translateY(14px)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 380, delay: 120 * CH_GC_N + 80, easing: 'ease-out', fill: 'backwards' }); }   /* c877 */\n        rv.querySelectorAll('.c5').forEach((c, i) => an(c,")
CSS = r'''#outg .gcx .ex5{display:flex;align-items:center;gap:8px;margin-top:14px;padding:7px 16px 7px 10px;border-radius:14px;background:rgba(0,0,0,.5);border:1.5px solid #3a4454;font:800 14px system-ui;color:#e8ecf2}#outg .gcx .ex5 b{font:900 20px system-ui;color:#5fd38f;margin-left:2px}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c877_patch.py').write_text('C877_R = ' + repr(R) + '\n')
print(len(R))
