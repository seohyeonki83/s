import pathlib, re
s = pathlib.Path('c1080.mjs').read_text()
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

# c1081: 상점 스페셜 · 한정 보급 = 화려한 배너
#   테두리를 도는 빛 · 숨 쉬는 후광 · 빛줄기 · 반짝이 · 뚜껑이 들썩이는 보급 상자에서 빛기둥과 무기 카드가 솟는다 · 신화 확정 게이지 · 10회 = 전설 확정 딱지
#   뽑을 때: 그 상자가 닫힌 채 나와 덜컹거리다 뚜껑이 열리고 → 화면이 번쩍 → 고리 · 반짝이가 터지며 카드. 전설 이상 카드는 빛난다
#   고침: 터질 때 화면 전체가 번쩍이지 않고 왼쪽 위 동그라미로 나오던 것 (#outg .fl = 스테이지 깃발 버튼 모양이 샜다 · 합성 연출도 같이)
from c1080_patch import C1080_R
OLD = [b for a, b in C1080_R if a == "@keyframes shpPop{"][0]; assert OLD.endswith("@keyframes shpPop{"); OLD = OLD[:-len("@keyframes shpPop{")]
Z = "rgba(255,255,255,0)"
NEW = (
 "#outg .shp .slx{display:flex;align-items:center;justify-content:space-between}#outg .shp .slx .gci{width:32px;height:32px;padding:0;border-radius:50%;border:2px solid #4a1d85;background:#f3eaff;display:flex;align-items:center;justify-content:center;font-size:16px;box-shadow:0 2px 6px rgba(0,0,0,.5)}#outg .shp .slx .gci svg path,#outg .shp .slx .gci svg circle{stroke:#4a1d85}"
 # 틀 — 후광 (::after) · 테두리를 도는 빛 (.gbd) · 속판 (.gin)
 "#outg .shp .gsp{position:relative;flex:none;border-radius:22px;padding:3px;isolation:isolate;--g:255,190,70}#outg .shp .gsp.lim{--g:226,130,255}"
 "#outg .shp .gsp::after{content:'';position:absolute;inset:0;z-index:-2;border-radius:22px;box-shadow:0 0 26px rgba(var(--g),.9);animation:spGlow 2.4s ease-in-out infinite;pointer-events:none}"
 "#outg .shp .gsp .gbd{position:absolute;inset:0;z-index:-1;border-radius:22px;overflow:hidden;transform:translateZ(0)}"
 "#outg .shp .gsp .gbd::before{content:'';position:absolute;left:50%;top:50%;width:170%;aspect-ratio:1;margin:-85% 0 0 -85%;background:conic-gradient(from 0deg,#ffb02e,#fff6cf 10%,#ffb02e 22%,#6a3d04 48%,#ffb02e 60%,#fff6cf 72%,#6a3d04);animation:gcspin 5s linear infinite}"
 "#outg .shp .gsp.lim .gbd::before{background:conic-gradient(from 0deg,#e07bff,#fdeaff 10%,#e07bff 22%,#3d1466 48%,#e07bff 60%,#fdeaff 72%,#3d1466)}"
 "#outg .shp .gsp .gin{position:relative;border-radius:19px;padding:10px 14px 15px;overflow:hidden;transform:translateZ(0);background:radial-gradient(120% 95% at 76% 40%,#a35c0c,#3a2006 50%,#160c03)}#outg .shp .gsp.lim .gin{background:radial-gradient(120% 95% at 76% 40%,#7a2ab3,#2b1147 50%,#12081f)}"
 "#outg .shp .gsp .gin::after{content:'';position:absolute;top:0;bottom:0;left:0;width:32%;background:linear-gradient(90deg," + Z + ",rgba(255,255,255,.14)," + Z + ");animation:spShine 4.2s ease-in-out infinite;pointer-events:none}"
 "#outg .shp .gsp .ry2{position:absolute;right:-118px;top:-104px;width:420px;height:420px;background:repeating-conic-gradient(from 0deg,rgba(var(--g),.26) 0 9deg,rgba(var(--g),0) 9deg 22deg);-webkit-mask:radial-gradient(circle,#000 6%,transparent 62%);mask:radial-gradient(circle,#000 6%,transparent 62%);animation:gcspin 16s linear infinite;pointer-events:none}"
 "#outg .shp .gsp .gtw{position:absolute;width:var(--s,10px);height:var(--s,10px);background:#fff;clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%);animation:spTw 2.2s ease-in-out infinite backwards;pointer-events:none}"
 # 위쪽 — 글 (왼쪽) · 상자와 카드 (오른쪽)
 "#outg .shp .gsp .ghr{position:relative;display:flex;align-items:center;gap:4px;height:158px}#outg .shp .gsp .ght{flex:1;min-width:0;display:flex;flex-direction:column;gap:9px}"
 "#outg .shp .gsp .gtt{align-self:flex-start;font:900 min(27px,7.2vw) system-ui;letter-spacing:-.5px;white-space:nowrap;background:linear-gradient(#fffbe6,#ffd34d 55%,#ff9a1f);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 2px 0 rgba(0,0,0,.65)) drop-shadow(0 0 10px rgba(var(--g),.5))}#outg .shp .gsp.lim .gtt{background-image:linear-gradient(#fff,#f3c2ff 55%,#c85cff)}"
 "#outg .shp .gsp .gst{font:800 13px system-ui;color:rgba(255,255,255,.8)}"
 "#outg .shp .gsp .gtg{display:inline-flex;align-items:stretch;align-self:flex-start;border-radius:999px;overflow:hidden;font:900 12px system-ui;box-shadow:0 2px 0 rgba(0,0,0,.4)}#outg .shp .gsp .gtg b{padding:4px 9px;background:linear-gradient(#ff6a8a,#e0245a);color:#fff}#outg .shp .gsp .gtg em{padding:4px 10px 4px 8px;background:rgba(0,0,0,.6);color:#ffd34d;font-style:normal;font-variant-numeric:tabular-nums}"
 "#outg .shp .gsp .gpg{display:flex;flex-direction:column;gap:5px;max-width:150px}#outg .shp .gsp .gpl{display:flex;justify-content:space-between;align-items:baseline;font:800 12px system-ui;color:#f3d9a0}#outg .shp .gsp .gpl b{font:900 13px system-ui;color:#fff}"
 "#outg .shp .gsp .gpb{height:11px;border-radius:6px;background:rgba(0,0,0,.6);border:1.5px solid rgba(255,255,255,.2);overflow:hidden}#outg .shp .gsp .gpb i{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#ffb35c,#ff4d6a);box-shadow:0 0 8px #ff4d6a}"
 "#outg .shp .gsp .gar{position:relative;flex:none;width:156px;height:158px}"
 "#outg .shp .gsp .gbm{position:absolute;left:50%;bottom:54px;width:170px;height:104px;margin-left:-85px;background:conic-gradient(from -32deg at 50% 100%,rgba(var(--g),0) 0deg,rgba(var(--g),.62) 10deg,rgba(var(--g),.62) 54deg,rgba(var(--g),0) 64deg);-webkit-mask:radial-gradient(circle at 50% 100%,#000 22%,transparent 80%);mask:radial-gradient(circle at 50% 100%,#000 22%,transparent 80%);animation:spBeam 1.7s ease-in-out infinite alternate;pointer-events:none}"
 "#outg .shp .gsp .gch{position:absolute;left:50%;bottom:-2px;margin-left:-58px;display:block;transform-origin:50% 92%;animation:spJig 3.4s ease-in-out infinite}#outg .shp .gsp .gch svg{display:block}"
 "#outg .chs .lid{transform-box:fill-box;transform-origin:50% 100%}#outg .chs .lgt{transform-box:fill-box;transform-origin:50% 50%}#outg .shp .gsp .chs .lid{animation:spLid 3.4s ease-in-out infinite}#outg .shp .gsp .chs .lgt{animation:spLgt 1.7s ease-in-out infinite alternate}"
 "#outg .shp .gsp .gmt{position:absolute;bottom:50px;width:var(--s,5px);height:var(--s,5px);border-radius:50%;background:#fff;box-shadow:0 0 6px 2px rgba(var(--g),.95);animation:spRise 2.6s linear infinite backwards;pointer-events:none}"
 "#outg .shp .gsp .gcd{position:absolute;animation:spFloat 2.3s ease-in-out infinite;filter:drop-shadow(0 0 9px rgba(var(--g),.95))}#outg .shp .gsp .gcd img{display:block;border-radius:12px}"
 "#outg .shp .gsp .gar .c1{left:0;top:16px;animation-delay:-.5s}#outg .shp .gsp .gar .c1 img{transform:rotate(-13deg)}#outg .shp .gsp .gar .c0{left:48px;top:0;z-index:1;animation-delay:-1.2s}#outg .shp .gsp .gar .c2{right:0;top:16px;animation-delay:-1.8s}#outg .shp .gsp .gar .c2 img{transform:rotate(13deg)}"
 "#outg .shp .gsp.lim .gar .c1{left:8px;top:0}#outg .shp .gsp.lim .gar .c1 img{transform:rotate(-9deg)}#outg .shp .gsp.lim .gar .c2{right:8px;top:0}#outg .shp .gsp.lim .gar .c2 img{transform:rotate(9deg)}"
 # 버튼
 "#outg .shp .gsb{position:relative;display:flex;gap:10px;margin-top:14px}#outg .shp .spb{position:relative;flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;padding:12px 0 11px;border:0;border-radius:15px;background:linear-gradient(#ffeaa0,#ffbe3a 48%,#f08c12);box-shadow:inset 0 2px 0 rgba(255,255,255,.65),0 5px 0 #8a4a06,0 9px 14px rgba(0,0,0,.45);color:#2b1400;font:900 19px system-ui}"
 "#outg .shp .spb.x10{flex:1.5;animation:spBtn 1.7s ease-in-out infinite}#outg .shp .spb small{display:flex;align-items:center;gap:3px;font:900 14px system-ui}#outg .shp .spb .shn{position:absolute;inset:0;border-radius:15px;overflow:hidden;pointer-events:none}#outg .shp .spb .shn::after{content:'';position:absolute;top:0;bottom:0;left:0;width:30%;background:linear-gradient(90deg," + Z + ",rgba(255,255,255,.6)," + Z + ");animation:spShine 2.8s ease-in-out infinite}"
 "#outg .shp .spb .bdg{position:absolute;right:-5px;top:-11px;z-index:1;padding:3px 9px;border-radius:999px;background:linear-gradient(#ff6a8a,#e0245a);color:#fff;font:900 11px system-ui;font-style:normal;box-shadow:0 2px 0 rgba(0,0,0,.45);animation:spBdg 1.4s ease-in-out infinite}"
 "#outg .shp .spb:disabled{filter:grayscale(1);opacity:.55;animation:none}#outg .shp .spb:disabled .bdg{animation:none}#outg .shp .spb:disabled .shn::after{display:none}"
 "#outg .shp .gsp.lim .spb{background:linear-gradient(#fcd8ff,#d684ff 48%,#a24ae0);box-shadow:inset 0 2px 0 rgba(255,255,255,.65),0 5px 0 #4a1d85,0 9px 14px rgba(0,0,0,.45);color:#240a3d}"
 "@keyframes spShine{0%{transform:translateX(-160%) skewX(-18deg)}60%,100%{transform:translateX(460%) skewX(-18deg)}}@keyframes spTw{0%,100%{transform:scale(.1) rotate(0);opacity:0}50%{transform:scale(1) rotate(45deg);opacity:1}}@keyframes spFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}@keyframes spBdg{0%,100%{transform:rotate(5deg) scale(1)}50%{transform:rotate(5deg) scale(1.12)}}@keyframes spGlow{0%,100%{opacity:.35}50%{opacity:1}}"
 "@keyframes spBeam{from{opacity:.55}to{opacity:1}}@keyframes spLgt{from{opacity:.7;transform:scale(.92)}to{opacity:1;transform:scale(1.12)}}@keyframes spBtn{0%,100%{transform:scale(1)}50%{transform:scale(1.03)}}"
 "@keyframes spJig{0%,74%,100%{transform:rotate(0)}78%{transform:rotate(-5deg) scale(1.04)}82%{transform:rotate(5deg) scale(1.04)}86%{transform:rotate(-4deg) scale(1.03)}90%{transform:rotate(3deg)}95%{transform:rotate(-1deg)}}@keyframes spLid{0%,74%,100%{transform:translateY(0)}80%{transform:translateY(-5px)}86%{transform:translateY(1px)}91%{transform:translateY(-3px)}96%{transform:translateY(0)}}"
 "@keyframes spRise{0%{transform:translate(0,0) scale(.4);opacity:0}15%{opacity:1}100%{transform:translate(var(--dx,0),-98px) scale(1.1);opacity:0}}"
 # 뽑는 연출 — 상자 · 빛줄기 · 터지는 고리와 반짝이 · 전설 이상 카드는 빛난다
 "#outg .gcx .cap.chs2{width:auto;height:auto;border:0;border-radius:0;background:none}#outg .gcx .cap.chs2 svg{display:block}"
 "#outg .gcx .ry0{position:absolute;left:50%;top:50%;width:640px;height:640px;margin:-320px 0 0 -320px;background:repeating-conic-gradient(from 0deg,rgba(var(--g),.3) 0 9deg,rgba(var(--g),0) 9deg 22deg);-webkit-mask:radial-gradient(circle,#000 8%,transparent 62%);mask:radial-gradient(circle,#000 8%,transparent 62%);animation:gcspin 9s linear infinite;pointer-events:none}"
 "#outg .gcx .bst{position:absolute;left:50%;top:50%;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);pointer-events:none}#outg .gcx .rng{position:absolute;left:50%;top:50%;width:170px;height:170px;border-radius:50%;border:7px solid var(--c);box-shadow:0 0 34px var(--c),inset 0 0 20px var(--c);pointer-events:none}"
 "#outg .gcx .c5.hi{position:relative;overflow:hidden;animation:c5glow .9s ease-in-out infinite alternate}#outg .gcx .c5.hi::after{content:'';position:absolute;top:0;bottom:0;left:0;width:45%;background:linear-gradient(90deg," + Z + ",rgba(255,255,255,.38)," + Z + ");animation:spShine 2.2s ease-in-out infinite;pointer-events:none}@keyframes c5glow{from{box-shadow:0 0 10px color-mix(in srgb,var(--c) 55%,transparent)}to{box-shadow:0 0 28px var(--c),0 0 6px #fff}}")
