import pathlib
s = pathlib.Path('c1178.mjs').read_text()
R = []
A = "    stage.appendChild(ov); if (CHAPTER) chFitNames(ov);"
L = s.split('\n'); idx = [i for i, l in enumerate(L) if l == A]; assert len(idx) == 2
for i in idx:
    k = 1
    while True:
        ctx = '\n'.join(L[i-k:i+1])
        if s.count(ctx) == 1: break
        k += 1
    R.append((ctx, '\n'.join(L[i-k:i]) + '\n' + A + ' if (CHAPTER) chPickLow(ov);   /* c1179 */'))
F = "  function chLevelUp() {"
assert s.count(F) == 1
R.append((F, """  function chPickLow(ov) {                     // c1179: 레벨업 카드를 확인 버튼 바로 위에 붙인다 (손가락 닿기 쉽게) — 설명은 카드 위
    const ok = ov.querySelector('.okBtn'), sub = ov.querySelector('.sub'); if (!ok || !sub) return;
    const H = ov.getBoundingClientRect().bottom, top = ok.getBoundingClientRect().top;
    ov.style.paddingBottom = Math.max(24, H - top + 14) + 'px'; sub.style.marginBottom = 'auto';
  }
""" + F))
pathlib.Path('c1179_patch.py').write_text('C1179_R = ' + repr(R) + '\n'); print('GEN_OK')
