import pathlib
s = pathlib.Path('c1097.mjs').read_text()
A = "    for (const [k, el] of Object.entries(pBadges)) if (t[k]) el.querySelector('.pc').textContent = (CHAPTER && CH_BADGE[k] ? CH_BADGE[k] : t[k])();"
B = "    for (const [k, el] of Object.entries(aBadges)) el.querySelector('.pc').textContent = a[k]();"
assert s.count(A) == 1 and s.count(B) == 1
RD = ".replace(/(^x)?\\d+\\.\\d+/g, (m, x) => x ? m : String(Math.round(parseFloat(m))))"
R = [(A, "    for (const [k, el] of Object.entries(pBadges)) if (t[k]) el.querySelector('.pc').textContent = String((CHAPTER && CH_BADGE[k] ? CH_BADGE[k] : t[k])())" + RD + ";   /* c1098: 배지 숫자 반올림 (18.3333… → 18 · 배율 x1.5만 그대로) */"),
     (B, "    for (const [k, el] of Object.entries(aBadges)) el.querySelector('.pc').textContent = String(a[k]())" + RD + ";")]
pathlib.Path('c1098_patch.py').write_text('C1098_R = ' + repr(R) + '\n'); print('GEN_OK')
