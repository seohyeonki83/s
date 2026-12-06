import pathlib, re, json
s = pathlib.Path('c1088.mjs').read_text()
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
def after(anchor, new):
    L = line(anchor); rep(L + '\n', L + '\n' + new.strip('\n') + '\n')
def before(anchor, new):
    L = line(anchor); rep(L + '\n', new.strip('\n') + '\n' + L + '\n')

# ── 1. 각성 주사 아이콘 = 변이 주사와 같은 그림, 색만 주황 ──
MUT = '<rect x="9" y="2" width="6" height="2" rx="1" fill="#cfd6e3"/><rect x="11" y="4" width="2" height="3" fill="#cfd6e3"/><rect x="8" y="7" width="8" height="11" rx="1.5" fill="#e9edf5"/><rect x="9.5" y="10" width="5" height="7" rx="1" fill="#b05cff"/><rect x="11.3" y="18" width="1.4" height="4" fill="#9aa4b5"/>'
assert s.count("    mutate: '" + MUT + "',") == 1
L = line("    awaken: '<rect x=\"9\" y=\"2\" width=\"6\" height=\"2\" rx=\"1\" fill=\"#cfd6e3\"/>")
rep(L, "    awaken: '" + MUT.replace('#b05cff', '#ff8a1f') + "',   /* c1089: 변이 주사와 같은 그림 · 색만 주황 */")

# ── 2. 테이저 방전 문구 ──
sub("        { ds: '감전된 적이 주변 사람에게 피해를 줍니다.'", "감전된 적이 주변 사람에게 피해를 줍니다.", "감전된 대상이 주변 적에게 피해를 줍니다.")

# ── 3. 소탕 보상 팝업 — 강화제 가짓수 ──
sub("<li>강화제 6종을 골고루 나눠줍니다", "강화제 6종을", "강화제 ${CH_EU_TABS.length}종을")

# ── 4. 가스통의 제 건물 = 마트 (다른 강화제처럼) — 전체 양은 창고 · 편의점 · 도서관이 계속 고르게 맞춘다 ──
sub("  const CH_EB_LM = { hospital:", "conv: null, mart: null,", "conv: null, mart: () => 'gas' /* c1089: 마트 = 가스통 */,")

# ── 5. 특성 '시작 장비' ──
GEAR = [('book', '백과사전'), ('bag', '가방'), ('rage', '가속 바이러스'), ('crowbar', '단단한 주먹'), ('vest', '방탄복'), ('shoes', '운동화'), ('catalyst', '촉매제'), ('blood', '혈액팩'), ('revive', '줄기세포'), ('teeth', '틀니'), ('acid', '산성 폭발'), ('acidp', '산성 강도'), ('parasite', '분열세포'), ('linger', '잔류제')]
rows = []
for k, nm in GEAR:
    m = re.findall(r"^(?:    " + k + r": svgI\('|  IC\." + k + r" = svgI\(')(.*?)'\)", s, re.M)
    assert len(m) == 1, (k, len(m)); assert "'" not in m[0]
    rows.append("    ['%s', '%s', '%s']," % (k, nm, m[0]))
before("  const chWpnI = (k, px) => { let b = CH_WPN_SVG[k];", "  const CH_GEAR = [   // c1089: 레벨업 장비 14종 [키, 이름, 그림] — 로비(특성 '시작 장비')에서 쓰려고 앞에 한 벌 더 둔다\n" + "\n".join(rows) + "\n  ];")
sub("  const CH_TR_ON = ['start', 'str', 'amp', 'luck'];", "['start', 'str', 'amp', 'luck']", "['start', 'str', 'amp', 'luck', 'gear' /* c1089: 시작 장비 */]")
after("    { k: 'luck', ic: '🍀', nm: '행운', step: true,", "    { k: 'gear', ic: '🎒', nm: '시작 장비', step: true, fx: (L) => (Math.floor(L / 2) ? '장비 1개' : '없음') },   /* c1089 */")
after("      luck: { ds: '상자를 부술 때 추가 보상을 얻을 확률이 생깁니다.'", "      gear: { ds: '장비 하나를 가지고 시작합니다. 빼고 싶은 장비를 고르면 나머지 중 하나가 나옵니다.', v: (S) => (S ? `장비 1개 · 제외 ${S}개 (후보 ${CH_GEAR.length - S}종)` : '없음') },   /* c1089 */")
before("    const trSheet = (pop, stepUp, lvOpen, only) => {   /* c692 */", r'''
    const gearDe = (S) => { const X = chGearX();   /* c1089: 시작 장비 — 뺄 장비 고르기 (단계마다 하나) */
      return `<div class="de"><div><span>제외</span>${X.length}/${S}</div></div><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin-top:7px">` + CH_GEAR.map(([k, nm, sv]) => { const on = X.includes(k);
        return `<button data-gx="${k}" aria-label="${nm}" style="position:relative;aspect-ratio:1;min-width:0;padding:0;border-radius:9px;background:${on ? '#2a1418' : '#1e2530'};border:1.5px solid ${on ? '#ff5a6e' : '#2a3442'};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="24" height="24" style="display:block;opacity:${on ? 0.28 : 1}">${sv}</svg>${on ? '<svg viewBox="0 0 24 24" style="position:absolute;inset:3px;width:calc(100% - 6px);height:calc(100% - 6px)"><path d="M6 6l12 12M18 6L6 18" stroke="#ff5a6e" stroke-width="3" stroke-linecap="round"/></svg>' : ''}</button>`; }).join('') + `</div>`; };
''')
sub("      const de = D.k === 'wpn' ? `<div class=\"wi\">", "const de = D.k === 'wpn' ?", "const de = D.k === 'gear' ? gearDe(S) : D.k === 'wpn' ?")
sub("        (b) => { if (b.dataset.lv) { trSheet(null, false, true); return; }", "(b) => { if (b.dataset.lv) {",
    "(b) => { if (b.dataset.gx) { const k = b.dataset.gx, S = chTrStep('gear'), X = chGearX(), i = X.indexOf(k); if (i >= 0) X.splice(i, 1); else if (X.length < S) X.push(k); else { chTip(b, S ? '단계를 올리면 더 뺄 수 있습니다' : '1단계부터 고를 수 있습니다'); return; } CH_SV.gx = X; chSave(); trSheet(); return; }   /* c1089 */ if (b.dataset.lv) {")
after("  const chTrStep = (k) => Math.floor(chTrG(k) / 2);", "  const chGearX = () => (Array.isArray(CH_SV.gx) ? CH_SV.gx : []).filter((k, i, a) => CH_GEAR.some((q) => q[0] === k) && a.indexOf(k) === i).slice(0, chTrStep('gear'));   /* c1089: 시작 장비에서 뺀 것 (단계 수만큼) */")
before("  function chStartAllies() {   // c592:", r'''
  function chStartGear() {   // c1089: 시작 장비 — 뺀 것 말고 나머지 중 하나를 들고 시작
    if (!chTrStep('gear')) return; const X = chGearX(), P = CH_GEAR.map((q) => q[0]).filter((k) => !X.includes(k) && ITEM[k] && !chHas(k)); if (!P.length) return;
    chGain(P[Math.floor(Math.random() * P.length)]);
  }
''')
sub("if (CH_RUN) chStartAllies();   /* c592: 시작 동료 */", "if (CH_RUN) chStartAllies();", "if (CH_RUN) { chStartAllies(); chStartGear(); /* c1089 */ }")

pathlib.Path('c1089_patch.py').write_text('C1089_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
