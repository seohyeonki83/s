import pathlib
s = pathlib.Path('c1184.mjs').read_text()
a = "ov.style.paddingBottom = Math.max(24, H - top + 144 /* c1180: 확인 버튼과 여유 */) + 'px'; sub.style.marginBottom = 'auto';"
assert s.count(a) == 1
R = [(a, a + " const det = ov.querySelector('.det'), cards = ov.querySelector('.cards'); if (det) { det.style.marginTop = 'auto'; det.style.marginBottom = 'auto'; } if (cards) cards.style.marginTop = 'auto';   /* c1185: 설명은 남은 칸 가운데 · 카드는 늘 같은 자리 */")]
b = "    ov.querySelector('.ok').classList.remove('ready');"
assert s.count(b) == 1
R.append((b, b + "\n    if (CHAPTER) { bk.style.position = 'absolute'; bk.style.margin = '0'; bk.style.left = '50%'; bk.style.transform = 'translateX(-50%)'; const o = ov.getBoundingClientRect(), r = box.getBoundingClientRect(); bk.style.top = (r.bottom - o.top + 16) + 'px'; }   /* c1185: 뒤로 버튼은 카드 아래 고정 자리 (카드를 밀어 올리지 않게) */"))
pathlib.Path('c1185_patch.py').write_text('C1185_R = ' + repr(R) + '\n'); print('GEN_OK')