rep(OLD, NEW)

# 고침: 번쩍임이 화면 전체를 덮게 (#outg .fl 의 58px 동그라미 모양을 지운다)
rep("#outg .gcx .fl{position:absolute;inset:0;background:var(--c);opacity:0;pointer-events:none}",
    "#outg .gcx .fl{position:absolute;inset:0;width:auto;height:auto;border:0;border-radius:0;box-shadow:none;display:block;background:var(--c);opacity:0;pointer-events:none}")

# 상자 그림 + 배너
L = line("const spBlocks = () => ['l', 's'].map((t) => {")
rep(L, r"""    let spChN = 0;
    const spChest = (th, w) => {   /* c1081: 보급 상자 — 뚜껑이 들려 틈으로 빛이 쏟아진다 (s 금 · l 보라에 금띠). .lid · .lgt 는 뽑을 때 움직인다 */
      const C = th === 'l' ? { b0: '#b565ff', b1: '#4a1a8a', t0: '#fff6c9', t1: '#ffcd45', t2: '#c27408', dk: '#2a0d4a', gl: '240,160,255', li: '#fbe0ff', gm: '#5fd0ff', gm2: '#e0f6ff' } : { b0: '#ffe88f', b1: '#f0a01c', t0: '#ffc24a', t1: '#e8860f', t2: '#a85406', dk: '#5a2c02', gl: '255,224,130', li: '#fff6c9', gm: '#ff4d6a', gm2: '#ffd0d8' }, id = 'ch' + th + (spChN++), B = `url(#${id}b)`, T = `url(#${id}t)`;
      const band = (y, h) => `<rect x="33" y="${y}" width="14" height="${h}" fill="${T}"/><rect x="93" y="${y}" width="14" height="${h}" fill="${T}"/><rect x="33" y="${y}" width="3" height="${h}" fill="#fff" opacity=".35"/><rect x="93" y="${y}" width="3" height="${h}" fill="#fff" opacity=".35"/>`;
      return `<svg class="chs" viewBox="0 0 140 124" width="${w}" height="${Math.round(w * 124 / 140)}" style="overflow:visible"><defs><linearGradient id="${id}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.b0}"/><stop offset="1" stop-color="${C.b1}"/></linearGradient><linearGradient id="${id}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.t0}"/><stop offset=".45" stop-color="${C.t1}"/><stop offset="1" stop-color="${C.t2}"/></linearGradient><radialGradient id="${id}g"><stop offset="0" stop-color="rgb(${C.gl})" stop-opacity=".95"/><stop offset=".45" stop-color="rgb(${C.gl})" stop-opacity=".35"/><stop offset="1" stop-color="rgb(${C.gl})" stop-opacity="0"/></radialGradient><radialGradient id="${id}l"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="${C.li}"/><stop offset="1" stop-color="rgb(${C.gl})" stop-opacity="0"/></radialGradient><radialGradient id="${id}m" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${C.gm2}"/><stop offset=".45" stop-color="${C.gm}"/><stop offset="1" stop-color="${C.dk}"/></radialGradient></defs>` +
        `<ellipse cx="70" cy="117" rx="54" ry="6" fill="#000" opacity=".4"/><ellipse cx="70" cy="54" rx="74" ry="48" fill="url(#${id}g)"/>` +
        `<g transform="translate(0 -8) rotate(-4 70 40)"><g class="lid"><path d="M20 52V34Q20 12 44 12H96Q120 12 120 34V52Z" fill="${B}" stroke="${C.dk}" stroke-width="2.5" stroke-linejoin="round"/>${band(13, 38)}<path d="M27 34Q28 21 42 19.5H58" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3" stroke-linecap="round"/><rect x="15" y="45" width="110" height="10" rx="5" fill="${T}" stroke="${C.dk}" stroke-width="2"/></g></g>` +
        `<ellipse class="lgt" cx="70" cy="56" rx="58" ry="14" fill="url(#${id}l)"/>` +
        `<rect x="20" y="62" width="100" height="50" rx="9" fill="${B}" stroke="${C.dk}" stroke-width="2.5"/>${band(63, 48)}<rect x="22" y="99" width="96" height="11" rx="5" fill="#000" opacity=".2"/><rect x="15" y="57" width="110" height="10" rx="5" fill="${T}" stroke="${C.dk}" stroke-width="2"/>` +
        [[40, 76], [40, 104], [100, 76], [100, 104]].map(([cx, cy]) => `<circle cx="${cx}" cy="${cy}" r="2.2" fill="${C.dk}"/>`).join('') +
        `<path d="M58 60H82V80Q82 88 70 91Q58 88 58 80Z" fill="${T}" stroke="${C.dk}" stroke-width="2" stroke-linejoin="round"/><path d="M70 65L77 74L70 84L63 74Z" fill="url(#${id}m)" stroke="${C.dk}" stroke-width="1.5" stroke-linejoin="round"/><path d="M66.5 72L70 67.5" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".9"/></svg>`; };
    const spBlocks = () => {   /* c1081: 스페셜 · 한정 보급 배너 — 상점에서 바로 뽑는다 */
      const lk = chLimK(), w = chLimWk(), pm = Math.min(CH_SP_PITY, CH_SV.spM || 0), sk = [1, 3, 5].map((i) => CH_WP_K[(w + i) % CH_WP_K.length]), gem = CH_SV.gem || 0;
      const tw = (A) => A.map(([x, y, d, z]) => `<i class="gtw" style="left:${x}%;top:${y}%;animation-delay:${d}s;--s:${z}px"></i>`).join('');
      const mt = (A) => A.map(([x, d, dx, z]) => `<i class="gmt" style="left:${x}px;animation-delay:${d}s;--dx:${dx}px;--s:${z}px"></i>`).join('');
      const art = (th, cards) => `<div class="gar"><i class="gbm"></i><span class="gch">${spChest(th, 116)}</span>${mt([[58, 0, -14, 5], [78, 0.7, 6, 4], [96, 1.3, 16, 6], [68, 1.9, -4, 4], [88, 2.3, 10, 5]])}${cards}</div>`;
      const btn = (t) => `<div class="gsb">${[1, 10].map((n) => `<button class="spb${n === 10 ? ' x10' : ''}" data-sp="${t}${n}" ${gem < CH_SP_COST[n] ? 'disabled data-why="보석이 부족합니다"' : ''}><i class="shn"></i>${n === 10 ? '<i class="bdg">전설 확정</i>' : ''}<span>${n}회</span><small>${CH_GEM_I(15)}${CH_SP_COST[n]}</small></button>`).join('')}</div>`;
      return `<div class="gsp lim"><i class="gbd"></i><div class="gin"><div class="ry2"></div>${tw([[55, 5, 0, 13], [94, 12, 0.6, 10], [50, 44, 1.1, 9], [96, 50, 0.3, 12], [75, 1, 1.6, 9], [5, 9, 0.9, 8], [39, 27, 1.9, 7], [63, 31, 1.3, 8], [87, 33, 0.5, 7]])}<div class="ghr"><div class="ght"><span class="gtg"><b>한정</b><em class="ltm" data-lt="1">${chHMS(chLimLeft())}</em></span><div class="gtt">한정 보급</div><div class="gst">이번 주 2종만 등장</div></div>${art('l', `<span class="gcd c1">${chWpImg(lk[0], 3, 64)}</span><span class="gcd c2">${chWpImg(lk[1], 3, 64)}</span>`)}</div>${btn('l')}</div></div>` +
        `<div class="gsp"><i class="gbd"></i><div class="gin"><div class="ry2"></div>${tw([[57, 4, 0.4, 12], [95, 18, 1, 10], [51, 42, 0, 9], [96, 54, 1.4, 11], [77, 0, 0.7, 9], [4, 12, 1.7, 8], [38, 58, 0.2, 7], [64, 30, 1.2, 8], [86, 36, 1.9, 7]])}<div class="ghr"><div class="ght"><div class="gtt">스페셜 보급</div><div class="gpg"><div class="gpl"><span>신화 확정</span><b>${pm}/${CH_SP_PITY}</b></div><div class="gpb"><i style="width:${(pm / CH_SP_PITY * 100).toFixed(1)}%"></i></div></div></div>${art('s', `<span class="gcd c1">${chWpImg(sk[0], 2, 52)}</span><span class="gcd c0">${chWpImg(sk[1], 3, 60)}</span><span class="gcd c2">${chWpImg(sk[2], 2, 52)}</span>`)}</div>${btn('s')}</div></div>`; };""")

