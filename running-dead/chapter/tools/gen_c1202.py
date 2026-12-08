import pathlib
s = pathlib.Path('c1201.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. CSS: 뽑기 화면 — 판 높이에 맞춰 줄어드는 크기 (--k)
a = "#outg .gc2 .gcb.g2 .pull.x5 .pt small{color:#ffe6f7}\n"
rep(a, a + pathlib.Path('c1202_css.txt').read_text())

# ── 2. 등급별 장수 줄: 지금 등급 칸에 표시 (.cur) — 자리가 모자라면 이 칸부터 숨긴다 (이름 옆에 같은 숫자가 이미 있다)
rep("<div class=\"wgl\">${a.map((n, i) => n ? `<span><em style=\"color:${CH_GR[i].col}\">",
    "<div class=\"wgl\">${a.map((n, i) => n ? `<span${i === gr ? ' class=\"cur\"' : ''}><em style=\"color:${CH_GR[i].col}\">")

# ── 3. 판 높이 → --k · 등급별 장수 줄을 한 줄에 맞추기 · 다 들어갔으면 판을 못 밀게 (.fix)
a = "    const eqSheet = (pop, popG) => {   /* c843 · c847: 무기 뽑기 — 위 = 보관함 (스크롤) · 맨 아래 = 뽑기 버튼 */\n"
rep(a,
    "    const gcK = (g) => {   /* c1202: 뽑기 판 높이 → --k (0 ~ 1). 카드 n장일 때 가장 작게 50n + 51px (k = 0) · 전과 같은 크기 86n + 61px (k = 1) */\n"
    "      const ls = g.querySelector('.gcs'); if (!ls) return; const n = ls.children.length, D = 36 * n + 10;\n"
    "      let k = Math.max(0, Math.min(1, (g.clientHeight - (50 * n + 51)) / D));\n"
    "      const fit = () => { g.style.setProperty('--k', k.toFixed(3));\n"
    "        for (const l of g.querySelectorAll('.wgl')) { l.classList.remove('c1', 'c2', 'c3', 'c4'); for (let i = 1; i <= 4 && l.scrollWidth > l.clientWidth; i++) l.classList.add('c' + i); }   /* 등급별 장수 줄은 늘 한 줄 — 넘치면 틈 줄이기 → 지금 등급 칸 숨기기 → 글자 1px 작게 → '/필요 장수' 숨기기 */\n"
    "        return ls.scrollHeight - ls.clientHeight; };\n"
    "      let over = fit(); for (let t = 0; t < 3 && over > 0 && k > 0; t++) { k = Math.max(0, k - (over + 1) / D); over = fit(); }   /* 그래도 넘치면 넘친 만큼 더 줄인다 */\n"
    "      const sh = g.parentElement, bd = sh && sh.parentElement; if (bd) bd.classList.toggle('fix', over <= 0 && sh.scrollHeight - sh.clientHeight <= 1); };   /* 다 들어갔을 때만 판을 못 밀게 — 아주 작은 화면에서 k = 0 으로도 넘치면 전처럼 목록을 민다 */\n"
    "    const gcRO = window.ResizeObserver ? new ResizeObserver((es) => { for (const e of es) gcK(e.target); }) : null;   /* 화면이 바뀌면 (돌리기 · 주소창) 다시 잰다 */\n"
    "    const eqSheet = (pop, popG) => {   /* c843 · c847: 무기 뽑기 — 위 = 보관함 · 맨 아래 = 뽑기 버튼 · c1202: 스크롤 없이 한 화면 (--k) */\n")
a = "eqSheet(k, i + 1); gcMergeFx(k, i + 1); }); } });\n    };\n"
rep(a, "eqSheet(k, i + 1); gcMergeFx(k, i + 1); }); } });\n"
       "      if (sheet) { const g = sheet.querySelector('.gc2'); if (g) { gcK(g); if (gcRO) { gcRO.disconnect(); gcRO.observe(g); } } }   /* c1202 */\n"
       "    };\n")

pathlib.Path('c1202_patch.py').write_text('C1202_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
