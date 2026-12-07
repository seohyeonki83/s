import pathlib
s = pathlib.Path('c1145.mjs').read_text()
R = []
OLD = "1.05 / 0.9 / 0.9 /* c816 */ /* c1145"
NEW = "1 /* c1146: 동료 덮치는 속도 = 나 (c816 배율 제거) */ /* c1145"
lines = [l for l in s.split('\n') if OLD in l]
print(len(lines), sum(l.count(OLD) for l in lines))
for l in lines:
    a = '\n' + l + '\n'; assert s.count(a) == 1
    R.append((a, '\n' + l.replace(OLD, NEW) + '\n'))
B = "/ 1.04 / 1.03 /* c906: 동료 3% 빠르게 · c749: 동료 4% 빠르게 */) : 1)"
assert s.count(B) == 1
R.append((B, B + " / (CHAPTER ? 1.15 : 1) /* c1146: 감염 나·동료 15% 빠르게 */"))
pathlib.Path('c1146_patch.py').write_text('C1146_R = ' + repr(R) + '\n'); print('GEN_OK')
