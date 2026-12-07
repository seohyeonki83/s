import pathlib
s = pathlib.Path('c1143.mjs').read_text()
OLD = "* 1.15 /* c1135 */ : CHAPTER && z === me"
NEW = "* 1.15 /* c1135 */ * 1.2 /* c1144: 동료 20% 더 */ : CHAPTER && z === me"
lines = [l for l in s.split('\n') if OLD in l]
print(len(lines), sum(l.count(OLD) for l in lines))
R = []
for l in lines:
    a = '\n' + l + '\n'; assert s.count(a) == 1
    R.append((a, '\n' + l.replace(OLD, NEW) + '\n'))
pathlib.Path('c1144_patch.py').write_text('C1144_R = ' + repr(R) + '\n'); print('GEN_OK')
