import pathlib
s = pathlib.Path('c1646.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
def line(start, new):
    L = [l for l in s.split('\n') if l.startswith(start)]; assert len(L) == 1, (len(L), start); rep(L[0] + '\n', new)
# ── c1647: 적 세기 — 맵 하나 올라갈 때마다 +6 (첫 맵 0 · 6 · 12 · 18 · 24 …) ──
line('  const CH_DIF_UP = ', '')
line('  const CH_STG_UP = ', "  const CH_MAP_UP = { k: 0.06, col: 8, b: 1.02 + 0.04 };   /* c1647: 맵(스테이지 × 난이도) 하나마다 첫 맵 세기의 +k (더하기, 복리 아님) · col = 챕터의 보통 칸 수 (그 뒤 대보스 맵 하나) · b = 아래 식에서 첫 맵의 값 */\n")
line('  const chStgNo = ', """  const chMapNo = () => { const D = CH_DIFS.length, M = CH_MAP_UP; if (!CH_BR) return (CH_STG - 1) * D; const c = +CH_BR.k.split('_')[0]; return (chBrM().ch - 1) * (M.col * D + 1) + (c - 1) * D; };   /* 이 스테이지 첫 맵이 몇 번째인지 (0부터, 챕터가 넘어가도 이어서) */
  const chDifUp = () => CH_BR && +CH_BR.k.split('_')[0] > CH_MAP_UP.col ? 0 : Math.max(0, CH_DIFS.indexOf(CH_DIF)) * CH_MAP_UP.k * CH_MAP_UP.b;   /* 대보스 칸은 맵이 하나 */
""")
line('  const chStgUp = ', "  const chStgUp = () => Math.max(0, chMapNo()) * CH_MAP_UP.k * CH_MAP_UP.b;\n")
rep("CH_DIF_UP[CH_DIF]", "chDifUp()", 2)
pathlib.Path('c1647_patch.py').write_text('C1647_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
