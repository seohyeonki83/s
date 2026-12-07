import pathlib
s = pathlib.Path('c1134.mjs').read_text()
OLD = "* 1.1 /* c1128: 동료 10% 더 */ : CHAPTER && z === me ? 1.1 /* c1128: 나 덮치기 10% 빠르게 */ : 1)"
NEW = "* 1.1 /* c1128: 동료 10% 더 */ * 1.15 /* c1135 */ : CHAPTER && z === me ? 1.1 /* c1128: 나 덮치기 10% 빠르게 */ * 1.15 /* c1135: 나 · 동료 15% 더 */ : 1)"
lines = [l for l in s.split('\n') if OLD in l]
print(len(lines), sum(l.count(OLD) for l in lines))
R = []
for l in lines:
    a = '\n' + l + '\n'; assert s.count(a) == 1
    R.append((a, '\n' + l.replace(OLD, NEW) + '\n'))
pathlib.Path('c1135_patch.py').write_text('C1135_R = ' + repr(R) + '\n'); print('GEN_OK')
