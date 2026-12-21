import pathlib
s = pathlib.Path('c1626.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
OLD = pathlib.Path('td_gen_c1626.js').read_text()
NEW = pathlib.Path('td_gen.js').read_text()
rep(OLD.rstrip('\n'), NEW.rstrip('\n'))   # c1627: 타입 D 기본 맵 = 목업 규칙
rep("  function chTier(c) { return c.sniper ? 6 :", "  function chTier(c) { return c.sniper || c.tcJack || c.tcHow /* c1627: 타입 C 중간 보스 (건잭 · 박격포) = 저격수와 같은 점수 (산성 폭발 · 테이저 · 동료) */ ? 6 :")
pathlib.Path('c1627_patch.py').write_text('C1627_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
