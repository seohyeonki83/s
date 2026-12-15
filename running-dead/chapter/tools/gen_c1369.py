import pathlib
s = pathlib.Path('c1368.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    let ehTipK = null;   /* c1362: '능력치 하나를 선택하세요' — 고급이 되고 처음 그 무기를 열 때 딱 한 번 */\n", "")
rep("      if (ehTipK && ehTipK !== ehSel) ehTipK = null; if (gr === 1 && !chEuSel(ehSel).length && !(CH_SV.esTip || {})[ehSel]) { CH_SV.esTip = CH_SV.esTip || {}; CH_SV.esTip[ehSel] = 1; chSave(); ehTipK = ehSel; }\n      const tip = ehTipK === ehSel && !chEuSel(ehSel).length ?",
    "      CH_SV.esDone = CH_SV.esDone || {}; const dn = CH_SV.esDone[ehSel] || 0; if (gr > dn && chEuSel(ehSel).length >= gr) { CH_SV.esDone[ehSel] = gr; chSave(); }   /* c1369: 등급만큼 다 골라야 끝 — 등급이 오르면 다시 (세이브에 남는다) */\n      const tipN = gr > (CH_SV.esDone[ehSel] || 0) ? gr : 0, tip = tipN ?")
rep(">능력치 하나를 선택하세요</div>` : '';", ">능력치 ${tipN}개를 선택하세요</div>` : '';")
import pathlib; pathlib.Path('c1369_patch.py').write_text('C1369_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
