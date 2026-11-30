import pathlib
s = pathlib.Path('c674.mjs').read_text()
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

# ══ c675-1: 강화제 그림 — 안쪽 그림 없이 단색 육각. 색 = 현금 녹색 · 배터리 노랑 · 폭발 가루 짙은 회색 · 각성 가루 주황 · 변이 가루 보라 ══
subs("    cash:   { nm: '현금', wp: '현금', col: '#4d535d', hi: '#9aa1ad', hex: 0x9aa1ad,", [("col: '#4d535d', hi: '#9aa1ad', hex: 0x9aa1ad,", "col: '#3fbf6a', hi: '#a8ecc0', hex: 0x3fbf6a,   /* c675: 녹색 */")])
subs("    bomb:   { nm: '폭발 가루', wp: '자폭 스위치', col: '#cfd3d8', hi: '#ffffff', hex: 0xcfd3d8,", [("col: '#cfd3d8', hi: '#ffffff', hex: 0xcfd3d8,", "col: '#4a4f58', hi: '#8a919d', hex: 0x8a919d,   /* c675: 짙은 회색 */")])
sub("function chEnhDraw(g, k, S) {                // 강화제 한 알", "색과 안쪽 그림만 다르다", "색만 다르다 (c675: 안쪽 그림 없음 · 단색)")
rep("    g.save(); hex(R * 0.86); g.clip(); g.fillStyle = 'rgba(255, 255, 255, 0.26)'; g.fillRect(0, 0, S, c * 0.7); g.fillStyle = 'rgba(0, 0, 0, 0.2)'; g.fillRect(0, c * 1.44, S, S); g.restore();\n"
    "    hex(R * 0.8); g.lineWidth = S * 0.028; g.strokeStyle = E.hi; g.stroke();\n"
    "    chEnhPic(g, k, c, c, S * 0.235);\n",
    "    hex(R * 0.83); g.lineWidth = S * 0.035; g.strokeStyle = E.hi; g.stroke();   /* 가장자리 한 줄 — 짙은 회색도 어두운 바닥 · 어두운 창에서 보이게 (안쪽은 단색) */\n")
# ══ c675-2: 강화제 탭 — '보유' 글자 없앰 · 보유량 줄과 무기 탭 줄을 같은 칸에 맞춘다 ══
sub("#outg .ehh{display:flex;align-items:center;gap:12px;margin:2px 0 10px}", "#outg .ehw::before{content:'보유';flex:none;align-self:center;font:800 11px system-ui;color:#8fa0b8;margin-right:1px}", "")
sub("`<div class=\"ehh\"><div class=\"ic\">${chWpnI(ehSel, 36)}</div>", "<b>${have(ehSel)}</b>개 보유</span>", "<b>${have(ehSel)}</b>개</span>")
pathlib.Path('c675_patch.py').write_text('C675_R = ' + repr(R) + '\n')
print(len(R))
