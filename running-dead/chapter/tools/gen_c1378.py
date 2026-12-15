import pathlib
s = pathlib.Path('c1377.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1378: 한계 도전 2 — 보상 칸 15% 키움 (45 × 17 → 52 × 19.5 · 글자 · 아이콘 · 화살표 · 게이지 · 칸 사이 틈 모두 같은 비율)
rep(r'''gap:2px;width:45px;height:17px;padding:0 4px 4px 3.5px''', r'''gap:2.3px;width:52px;height:19.5px;padding:0 4.5px 4.5px 4px''')
rep(r'''border-radius:6px;background:rgba(0,0,0,.58);font:900 9px/1 system-ui''', r'''border-radius:7px;background:rgba(0,0,0,.58);font:900 10.4px/1 system-ui''')
rep(r'''/* 칸 크기 30% 줄임 (64 × 24 → 45 × 17) */''', r'''/* 칸 크기 30% 줄임 (64 × 24 → 45 × 17) → c1378: 15% 키움 (52 × 19.5) */''')
rep(r'''width:6px;margin-right:auto''', r'''width:7px;margin-right:auto''')
rep(r'''chLimKI(chLimKey(chLim.lock[w]), 10)''', r'''chLimKI(chLimKey(chLim.lock[w]), 11.5)''')
rep(r'''min-width:12px;text-align:right''', r'''min-width:14px;text-align:right''')
rep(r'''left:3.5px;right:3.5px;bottom:2px;height:2px;border-radius:1px''', r'''left:4px;right:4px;bottom:2.3px;height:2.3px;border-radius:1.2px''')
rep(r'''viewBox="0 0 8 7" width="6" height="5"''', r'''viewBox="0 0 8 7" width="7" height="6"''')
rep(r'''align-items:flex-end;gap:2px;pointer-events:none''', r'''align-items:flex-end;gap:2.3px;pointer-events:none''')
rep(r'''ws.length * 19 - 2''', r'''ws.length * 21.8 - 2.3 /* c1378: 칸 19.5 + 틈 2.3 */''')
import pathlib; pathlib.Path('c1378_patch.py').write_text('C1378_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
