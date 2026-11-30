import pathlib
s = pathlib.Path('c678.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def sub(anchor, x, y):
    L = line(anchor); assert L.count(x) == 1, (x[:80], L.count(x)); rep(L, L.replace(x, y))
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); return s[i:j]

# c679-1: 위 재화 줄 — 프레임 없이 지도 위에 떠 있는 알약 둘 (유전자 · 특성 포인트). 지도는 맨 위까지
sub('let h = `<div class="top"><div class="gp">${CH_GENE_I(20)}<span>${CH_SV.genes}</span></div>',
    '<div class="gp">${CH_GENE_I(20)}<span>${CH_SV.genes}</span></div>',
    '<div class="gp">${CH_GENE_I(20)}<span>${CH_SV.genes}</span></div><div class="gp tpw">${CH_TP_I(18)}<b class="tpn">${chTpLeft()}</b></div>')
# 지도 밀기 안내 없앰 · 탭 배지 = 빨간 점 (숫자는 위 재화 줄에만)
L = line('<div class="hint">← 지도를 밀어서 둘러보기 →</div><div class="pn"></div>')
N = L.replace('<div class="hint">← 지도를 밀어서 둘러보기 →</div>', '').replace('`<span class="bd2">${chTpLeft()}</span>`', '`<span class="bd2 dot"></span>`').replace('`<span class="bd2">${chEuCan()}</span>`', '`<span class="bd2 dot"></span>`')
assert N.count('bd2 dot') == 2; rep(L, N)
# 특성 창 — 포인트 줄 없앰
sub('openSheet(`<div class="hd"><div><div class="t2">특성</div></div><button class="x">✕</button></div><div class="ds"><span class="tpw">',
    '<div class="ds"><span class="tpw">${CH_TP_I(16)} 특성 포인트 <b class="tpn">${tp}</b></span> · 성장 게이지 1개 · 첫 클리어 5 · 서브 미션 쉬움 1 · 보통 2 · 어려움 3</div>', '')
# 스테이지 칸 — 이야기 글 없앰 · 클리어 조건 칸에 보스 이름 + 오른쪽 보스 그림 (보스 설명 없음)
sub('if (!n) return `<div class="hd"><div><div class="t1">튜토리얼</div>', '<div class="ds">${CH_STORY.t}</div>', '')
sub('let h = `<div class="hd"><div><div class="t1">스테이지 ${n} · <span class="df ${d}">', '<div class="ds">${CH_STORY[n]}</div>', '')
L1 = line('h += `<div class="cd"><div class="k">클리어 조건</div><div class="v">${chClrText(d, n)}</div></div>`;')
L2 = line('{ const BI = chBossI(n, d); if (n !== 2 || d === \'h\') h += `<div class="cd bs">')
rep(L1 + '\n' + L2, "      { const BI = chBossI(n, d), bo = n !== 2 || d === 'h';   /* c679: 클리어 조건 + 보스 이름 · 오른쪽에 보스 그림 */\n"
    "        h += `<div class=\"cd cl\"><div class=\"tx\"><div class=\"k\">클리어 조건</div><div class=\"v\">${chClrText(d, n)}</div>${bo ? `<div class=\"bn\">${BI[0]}</div>` : ''}</div>${bo ? `<img src=\"${BI[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[BI[2]] || CH_BOSS_IMG.tank}\" alt=\"\">` : ''}</div>`; }")
# 특성 포인트가 날아가는 곳 = 위 재화 줄
rep(cut("    const chTpFly = (sh) => {", "    const upSheet = (pop, unl) => {"), r'''    const chTpFly = (sh) => {   // c679: 게이지 끝 특성 아이콘이 위 재화 줄 '특성 포인트'로 날아가 박히고, 그때 숫자가 오른다
      const from = sh && sh.querySelector('.ug.pop .ge'), pill = ov.querySelector('.top .tpw'), num = pill && pill.querySelector('.tpn'); if (!from || !pill) return;
      const n1 = chTpLeft(); if (num) num.textContent = n1 - 1;
      const to = pill.querySelector('svg') || pill, a = from.getBoundingClientRect(), b = to.getBoundingClientRect(), f = document.createElement('div'); f.className = 'tpfly'; f.innerHTML = CH_TP_I(26);
      Object.assign(f.style, { position: 'fixed', left: a.left + a.width / 2 - 13 + 'px', top: a.top + a.height / 2 - 13 + 'px', zIndex: 3000, pointerEvents: 'none' }); document.body.appendChild(f); from.style.visibility = 'hidden';
      const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
      const an = f.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${dx * 0.45}px,${dy * 0.45 + 60}px) scale(1.8)`, opacity: 1, offset: 0.45 }, { transform: `translate(${dx}px,${dy}px) scale(0.7)`, opacity: 1 }], { duration: 620, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' });
      an.onfinish = () => { f.remove(); if (!pill.isConnected) return; if (num) num.textContent = chTpLeft(); pill.classList.remove('bump'); void pill.offsetWidth; pill.classList.add('bump'); };
    };
''')
CSS = r'''#outg .top{position:absolute;left:0;right:0;top:0;z-index:7;background:none;pointer-events:none}#outg .top>*{pointer-events:auto}#outg .top .ttl{pointer-events:none}
#outg .top .gp{background:rgba(10,14,20,.72);border-color:rgba(255,255,255,.16);box-shadow:0 2px 8px rgba(0,0,0,.4)}#outg .top .gp.tpw{color:#fff;gap:6px}#outg .top .tb{background:rgba(10,14,20,.72);border-color:rgba(255,255,255,.16)}
#outg .hint{display:none}
#outg .map{flex:1 1 0}
#outg .pn{flex:none;max-height:74%}
#outg .pn .sh{padding:12px 16px 12px}
#outg .pn .hd{margin-bottom:8px}#outg .pn .hd .t2{font-size:20px}
#outg .pn .cd{padding:8px 12px;margin-bottom:6px}#outg .pn .cd .k{margin-bottom:2px}#outg .pn .rw{padding:2px 0}
#outg .pn .cl{display:flex;align-items:center;gap:12px}#outg .pn .cl .tx{flex:1;min-width:0}#outg .pn .cl .bn{font-size:15px;font-weight:900;color:#ff8a80;margin-top:2px}#outg .pn .cl img{width:124px;height:70px;object-fit:cover;border-radius:10px;border:2px solid #3a2020;flex:none;display:block}
#outg .pn .go{position:static;margin-top:4px;padding:13px 0;box-shadow:0 4px 0 #8a4205}#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}
#outg .bd.full .sh{padding-top:calc(64px + env(safe-area-inset-top,0px))}
#outg .ugb .bd2.dot{min-width:0;width:14px;height:14px;padding:0;top:-4px;right:-3px;border:2px solid #0d1117}
'''
rep("#outg .bt .trb.bump .bd2{animation:tpbump .5s ease-out}\n", "#outg .bt .trb.bump .bd2{animation:tpbump .5s ease-out}\n" + CSS)
pathlib.Path('c679_patch.py').write_text('C679_R = ' + repr(R) + '\n')
print(len(R))
