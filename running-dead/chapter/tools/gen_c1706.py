# c1706: 튜토리얼 뒤 첫 지도 — 보상 연출이 끝나면 갈래길 안내 창 (확인을 눌러야 손댈 수 있다)
import io
S = io.open('c1705.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("    const chrPop = (inner) => {", """    const brTipOn = () => { const B = chBrM(); return (B.ch || 1) === 1 && B.pk[1] === undefined; };   /* c1706: 아직 첫 갈래길을 안 골랐다 */
    const brTip = (then, ms = 0) => { const o = document.createElement('div'); o.className = 'swp brtip'; o.innerHTML = '<div class="bx" style="align-items:center;gap:10px"><b style="font:900 19px system-ui;color:#ffd34d;text-align:center">갈래길을 선택하세요</b><div style="font:700 15px/1.5 system-ui;color:#d9e1ec;text-align:center">길마다 보상이 다릅니다</div><button class="cl" style="min-width:140px;padding:12px 0;margin-top:4px">확인</button></div>';
      o.onclick = (e) => { e.stopPropagation(); if (o.style.opacity === '0' || !e.target.closest('.cl')) return; CH_SV.brTip = 1; chSave(); o.remove(); then(); }; o.style.opacity = '0'; ov.appendChild(o);   // 안 보이는 동안에도 손은 막는다
      setTimeout(() => { o.style.opacity = ''; const bx = o.querySelector('.bx'); if (bx.animate) bx.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'ease-out' }); }, ms); };   /* c1706: 바깥을 눌러도 안 닫힌다 — 확인만 */
    const chrPop = (inner) => {""")
rep("if (!anim) setTimeout(ltoPop, 600);", "if (!anim) { if (!CH_SV.brTip && !Object.keys(CH_SV.clr || {}).length && brTipOn()) brTip(() => setTimeout(ltoPop, 600)); /* c1706: 창이 뜨기 전에 껐다 켜도 */ else setTimeout(ltoPop, 600); }")
rep("setTimeout(ltoPop, 900);", "if (a0.t && brTipOn()) brTip(() => setTimeout(ltoPop, 600), 1000 /* '+수량' 글자까지 사라진 뒤 */); /* c1706 */ else setTimeout(ltoPop, 900);")
io.open('c1706_patch.py', 'w', encoding='utf-8').write('C1706_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
