import pathlib
s = pathlib.Path('c1114.mjs').read_text()
A = "if (!chDroneOn && deaths >= (CH_DIF === 'h' ? (CH_AL_AT[1] + CH_AL_AT[2]) / 2 : CH_DIF === 'n' ? CH_AL_AT[2] : (CH_AL_AT[2] + CH_AL_AT[3]) / 2) /* c983:"
assert s.count(A) == 1
R = [(A, "if (!chDroneOn && deaths >= Math.round(0.85 /* c1115: 드론 시작 15% 앞당김 — 어려움 감염 95 → 81 · 보통 160 → 136 · 쉬움 245 → 208 */ * (CH_DIF === 'h' ? (CH_AL_AT[1] + CH_AL_AT[2]) / 2 : CH_DIF === 'n' ? CH_AL_AT[2] : (CH_AL_AT[2] + CH_AL_AT[3]) / 2)) /* c983:")]
pathlib.Path('c1115_patch.py').write_text('C1115_R = ' + repr(R) + '\n'); print('GEN_OK')
