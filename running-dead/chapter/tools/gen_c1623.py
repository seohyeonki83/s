import pathlib
s = pathlib.Path('c1622.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
OLD = pathlib.Path('td_gen_c1622.js').read_text()
NEW = pathlib.Path('td_gen.js').read_text()
rep(OLD.rstrip('\n'), NEW.rstrip('\n'))   # c1623: 타입 D 맵 — 복도 1~5칸 · 갈래 · 칸막이
rep("      if (B.parent || !CH_WALL_T[B.type]) continue;", "      if (B.parent || !(CH_WALL_T[B.type] || (CH_TL && B.type === 'lab' && B.brk && B.brk.length))) continue;   /* c1623: 타입 D 칸막이 = 튜토리얼 방 구간 벽 (집 벽) */")
rep("hp: 1, maxHp: 1, dead: false, off: false, k: CH_WALL_T[B.type] };", "hp: 1, maxHp: 1, dead: false, off: false, k: CH_WALL_T[B.type] || CH_WALL_T.house };")
pathlib.Path('c1623_patch.py').write_text('C1623_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