# 뽑는 연출 — 스페셜 · 한정은 캡슐 대신 보급 상자
rep("""<div class="ry"></div><div class="cap"><i></i></div><div class="fl"></div><div class="rv"><div class="g5""", """<div class="ry"></div>${sp ? `<div class="cap chs2">${spChest(lim ? 'l' : 's', 210)}</div>` : '<div class="cap"><i></i></div>'}<div class="fl"></div><div class="rv"><div class="g5""")
rep("""got.map(([k, g], i) => `<div class="c5" style="--c:${CH_GR[g].col}">""", """got.map(([k, g], i) => `<div class="c5${g >= 2 ? ' hi' : ''}" style="--c:${CH_GR[g].col}">""")
A = "const sh = an(cap, [{ transform: 'rotate(0)', filter: 'drop-shadow(0 0 6px #fff)' }"
rep(A, """let ry0 = null;
      if (sp) {   /* c1081: 상자 — 뒤에서 빛줄기가 돌고 · 반짝이가 빨려 들고 · 닫혀 있던 뚜껑이 끝에 들썩 열리며 빛이 터진다 */
        x.style.setProperty('--g', lim ? '226,130,255' : '255,190,70');
        ry0 = document.createElement('div'); ry0.className = 'ry0'; x.insertBefore(ry0, cap); an(ry0, [{ opacity: 0 }, { opacity: 1 }], { duration: 500, easing: 'ease-out', fill: 'both' });
        const lid = cap.querySelector('.lid'), lgt = cap.querySelector('.lgt');
        an(lid, [{ transform: 'translateY(8px)' }, { transform: 'translateY(8px)', offset: 0.68 }, { transform: 'translateY(-10px) rotate(-7deg)' }], { duration: 900, delay: 260, easing: 'ease-in', fill: 'both' });
        an(lgt, [{ opacity: 0.1, transform: 'scale(0.7)' }, { opacity: 0.45, transform: 'scale(0.8)', offset: 0.68 }, { opacity: 1, transform: 'scale(1.7)' }], { duration: 900, delay: 260, easing: 'ease-in', fill: 'both' });
        for (let i = 0; i < 12; i++) { const q = document.createElement('i'); q.className = 'bst'; const a = Math.PI * 2 * i / 12 + Math.random() * 0.4, d = 150 + Math.random() * 60, z = 9 + Math.random() * 9; q.style.cssText = `width:${z}px;height:${z}px;background:#fff`; x.appendChild(q);
          const Q = an(q, [{ transform: `translate(calc(-50% + ${Math.cos(a) * d}px),calc(-50% + ${Math.sin(a) * d}px)) scale(1) rotate(0deg)`, opacity: 0 }, { opacity: 1, offset: 0.3 }, { transform: 'translate(-50%,-50%) scale(0.2) rotate(240deg)', opacity: 0.9 }], { duration: 460, delay: 260 + i * 36, easing: 'ease-in', fill: 'both' }); if (Q) Q.onfinish = () => q.remove(); else q.remove(); } }
      """ + A)
