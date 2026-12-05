import pathlib, re
s = pathlib.Path('c1050.mjs').read_text()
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

# c1051: 뽑기 정보 돋보기 (확률 · 합성 장수) · 로딩 화면 = 목표 · 서브 미션 · 이야기 → [침투하기] 누르면 바로 시작 (확인 창 없음)

# ── 뽑기 버튼 오른쪽 위 돋보기
rep("`<div class=\"gcb\"><button class=\"pull\" data-pull=\"1\"", "`<div class=\"gcb\"><button class=\"gci\" data-gci=\"1\" aria-label=\"뽑기 정보\">${CH_MIS_MAG0}</button><button class=\"pull\" data-pull=\"1\"")
rep("(b) => { if (b.dataset.pull) { gcPull(); return; }", "(b) => { if (b.dataset.gci) { gcInfo(); return; } if (b.dataset.pull) { gcPull(); return; }")
rep("    const gcPull = () => {", r"""    const gcInfo = () => {   /* c1051: 뽑기 정보 — 확률표 · 합성에 필요한 장수 */
      const gr = (i) => `<b style="color:${CH_GR[i].col}">${CH_GR[i].nm}</b>`, pct = (v) => (v ? (+v.toFixed(2)) + '%' : '-'), N1 = [1]; for (let i = 0; i < 4; i++) N1.push(N1[i] * CH_MG[i]);
      const o = swPop(`<div class="t">뽑기 정보</div>` +
        `<div class="gh">뽑기 1번 · ${CH_GEM_I(15)}${CH_GC_COST}</div><div class="gl">무기 카드 ${CH_GC_N}장 + 강화제 1종 1~5개</div>` +
        `<div class="gh">카드 1장 등급 확률</div><table class="gt"><tr><th>등급</th><th>확률</th></tr>${CH_GR.map((g, i) => `<tr><td>${gr(i)}</td><td>${CH_GC_P[i] ? pct(CH_GC_P[i]) : '<small>합성으로만</small>'}</td></tr>`).join('')}</table>` +
        `<div class="gh">무기 종류</div><div class="gl">${CH_WP_K.length}종 중 하나 · 각 ${pct(100 / CH_WP_K.length)}</div><div class="gw">${CH_WP_K.map((k) => `<span>${chWpImg(k, 0, 34)}<small>${CH_ENH[k].wp}</small></span>`).join('')}</div>` +
        `<div class="gh">합성 (같은 무기 · 모이면 자동)</div><table class="gt"><tr><th>재료</th><th></th><th>결과</th><th>일반 카드로</th></tr>${[0, 1, 2, 3].map((i) => `<tr><td>${gr(i)} ${CH_MG[i]}장</td><td>→</td><td>${gr(i + 1)} 1장</td><td>${N1[i + 1]}장</td></tr>`).join('')}</table>` +
        `<div class="gh">강화제</div><div class="gl">6종 중 1종 · 각 ${pct(100 / 6)} · 1~5개 (각 20%)</div><div class="gw e">${CH_EU_TABS.map((k) => chEnhImg(k, 24)).join('')}</div>`);
      o.querySelector('.bx').classList.add('gi2'); };
    const gcPull = () => {""")

# ── 로딩 화면: 목표 · 서브 미션 · 이야기 순서
rep("d.innerHTML = (CH_STORY[k] ? '<div class=\"st\">' + CH_STORY[k] + '</div>' : '') + '<div class=\"lw\">인간 세계에 침투 중<i></i></div>';",
    "d.innerHTML = (k !== 't' && CH_STG >= 1 ? '<div class=\"gl\"><div class=\"k\">목표</div><div class=\"v\">' + (CH_STG === 2 ? '메인 기지 점령' : chBossI(CH_STG, CH_DIF)[0] + ' 물리치기') + '</div><div class=\"k\">서브 미션</div>' + [0, 1].map((i) => '<div class=\"m\">· ' + chMisTxt(CH_DIF, i) + '</div>').join('') + '</div>' : '') + (CH_STORY[k] ? '<div class=\"st\">' + CH_STORY[k] + '</div>' : '') + '<div class=\"lw\">인간 세계에 침투 중<i></i></div>';   /* c1051: 목표 · 서브 미션 → 이야기 */")
rep("#ldx .lw{height:52px;display:flex;align-items:center}", "#ldx .lw{height:52px;display:flex;align-items:center}#ldx .gl{width:min(320px,84vw);text-align:left;letter-spacing:0}#ldx .gl .k{font:900 12px system-ui,sans-serif;color:#ffd34d;letter-spacing:1px;margin-top:14px}#ldx .gl .k:first-child{margin-top:0}#ldx .gl .v{font:900 24px system-ui,sans-serif;color:#fff;margin-top:4px}#ldx .gl .m{font:800 15px/1.6 system-ui,sans-serif;color:#e8ecf2;margin-top:4px}#ldx .st{color:#a9a2b8!important;padding-top:18px;border-top:1px solid #2a2433}")
# 침투하기 → 확인 창은 바로 넘어간다 (보이지 않게)
rep("\n    });\n  }\n  // 발견 연출 (v216)", "\n    });\n    if (CH_RUN) { el.style.visibility = 'hidden'; dim.style.display = 'none'; okBtn.style.visibility = 'hidden'; okBtn.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true })); }   /* c1051: 목표 · 서브 미션은 로딩 화면에서 봤다 — [침투하기] 하나로 바로 시작 */\n  }\n  // 발견 연출 (v216)")

rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .gcb{position:relative}#outg .gcb .gci{position:absolute;z-index:3;right:10px;top:-5px;width:30px;height:30px;padding:0;border-radius:50%;border:2px solid #4a1d85;background:#f3eaff;display:flex;align-items:center;justify-content:center;font-size:16px;box-shadow:0 2px 6px rgba(0,0,0,.5)}#outg .gcb .gci svg path,#outg .gcb .gci svg circle{stroke:#4a1d85}" +
  "#outg .swp .bx.gi2{max-height:82vh;overflow-y:auto}#outg .swp .bx>*{flex:none}#outg .swp .gh{font:900 13px system-ui;color:#ffd34d;margin:14px 0 6px;display:flex;align-items:center;gap:4px}#outg .swp .gl{font:800 14px/1.5 system-ui;color:#e8ecf2}" +
  "#outg .swp .gt{font:800 14px system-ui}#outg .swp .gt th{font:800 12px system-ui;padding:0 2px 6px}#outg .swp .gt td{padding:7px 2px}#outg .swp .gt td small{color:#8fa0b8;font:800 12px system-ui}" +
  "#outg .swp .gw{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin-top:8px}#outg .swp .gw span{display:flex;flex-direction:column;align-items:center;gap:3px}#outg .swp .gw small{font:800 10px/1.2 system-ui;color:#aab6c6;text-align:center;word-break:keep-all}#outg .swp .gw.e{display:flex;gap:8px}")

pathlib.Path('c1051_patch.py').write_text('C1051_R = ' + repr(R) + '\n')
print(len(R))
