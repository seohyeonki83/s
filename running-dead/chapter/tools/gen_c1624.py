import pathlib
s = pathlib.Path('c1623.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
OLD = pathlib.Path('td_gen_c1623.js').read_text()
NEW = pathlib.Path('td_gen.js').read_text()
rep(OLD.rstrip('\n'), NEW.rstrip('\n'))   # c1624: 타입 D 복도 3분의 1 줄임 (최대 3칸) · 중간 갈래 2개 이상 나오게
pathlib.Path('c1624_patch.py').write_text('C1624_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
