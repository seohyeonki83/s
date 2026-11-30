import pathlib
s = pathlib.Path('c694.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c695: 무기 강화 화면 — 무기 탭은 아래 메뉴 바로 위에 딱 붙고 (탭 · 강화제 줄 작게), 강화 두 칸은 남은 높이를 반씩 나눠 스크롤 없이
a = "#outg .tr2 .wi{display:flex;gap:8px;margin:12px 0 2px}"
rep(a, "#outg .bd.full .sh:has(.eh2){padding-top:calc(54px + env(safe-area-inset-top,0px));padding-bottom:4px}"
    "#outg .eh2 .cs{overflow:hidden;gap:6px}#outg .eh2 .ehc.e2{flex:1 1 0;min-height:0;height:auto;padding:9px 12px 10px}"
    "#outg .eh2 .ehc.e2 .g10{margin:6px 0}#outg .eh2 .ehc.e2 .dd{min-height:0;font-size:13px;line-height:1.4}#outg .eh2 .ehc.e2 .de{margin-top:6px;padding:6px 10px}#outg .eh2 .ehc.e2 .up,#outg .eh2 .ehc.e2 .mxb{height:42px;margin-top:auto}"
    "#outg .eh2 .bt2{margin-top:6px}#outg .eh2 .ehw{margin:0 0 5px;gap:4px}#outg .eh2 .ehw span{padding:3px 0;font-size:13px}#outg .eh2 .ehw span img{width:17px;height:17px}"
    "@media (max-height:740px){#outg .eh2 .ehc.e2{padding:7px 11px 8px}#outg .eh2 .ehc.e2 .n1{font-size:15px}#outg .eh2 .ehc.e2 .g10{margin:4px 0}#outg .eh2 .ehc.e2 .g10 i{height:9px}#outg .eh2 .ehc.e2 .dd{font-size:12px;line-height:1.3}#outg .eh2 .ehc.e2 .de{margin-top:4px;padding:4px 9px;font-size:12px;line-height:1.3}#outg .eh2 .ehc.e2 .de div{margin:1px 0}#outg .eh2 .ehc.e2 .up,#outg .eh2 .ehc.e2 .mxb{height:36px;font-size:15px}#outg .eh2 .eht button span{display:none}#outg .eh2 .eht button{padding:6px 1px}}"
    "#outg .eh2 .eht{gap:4px}#outg .eh2 .eht button{padding:5px 1px 4px;gap:2px;font-size:10px}#outg .eh2 .eht button svg{width:22px;height:22px}" + a)
pathlib.Path('c695_patch.py').write_text('C695_R = ' + repr(R) + '\n'); print(len(R))
