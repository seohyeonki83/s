import pathlib
s = pathlib.Path('c615.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); R.append((a, b))
old = pathlib.Path('old_sub.txt').read_text().rstrip('\n')
new = r"""    if (CH_RUN) { const lost = !win;   /* c616: 지면 — 달성했던 서브 미션에 빨간 X가 찍히며 취소 */
      h += `<style>#rres .smx{position:relative}#rres .smx .xx{position:absolute;left:-4px;top:-7px;font:900 30px system-ui;color:#ff3b3b;text-shadow:0 0 10px rgba(255,40,40,.8);opacity:0;transform:scale(2.4) rotate(-12deg);animation:smxin .35s ease-out forwards}#rres .smx .tt{position:relative}#rres .smx .tt::after{content:'';position:absolute;left:0;top:52%;height:2px;width:0;background:#ff5a5a;animation:smxln .3s ease-out var(--d,0s) forwards}#rres .smx .cn{margin-left:auto;font:900 11px system-ui;color:#ff6b6b;opacity:0;animation:smxop .3s ease-out forwards}@keyframes smxin{to{opacity:1;transform:scale(1) rotate(-12deg)}}@keyframes smxln{to{width:100%}}@keyframes smxop{to{opacity:1}}</style>`;
      h += `<div style="margin-top:12px;font:900 11px system-ui;color:#8fa0b8;letter-spacing:1px">서브 미션${win ? '' : ' · 실패해서 받지 못함'}</div>` + [0, 1].map((i) => { const dn = chMis[i].done, cx = lost && dn, dl = (0.7 + i * 0.45).toFixed(2) + 's';
        return `<div class="${cx ? 'smx' : ''}" style="display:flex;align-items:center;gap:8px;margin-top:5px;font:700 13px system-ui;color:${dn && !lost ? '#fff' : cx ? '#c7cdd6' : '#8a93a3'}"><span style="position:relative;width:20px;height:20px;border-radius:6px;border:2px solid ${dn ? '#5fd38f' : '#4a5668'};background:${dn ? '#2e9e5b' : 'transparent'};display:flex;align-items:center;justify-content:center;font-size:12px;flex:none">${dn ? '✓' : ''}${cx ? `<b class="xx" style="animation-delay:${dl}">✕</b>` : ''}</span><span class="tt" style="--d:${dl}">${chMisTxt(CH_DIF, i)}</span>${cx ? `<span class="cn" style="animation-delay:${dl}">취소</span>` : ''}</div>`; }).join(''); }"""
rep(old, new)
pathlib.Path('c616_patch.py').write_text('C616_R = ' + repr(R) + '\n')
print(len(R))
