import pathlib
s = pathlib.Path('c1458.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
OLD_BTN = '<button class="mg" data-lv="1" aria-label="단계별 효과">${CH_MIS_MAG0}</button><button class="mg trrs" data-trrs="1" aria-label="특성 초기화" ${chTpSpent() ? \'\' : \'disabled data-why="초기화할 특성이 없습니다"\'}><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#c79bff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v5h5"/></svg></button>'
NEW_BTN = OLD_BTN.replace('width="18" height="18"', 'width="1em" height="1em"')
rep('<div class="ds2" style="min-height:84px;box-sizing:border-box">' + OLD_BTN + '<div class="tx">${T.ds}</div>${de}</div>', '<div class="ds2" style="min-height:84px;box-sizing:border-box"><div class="tx">${T.ds}</div>${de}<div class="mgr">' + NEW_BTN + '</div></div>')   # c1459: 돋보기 · 초기화 — 설명칸 오른쪽 아래 가로 줄
rep('#outg .gs.trv .tr2 .ds2 .mg.trrs{top:auto;clear:right;margin-top:10px}#outg .tr2 .ds2 .mg.trrs:disabled{opacity:.35}', '#outg .gs.trv .tr2 .ds2 .mg.trrs{top:auto;clear:right;margin-top:10px}#outg .tr2 .ds2 .mg.trrs:disabled{opacity:.35}' + '#outg .tr2 .ds2{display:flex;flex-direction:column;padding-right:14px}#outg .gs .tr2 .ds2{padding-right:12px}#outg .gs.trv .tr2 .ds2{display:flex;flex-direction:column}#outg .tr2 .ds2 .mgr{margin-top:auto;padding-top:10px;display:flex;justify-content:flex-end;gap:10px;flex:none}#outg .tr2 .ds2 .mgr .mg{position:relative;top:auto;right:auto;float:none;clear:none;margin:0;width:60px;height:60px;border-radius:16px;font-size:34px;flex:none}#outg .gs .tr2 .ds2 .mgr .mg{width:56px;height:56px;border-radius:15px;font-size:32px}#outg .gs.trv .tr2 .ds2 .mgr .mg{width:48px;height:48px;border-radius:14px;font-size:28px;margin:0}')   # c1459: 2배 크기 (24 → 48 · 28 → 56 · 30 → 60)
import pathlib; pathlib.Path('c1459_patch.py').write_text('C1459_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
