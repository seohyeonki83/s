import pathlib
s = pathlib.Path('c1361.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  const chEuCan = () =>", "  const chEuFree = (k) => chWpGr(k) > chEuSel(k).length && CH_EU[k].some((u, i) => !chEuSel(k).includes(i) && !chEuWhy(k, i));   /* c1362: 아직 안 고른 칸이 있다 (빨간 점) */\n  const chEuCan = () =>")
rep("chEuCan() > 0 ? `<span class=\"bd2 dot\"></span>` :", "chEuCan() > 0 || CH_EU_TABS.some(chEuFree) ? `<span class=\"bd2 dot\"></span>` :")
rep("dotSet('.bt .ehb', chEuCan() > 0);", "dotSet('.bt .ehb', chEuCan() > 0 || CH_EU_TABS.some(chEuFree));")
rep("data-ehw=\"${k}\">${chWpnI(k, 30)}${n ? '<i></i>' : ''}</button>", "data-ehw=\"${k}\">${chWpnI(k, 30)}${n || chEuFree(k) ? '<i></i>' : ''}</button>")
rep("    let ehSel = 'cash';", "    let ehTipK = null;   /* c1362: '능력치 하나를 선택하세요' — 고급이 되고 처음 그 무기를 열 때 딱 한 번 */\n    let ehSel = 'cash';")
rep("      const cards = CH_EU[ehSel].map(card).join(''), uL",
    "      if (ehTipK && ehTipK !== ehSel) ehTipK = null; if (gr === 1 && !chEuSel(ehSel).length && !(CH_SV.esTip || {})[ehSel]) { CH_SV.esTip = CH_SV.esTip || {}; CH_SV.esTip[ehSel] = 1; chSave(); ehTipK = ehSel; }\n      const tip = ehTipK === ehSel && !chEuSel(ehSel).length ? `<div class=\"ehtip\" style=\"margin:2px auto 8px;width:max-content;max-width:94%;padding:7px 16px;border-radius:999px;background:#ffd34d;color:#2a1a00;font:900 14px/1.2 system-ui;text-align:center;box-shadow:0 3px 10px rgba(0,0,0,.45)\">능력치 하나를 선택하세요</div>` : '';\n      const cards = CH_EU[ehSel].map(card).join(''), uL")
rep("openSheet(`<div class=\"eh2\">${head}<div class=\"cs\">${cards}</div>", "openSheet(`<div class=\"eh2\">${head}${tip}<div class=\"cs\">${cards}</div>")
import pathlib; pathlib.Path('c1362_patch.py').write_text('C1362_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
