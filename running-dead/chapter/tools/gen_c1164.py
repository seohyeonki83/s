import pathlib
s = pathlib.Path('c1163.mjs').read_text()
a = "* (CHAPTER && k === 'mutate' ? 40 / 35 : 1)   /* c485: 한 발 40초 */)"
assert s.count(a) == 1
R = [(a, "* (CHAPTER && k === 'mutate' ? 40 / 35 : 1)   /* c485: 한 발 40초 */ * (CHAPTER && (k === 'cash' || k === 'gas') ? 0.88 : 1) /* c1164: 현금 · 부패가스 쿨타임 12% ↓ */)")]
pathlib.Path('c1164_patch.py').write_text('C1164_R = ' + repr(R) + '\n'); print('GEN_OK')
