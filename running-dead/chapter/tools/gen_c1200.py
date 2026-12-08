import pathlib
s = pathlib.Path('c1199.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def cut(a, b, start=0):
    i = s.index(a, start); j = s.index(b, i + len(a)); return s[i:j]

# ── 1. CSS: 특성 화면 — 줄은 하단 붙박이 (높이 고정) · 설명 상자는 남는 자리 · 판 전체는 안 밀린다
a = cut("/* c1198: 특성 = 따로 탭 — 밀지 않고 한 화면에 길게 */\n", "@media (max-height:720px){#outg .gs.trv .tr2 .ds2{")
assert a.count('\n') == 16 and a.endswith("border-radius:12px}\n"), (a.count('\n'), a[-60:])
rep(a, pathlib.Path('c1200_css.txt').read_text())
# 낮은 화면용 따로 규칙 (화면 높이 720 기준)은 없앤다 — 노치 · 홈 바 · 아래 탭을 빼고 실제로 남는 높이는 화면 높이로 알 수 없어서, 판 높이를 재는 --k 로 바꿈. 성장 화면 규칙은 그대로
a = cut("@media (max-height:720px){#outg .gs.trv .tr2 .ds2{", "#outg .gvh{margin-bottom:6px}")
assert a.endswith("#outg .gs.trv .tub{min-width:76px;height:32px;font-size:13.5px}\n"), a[-80:]
rep(a, "@media (max-height:720px){")

# ── 2. 시작 장비: 돋보기는 작게 · 아이콘 오른쪽 위 모서리에 겹침 → 한 줄에 7개 · 두 줄 (전에는 4개 · 네 줄)
#    칸마다 버튼은 하나 (아이콘 + 위로 7px · 오른쪽으로 5px 더 — 칸 사이 틈이 5px 이상이라 옆 칸 버튼과 안 겹친다) — 돋보기를 따로 버튼으로 두면 안드로이드 크롬의 손가락 보정이 옆 칸 돋보기로 잡아채는 자리가 생긴다. 어디를 눌렀는지(돋보기 자리 = 오른쪽 위)는 gsOpen 이 보고 data-z 에 적어 준다
a = cut("    const gearDe = (S) => { const X = chGearX();", "    const trSheet = (pop, stepUp, lvOpen, only) => {")
assert a.count('\n') == 3, a.count('\n')
rep(a, "    const gearDe = (S) => { const X = chGearX();   /* c1089: 시작 장비 — 뺄 장비 고르기 (단계마다 하나) · c1200: 돋보기는 작은 동그라미로 아이콘 오른쪽 위에 겹침 — 7개 × 2줄 */\n"
       "      return `<div class=\"de\"><div><span>제외</span>${X.length}/${S}</div></div><div class=\"gxg\">` + CH_GEAR.map(([k, nm, sv]) => { const on = X.includes(k);\n"
       "        return `<span class=\"gxc\"><button class=\"gxb${on ? ' on' : ''}\" data-gx=\"${k}\" aria-label=\"${nm}\"><span class=\"gxi\"><svg class=\"gi\" viewBox=\"0 0 24 24\">${sv}</svg>${on ? '<svg class=\"gxx\" viewBox=\"0 0 24 24\"><path d=\"M6 6l12 12M18 6L6 18\" stroke=\"#ff5a6e\" stroke-width=\"3\" stroke-linecap=\"round\"/></svg>' : ''}</span><i class=\"gxm\">${CH_MIS_MAG0}</i></button></span>`; }).join('') + `</div>`; };\n")
# 누른 곳이 돋보기 자리면 설명 창, 아니면 빼기
rep("(b) => { if (b.dataset.gi) { const q = CH_GEAR.find((g) => g[0] === b.dataset.gi); swPop(", "(b) => { if (b.dataset.gx && b.dataset.z === 'i') { const q = CH_GEAR.find((g) => g[0] === b.dataset.gx); swPop(   /* c1200: 돋보기 자리를 누름 */")

# ── 3. 설명 상자: 크기 맞추던 숨은 틀(.dsz)은 없앤다 (상자가 남는 자리를 다 쓰니 필요 없음) · 단계 돋보기는 글 옆에 띄워서 글이 그 아래로 끝까지 간다
rep("      gsOpen('t', `<div class=\"tr2\"><div class=\"ds2\"><div class=\"dsc\"><div class=\"tx\">${T.ds}</div>${de}</div><div class=\"dsz\" aria-hidden=\"true\"><div class=\"tx\">${CH_TR2.gear.ds}</div>${gearDe(chTrStep('gear'))}</div><button class=\"mg\" data-lv=\"1\">${CH_MIS_MAG0}</button></div><div class=\"tl\">${CH_TRD.map(row).join('')}</div>` +",
    "      gsOpen('t', `<div class=\"tr2\"><div class=\"ds2\"><button class=\"mg\" data-lv=\"1\" aria-label=\"단계별 효과\">${CH_MIS_MAG0}</button><div class=\"tx\">${T.ds}</div>${de}</div><div class=\"tl\">${CH_TRD.map(row).join('')}</div>` +   /* c1200 */")

# ── 4. 판 높이를 재서 --k (0 ~ 1)를 넣는다 — 줄 높이 40 ~ 56px · 글자 · 아이콘이 여기에 맞춰 커지고 작아진다. 화면이 바뀌면 (돌리기 · 주소창) 다시 잰다
a = cut("    const gsOpen = (w, html, fn) => {", "\n      if (sheet) sheet.querySelectorAll('.gs .tt[data-sel]')")
assert a.count('\n') == 1 and a.endswith("openSheet(`<div class=\"gs trv\">${html}</div>`, fn);"), a
rep(a, "    const trvK = (g) => { g.style.setProperty('--k', Math.max(0, Math.min(1, (g.clientHeight - 420) / 180)).toFixed(3));   /* c1200: 특성 판 높이 420px → 0 · 600px 이상 → 1 */\n      const sh = g.parentElement, bd = sh && sh.parentElement; if (bd) bd.classList.toggle('fix', sh.scrollHeight - sh.clientHeight <= 1); };   /* 내용이 판 안에 다 들어갔을 때만 판을 못 밀게 잠근다 — 혹시 어떤 기기에서 넘치면 (잘리는 것보다는) 전처럼 밀리게 둔다 */\n"
       "    const trvRO = window.ResizeObserver ? new ResizeObserver((es) => { for (const e of es) trvK(e.target); }) : null;\n"
       "    const gsOpen = (w, html, fn) => {   /* c1198: 특성만 (성장은 따로 탭) · c1200: 줄은 하단 붙박이 — 판은 안 밀린다 (.fix) */\n"
       "      openSheet(`<div class=\"gs trv\">${html}</div>`, fn);\n"
       "      if (sheet) { const g = sheet.querySelector('.gs.trv'); if (g) { trvK(g); if (trvRO) { trvRO.disconnect(); trvRO.observe(g); } }\n"
       "        sheet.querySelectorAll('.gs .gxb').forEach((q) => { q.onclick = (e) => { const C = (c) => { const r = q.querySelector(c).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, r.width / 2]; }, m = C('.gxm'), i = C('.gxi');\n"
       "          const dm = Math.hypot(e.clientX - m[0], e.clientY - m[1]), di = Math.hypot(e.clientX - i[0], e.clientY - i[1]); q.dataset.z = dm <= m[2] * 1.45 && dm < di ? 'i' : ''; }; }); }   /* c1200: 장비 칸 — 누른 곳이 돋보기 동그라미 근처 (반지름의 1.45배 안)이고 아이콘 가운데보다 돋보기 가운데에 더 가까우면 'i' (설명 창), 아니면 빼기. 아이콘 가운데 쪽은 화면이 작아도 늘 빼기다. 이 뒤에 판의 누름 처리가 이어서 받는다 */")

pathlib.Path('c1200_patch.py').write_text('C1200_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
