import pathlib, re
s = pathlib.Path('c1022.mjs').read_text()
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

# ── c1023: 획득창 · 카드 설명 = '지금'만 (다음 없음) ──
rep("<div class=\"ds\">${itemDesc(kind)}<div class=\"up\">${lvText(kind)}</div></div>`;   /* c125 */",
    "<div class=\"ds\">${itemDesc(kind)}<div class=\"up\">${CHAPTER ? '지금: ' + statLine(kind, lv(kind)) : lvText(kind)}</div></div>`;   /* c1023: 획득창은 지금만 */   /* c125 */")
rep("const n = lv(k), now = chHas(k) ? lvText(k) : `지금: ${statLine(k, 0)}` + chEuTail(k);",
    "const n = lv(k), now = `지금: ${statLine(k, chHas(k) ? n : 0)}`;   /* c1023: 다음 없음 */")
# ── 장비 돋보기도 무기처럼 — 기본 수치(있으면) + 판 안 강화 처음 ~ 끝 단계 ──
rep("if (CHAPTER && !d.passive) { ov.innerHTML = chWpInfo(kind);", "if (CHAPTER) { ov.innerHTML = chWpInfo(kind);   /* c1023: 장비도 */")
rep("  function chWpFix(k) {                       // c1022:", "  function chWpFix(k) {                       // c1022:\n    if (ITEM[k].passive) return k === 'revive' ? [['쿨타임', '2분'], ['부활 체력', '가득']] : [];   // c1023: 장비 — 판 안에서 안 변하는 것")
rep("`<div style=\"margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)\"><div style=\"font:800 12px/1 var(--font);color:${col};margin-bottom:5px\">기본 수치</div>${fix}</div>` +",
    "(fix ? `<div style=\"margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)\"><div style=\"font:800 12px/1 var(--font);color:${col};margin-bottom:5px\">기본 수치</div>${fix}</div>` : '') +")
rep("(n) => `쿨타임 2분` + (n >= 1 ? ` · 좀비 ${n + 2}마리 · 무적 ${3 + 1.5 * (n - 1)}초` : '')",
    "(n) => n >= 1 ? `좀비 ${n + 2}마리 · 무적 ${3 + 1.5 * (n - 1)}초` : '혼자 부활 · 무적 없음'   /* c1023: 쿨타임 2분은 기본 수치 칸 */")

pathlib.Path('c1023_patch.py').write_text('C1023_R = ' + repr(R) + '\n')
print(len(R))
