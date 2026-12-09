import pathlib
s = pathlib.Path('c1226.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 군사 로봇(사각 로봇) 무게 = 진압 로봇과 같게 (저격수의 2/3 = 3.33) — 터렛은 그대로
rep("CHAPTER && c.sg ? 5 * 2 / 3 /* c1131: 진압 로봇 무게 = 저격수의 2/3 */", "CHAPTER && (c.sg || (c.robot && !c.turret)) ? 5 * 2 / 3 /* c1227: 군사 로봇도 진압 로봇과 같게 · c1131: 진압 로봇 무게 = 저격수의 2/3 */")
pathlib.Path('c1227_patch.py').write_text('C1227_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
