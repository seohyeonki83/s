import pathlib
s = pathlib.Path('c1606.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 무기 칸이 다 찼으면 (가방 최대 · 무기 5개) 무기는 더 안 뜬다 — 장비만 (타입 B 제외)
rep("  const chFull = (k) => chCopies(k) >= 1 + chLvMax(k);", "  const chWpnStop = (k) => CHAPTER && !CH_TYPEB && CH_WPN5.includes(k) && chToolCap() >= SLOT_A.length && items.filter((it) => CH_WPN5.includes(it.kind)).length >= SLOT_A.length;   /* c1607: 무기 칸 최대까지 다 들었으면 무기는 그만 */\n  const chFull = (k) => chWpnStop(k) || chCopies(k) >= 1 + chLvMax(k);")
# 서브 미션 옆에 판 시간 (초) — 표시만
rep("bad = chMisBad(i), key = (on ? 1 : 0) + (bad ? 'x' : '') + t;", "bad = chMisBad(i), sec = CH_TYPEB ? -1 : Math.floor(chRunT), key = (on ? 1 : 0) + (bad ? 'x' : '') + t + '|' + sec;")
rep("chMisIcon(i) + '<span>' + t + '</span>';", "chMisIcon(i) + '<span>' + t + '</span>' + (sec >= 0 ? '<span style=\"margin-left:10px;opacity:.85\">' + sec + '초</span>' : '') /* c1607: 판 시간 (표시만) */;")
pathlib.Path('c1607_patch.py').write_text('C1607_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