rep("""const reveal = () => { cap.style.display = 'none'; an(fl, [{ opacity: 0 }, { opacity: 0.95, offset: 0.25 }, { opacity: 0 }], { duration: 420, easing: 'ease-out' }); ry.style.display = 'block'; rv.style.display = 'flex';""",
    """const reveal = () => { cap.style.display = 'none'; an(fl, [{ opacity: 0 }, { opacity: best ? 0.95 : 0.6 /* c1081: 이제 화면 전체가 번쩍인다 — 일반만 나온 판은 살살 */, offset: 0.25 }, { opacity: 0 }], { duration: 420, easing: 'ease-out' }); ry.style.display = 'block'; rv.style.display = 'flex';
        if (sp) {   /* c1081: 상자가 터진다 — 고리 (신화 이상은 두 겹) + 사방으로 튀는 반짝이 */
          if (ry0) ry0.remove();
          for (let j = 0; j < (best >= 3 ? 2 : 1); j++) { const rg = document.createElement('i'); rg.className = 'rng'; x.appendChild(rg); const B = an(rg, [{ transform: 'translate(-50%,-50%) scale(0.2)', opacity: 0.95 }, { transform: 'translate(-50%,-50%) scale(3.6)', opacity: 0 }], { duration: 800, delay: j * 200, easing: 'ease-out', fill: 'both' }); if (B) B.onfinish = () => rg.remove(); else rg.remove(); }
          const NB = best >= 3 ? 34 : 22;
          for (let i = 0; i < NB; i++) { const q = document.createElement('i'); q.className = 'bst'; const a = Math.PI * 2 * i / NB + Math.random() * 0.3, d = 110 + Math.random() * 130, z = 9 + Math.random() * 12; q.style.cssText = `width:${z}px;height:${z}px;background:${i % 3 ? G.col : '#fff'}`; x.appendChild(q);
            const Q = an(q, [{ transform: 'translate(-50%,-50%) scale(0.2)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(a) * d}px),calc(-50% + ${Math.sin(a) * d}px)) scale(1) rotate(180deg)`, opacity: 1, offset: 0.55 }, { transform: `translate(calc(-50% + ${Math.cos(a) * d * 1.25}px),calc(-50% + ${Math.sin(a) * d * 1.25 + 36}px)) scale(0) rotate(320deg)`, opacity: 0 }], { duration: 1300 + Math.random() * 700, easing: 'cubic-bezier(.1,.7,.3,1)', fill: 'forwards' }); if (Q) Q.onfinish = () => q.remove(); else q.remove(); } }""")

pathlib.Path('c1081_patch.py').write_text('C1081_R = ' + repr(R) + '\n')
print(len(R))
