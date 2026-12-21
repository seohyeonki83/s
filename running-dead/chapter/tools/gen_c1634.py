import pathlib
s = pathlib.Path('c1633.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("else if (CH_BR && chFirstClr) chAnimKey = 'rd-anim:b:' + CH_BR.k + ':' + CH_DIF + ':' + (a.sub > fl0.sub ? 's' : '')",
    "else if (CH_BR && (chFirstClr || a.sub > fl0.sub /* c1634: 이미 깬 칸에서 서브 미션만 새로 깨도 연출 */)) chAnimKey = 'rd-anim:b:' + CH_BR.k + ':' + CH_DIF + ':' + (chFirstClr ? '' : 'r') + (a.sub > fl0.sub ? 's' : '')")
rep("sub: (p[4] || '').includes('s'), got:", "sub: (p[4] || '').includes('s'), r: (p[4] || '').includes('r') /* c1634 */, got:")
rep("brs: !!(anim && anim.b && anim.sub),", "brs: !!(anim && anim.b && anim.sub), brr: !!(anim && anim.b && anim.r) /* c1634: 다시 깬 칸 — 클리어 표시는 그대로 */,")
rep("const cleared = (k) => k !== pre.hide && !!CH_SV.clr[k];", "const cleared = (k) => (pre.brr || k !== pre.hide) && !!CH_SV.clr[k];")
rep("chSave.hold = 1; delete CH_SV.clr[hk];", "chSave.hold = 1; if (!pre.brr) delete CH_SV.clr[hk];")
rep("pre.brs = pre.brg = false;   /* c1497 */", "pre.brs = pre.brg = pre.brr = false;   /* c1497 */")
rep("if (cb) {\n        const [cx, cy] = ctr(cb), st = document.createElement('div');",
    "if (cb && anim.r) { const gm = cb.querySelector('.gm'); if (gm) { const [gx, gy] = ctr(gm), st = document.createElement('div'); st.className = 'stamp'; st.innerHTML = CH_DIA(true, 90); st.style.width = st.style.height = '90px'; st.style.left = gx + 'px'; st.style.top = gy + 'px'; inn.appendChild(st); st.animate([{ transform: 'translate(-50%,-50%) scale(3) rotate(-18deg)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(0.9) rotate(4deg)', opacity: 1, offset: 0.7 }, { transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }], { duration: 420, easing: 'cubic-bezier(.5,0,.8,.4)', fill: 'forwards' }); await wait(400); for (let k = 0; k < 2; k++) { const r = document.createElement('div'); r.className = 'ring'; r.style.left = gx + 'px'; r.style.top = gy + 'px'; inn.appendChild(r); r.animate([{ width: '20px', height: '20px', opacity: 1 }, { width: (160 + k * 100) + 'px', height: (160 + k * 100) + 'px', opacity: 0 }], { duration: 650 + k * 250, easing: 'ease-out', fill: 'forwards' }); setTimeout(() => r.remove(), 1000); } if (navigator.vibrate) try { navigator.vibrate(40); } catch (e) {} st.animate([{ opacity: 1, transform: 'translate(-50%,-50%) scale(1)' }, { opacity: 0, transform: 'translate(-50%,-50%) scale(0.2)' }], { duration: 380, delay: 500, easing: 'ease-in', fill: 'forwards' }); setTimeout(() => st.remove(), 950); } fw = (fly && fly(cb, anim)) || 0; await wait(Math.max(1200, fw)); }   /* c1634: 다시 깬 칸 — 도장 없이 서브 미션 마름모만 차고 보상이 날아간다 */\n      else if (cb) {\n        const [cx, cy] = ctr(cb), st = document.createElement('div');")
pathlib.Path('c1634_patch.py').write_text('C1634_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
