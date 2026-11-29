import pathlib
s = pathlib.Path('c645.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c646: 무기 해금 특성 창 — 무기 강화 단계 10칸을 별로 늘어놓고, 열린 칸은 노란 별 · 잠긴 칸은 자물쇠 (다음에 열리는 칸은 테두리로)
rep('<div class="dd">${CH_TR_DESC[D.k] || \'\'}</div>`',
    '<div class="dd">${CH_TR_DESC[D.k] || \'\'}</div>` + (D.k === \'wpn\' ? chWpnStars(L, mx) : \'\')')
rep("  let trSel = 'start';", """  const chWpnCap = (L) => 1 + Math.min(8, L) + (L >= 10 ? 1 : 0);
  const chWpnStars = (L, mx) => { const a = chWpnCap(L), b = mx ? a : chWpnCap(L + 1);   // c646: 무기 강화 단계 10칸 — 열린 칸 ★ · 다음 강화로 열리는 칸 테두리 · 나머지 자물쇠
    return '<div style="margin:10px 0 2px;font:800 12px system-ui;color:#9aa6b8">판 안에서 무기를 강화할 수 있는 단계 <b style="color:#ffd34d">' + a + ' / 10</b></div><div style="display:flex;gap:4px;flex-wrap:nowrap">' +
      Array.from({ length: 10 }, (_, i) => { const on = i < a, nx = !on && i < b; return '<div style="flex:1;min-width:0;aspect-ratio:1;max-width:30px;border-radius:7px;display:flex;align-items:center;justify-content:center;font:900 15px system-ui;' + (on ? 'background:#3a2f0a;border:2px solid #ffd34d;color:#ffd34d' : nx ? 'background:#1a1e26;border:2px dashed #ffd34d;color:#7a6a30' : 'background:#141820;border:2px solid #2c3442;color:#4a5568') + '">' + (on ? '★' : nx ? '★' : '🔒') + '</div>'; }).join('') + '</div>'; };
  let trSel = 'start';""")
pathlib.Path('c646_patch.py').write_text('C646_R = ' + repr(R) + '\n')
print(len(R))
