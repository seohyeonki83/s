import pathlib
s = pathlib.Path('c1144.mjs').read_text()
OLD = " * 1.2 /* c1126: 동료 덮치기 20% 빠르게 */ * 1.1 /* c1128: 동료 10% 더 */ * 1.15 /* c1135 */ * 1.2 /* c1144: 동료 20% 더 */ : CHAPTER && z === me ? 1.1 /* c1128: 나 덮치기 10% 빠르게 */ * 1.15 /* c1135: 나 · 동료 15% 더 */ : 1)"
NEW = " /* c1145: c1126~c1144 덮치기 가속 원상복구 */ : 1)"
lines = [l for l in s.split('\n') if OLD in l]
print(len(lines), sum(l.count(OLD) for l in lines))
R = []
for l in lines:
    a = '\n' + l + '\n'; assert s.count(a) == 1
    R.append((a, '\n' + l.replace(OLD, NEW) + '\n'))
pathlib.Path('c1145_patch.py').write_text('C1145_R = ' + repr(R) + '\n'); print('GEN_OK')
