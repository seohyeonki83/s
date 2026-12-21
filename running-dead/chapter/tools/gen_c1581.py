import pathlib
s = pathlib.Path('c1580.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    if (CHAPTER && a && a.tcJack && !a.splashing && v && isZombie(v)) chTcJackSplash(a, v, dmg);",
    "    if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *= 0.8;   /* c1581: 훈련병 · 훈련 로봇 피해 20% 줄임 */\n"
    "    if (CHAPTER && a && a.tcJack && !a.splashing && v && isZombie(v)) chTcJackSplash(a, v, dmg);")
pathlib.Path('c1581_patch.py').write_text('C1581_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
