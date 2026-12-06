import pathlib
s = pathlib.Path('c1092.mjs').read_text()
A = "    if (CH_DIF === 'e') return; groups[0].push('soldier');"
assert s.count(A) == 1
R = [(A, "    if (CH_DIF !== 'h') return; /* c1093: 보통도 군인 +1 없음 (어려움만) */ groups[0].push('soldier');")]
pathlib.Path('c1093_patch.py').write_text('C1093_R = ' + repr(R) + '\n'); print('GEN_OK')
