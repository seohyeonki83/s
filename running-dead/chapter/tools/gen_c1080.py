import pathlib, re
s = pathlib.Path('c1079.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1080: 스페셜 · 한정 보급은 상점에서 바로 뽑는다 (탕탕 · 카피바라처럼 상자는 상점 맨 위) — 뽑기 탭에는 보관함 · 합성 · 일반 뽑기만
#   · 상점의 바로가기 배너 2개 → 진짜 뽑기 블록 (1회 · 10회) + 확률 돋보기. 뽑고 나면 결과만 보여주고 상점 그대로 (보던 자리), 카드는 뽑기 탭 보관함에 들어간다
#   · 성장 기금은 '카드 · 패스' 줄로
#   · 상점에서 뭘 사면 화면이 맨 위로 튀던 것 고침 (다시 그려도 보던 자리 그대로) · 보석 묶음을 사면 엉뚱한 칸이 튀던 것 고침
rep("@keyframes shpPop{", "#outg .shp .slx{display:flex;align-items:center;justify-content:space-between}#outg .shp .slx .gci{width:32px;height:32px;padding:0;border-radius:50%;border:2px solid #4a1d85;background:#f3eaff;display:flex;align-items:center;justify-content:center;font-size:16px;box-shadow:0 2px 6px rgba(0,0,0,.5)}#outg .shp .slx .gci svg path,#outg .shp .slx .gci svg circle{stroke:#4a1d85}"
    "#outg .shp .gsp{padding:14px;border-radius:18px;background:linear-gradient(135deg,#3a2408,#1c1408);border:2px solid #ffb02e;box-shadow:0 0 14px rgba(255,176,46,.3)}#outg .shp .gsp.lim{background:linear-gradient(135deg,#2a0f3a,#170a24);border-color:#e07bff;box-shadow:0 0 14px rgba(224,123,255,.3)}"
    "#outg .shp .gsh{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-bottom:12px}#outg .shp .gsh b{font:900 18px system-ui;color:#ffd34d}#outg .shp .gsp.lim .gsh b{color:#f0b8ff}#outg .shp .gsh span{font:700 13px system-ui;color:#e8d2a8}#outg .shp .gsh em{font-style:normal;font-weight:900;color:#ffb02e}"
    "#outg .shp .gsb{display:flex;gap:10px}#outg .shp .spb{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;padding:12px 0;border:0;border-radius:14px;background:linear-gradient(#ffcf5a,#f08c12);box-shadow:0 4px 0 #8a4a06;color:#2b1400;font:900 18px system-ui}#outg .shp .spb small{display:flex;align-items:center;gap:3px;font:900 14px system-ui}#outg .shp .spb:disabled{filter:grayscale(1);opacity:.55}#outg .shp .gsp.lim .spb{background:linear-gradient(#f0a8ff,#b05ae6);box-shadow:0 4px 0 #5a2a8a}"
    "@keyframes shpPop{")

# 뽑기 탭에서 스페셜 · 한정 블록을 떼어 함수로
L = line("['l', 's'].map((t) => { const lk = chLimK();")
body = L.strip(); assert body.endswith(" +"), body[-40:]; body = body[:-2]
rep(L + "\n", "")
rep("    const eqSheet = (pop, popG) => {", "    const spBlocks = () => " + body + ";   /* c1080: 스페셜 · 한정 보급 블록 — 상점에서 뽑는다 */\n    const eqSheet = (pop, popG) => {")

# 상점 — 옛 '카드 · 패스' 줄을 먼저 지우고, 바로가기 배너 자리에 뽑기 블록 + 새 '카드 · 패스' 줄 (성장 기금이 그 아래로 온다)
rep("        `<div class=\"sl\">카드 · 패스</div>` +\n", "")
L1 = line('<div class="sl">보급</div><div class="pk spk">')
rep(L1, "        `<div class=\"sl slx\"><span>보급</span><button class=\"gci\" data-gci=\"1\" aria-label=\"뽑기 정보\">${CH_MIS_MAG0}</button></div>` + spBlocks() +   /* c1080: 상점에서 바로 뽑는다 */")
L2 = line('<div class="pk spk"><div class="pn2">스페셜 보급<small>')
rep(L2, "        `<div class=\"sl\">카드 · 패스</div>` +")
rep("if (d.goeq) { setMode('eqs'); return; }", "if (d.gci) { gcInfo(); return; } if (d.sp) { gcPull(d.sp); return; }   /* c1080 */")

# 뽑기 연출이 끝나면 — 상점에서 뽑았으면 상점 그대로 (보던 자리)
rep("x.remove(); gcBusy = false; { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } if (mode === 'eqs') eqSheet(got); };",
    "x.remove(); gcBusy = false; const sc = mode === 'shop' && sheet ? ((sheet.querySelector('.sh') || {}).scrollTop || 0) : 0; { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } if (mode === 'eqs') eqSheet(got); else if (mode === 'shop') shopSheet(sc); /* c1080 */ };")

# 상점을 다시 그려도 보던 자리 그대로
rep("    const shopSheet = () => { const S = shS(), day = S.day,", "    const shopSheet = (sc) => { const sc0 = sc !== undefined ? sc : (sheet && sheet.isConnected && sheet.querySelector('.shp') ? ((sheet.querySelector('.sh') || {}).scrollTop || 0) : 0);   /* c1080: 다시 그려도 보던 자리 그대로 */\n      const S = shS(), day = S.day,")
rep("CH_SV.gem -= p; CH_SV.enBuy.n++; shGot(shGive({ en: CH_SHOP_EN })); }); };", "CH_SV.gem -= p; CH_SV.enBuy.n++; shGot(shGive({ en: CH_SHOP_EN })); }); if (sc0 && sheet) { const q = sheet.querySelector('.sh'); if (q) q.scrollTop = sc0; } };")
rep("const c = sheet && sheet.querySelectorAll('.sg .sc')[i]; if (c) c.classList.add('pop');", "const gb = sheet && sheet.querySelector('[data-gbuy=\"' + i + '\"]'), c = gb && gb.closest('.sc'); if (c) c.classList.add('pop'); /* c1080: 산 묶음 칸이 튄다 */")

pathlib.Path('c1080_patch.py').write_text('C1080_R = ' + repr(R) + '\n')
print(len(R))
