import pathlib
s = pathlib.Path('c1155.mjs').read_text()
a = "CH_DISP_T = [40, 32, 31, 30, 30];"
assert s.count(a) == 1
R = [(a, "CH_DISP_T = [40, 30 * 1.15, 30 * 1.15, 28 * 1.15, 28 * 1.15];   /* c1156: 실제 간격 경계 30 · 비상 30 · 팬데믹 28 · 그 뒤 28초 (아래에서 1.15로 나눈다) */")]
pathlib.Path('c1156_patch.py').write_text('C1156_R = ' + repr(R) + '\n'); print('GEN_OK')
