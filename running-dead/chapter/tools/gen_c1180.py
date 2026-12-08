import pathlib
s = pathlib.Path('c1179.mjs').read_text()
a = "ov.style.paddingBottom = Math.max(24, H - top + 14) + 'px';"
assert s.count(a) == 1
R = [(a, "ov.style.paddingBottom = Math.max(24, H - top + 144 /* c1180: 확인 버튼과 여유 */) + 'px';")]
pathlib.Path('c1180_patch.py').write_text('C1180_R = ' + repr(R) + '\n'); print('GEN_OK')
