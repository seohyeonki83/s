import pathlib
s = pathlib.Path('c700.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
# c701: '무기 강화' 카드를 누른 뒤 무기 목록에서 뒤로 가기 — 카드 고르기 전 화면으로 돌아간다
rep("  function chWupPick(ov) {                     // '무기 강화'를 골랐다 → 가진 무기가 다 뜬다 (끝까지 올린 것은 못 고른다)\n    ov.querySelector('.hd').textContent = '무기 강화';",
    "  function chWupPick(ov) {                     // '무기 강화'를 골랐다 → 가진 무기가 다 뜬다 (끝까지 올린 것은 못 고른다)\n"
    "    const box0 = ov.querySelector('.cards'), hd0 = ov.querySelector('.hd').textContent, sub0 = ov.querySelector('.sub').textContent, html0 = box0.innerHTML, wrap0 = box0.style.flexWrap, jc0 = box0.style.justifyContent;   // c701: 되돌아갈 화면\n"
    "    const bk = document.createElement('button'); bk.className = 'wback'; bk.textContent = '← 뒤로'; bk.style.cssText = 'display:block;margin:14px auto 0;padding:11px 26px;border:0;border-radius:12px;background:rgba(255,255,255,0.16);color:#fff;font:800 16px/1 var(--font);pointer-events:auto;touch-action:manipulation';\n"
    "    const back = (e) => { e.stopPropagation(); e.preventDefault(); if (ov.dataset.done) return; box0.innerHTML = html0; box0.style.flexWrap = wrap0; box0.style.justifyContent = jc0; ov.querySelector('.hd').textContent = hd0; ov.querySelector('.sub').textContent = sub0; delete ov.dataset.wup; const ok = ov.querySelector('.ok'); ok.style.removeProperty('display'); ok.classList.remove('ready'); bk.remove(); chFitNames(ov); };\n"
    "    bk.addEventListener('pointerdown', back); bk.addEventListener('click', (e) => { e.stopPropagation(); e.preventDefault(); }); box0.after(bk);\n"
    "    ov.querySelector('.hd').textContent = '무기 강화';")
pathlib.Path('c701_patch.py').write_text('C701_R = ' + repr(R) + '\n'); print(len(R))
