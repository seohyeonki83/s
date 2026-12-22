# c1695: 스테이지 창의 스페셜 보상(캐릭터) 돋보기 — 캐릭터 탭으로 안 넘어가고, 그 설명 팝업만 스테이지 창 위에 바로 띄운다 (사용자)
import io
S = io.open('c1694.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
ns = {}; exec(io.open('c1673_patch.py', encoding='utf-8').read(), ns); P = [v for k, v in ns.items() if k.endswith('_R')][0]
# 1) 설명 팝업을 따로 떼어 낸다 (캐릭터 탭 돋보기와 똑같은 창)
i = S.index("if (b.dataset.chz) { const ks = b.dataset.chz.split(','), x = "); j = S.index("return; }   /* c1481:", i); old = S[i:j]
body = old[old.index("x = document"):].rstrip(); assert body.endswith("{ duration: 160, easing: 'ease-out' });"), body[-80:]
go = [n for o, n in P if 'const chrGo = ' in n][0]; line = go[:go.index("\n")]
rep(line, "    const chrDs = (ks) => { const " + body + " };   /* c1695: 캐릭터 설명 팝업 — 캐릭터 탭과 스테이지 창의 스페셜 보상 돋보기가 같이 쓴다 (전 c1673: 탭을 옮긴 뒤 띄웠다) */")
rep(old, "if (b.dataset.chz) { chrDs(b.dataset.chz.split(',')); ")
rep("chrGo(b.dataset.chgo); return; }", "chrDs([b.dataset.chgo]); return; }")
# 2) 탭을 옮겨 보여 주려고 넣었던 것(c1673)을 되돌린다
for o, n in P[9:18]:
    if 'const chrGo = ' in n: continue
    rep(n, o)
assert 'chrVw' not in S and 'chrGo' not in S and 'pvWhy' not in S and 'pvOwn' not in S and ' vw' not in S.replace(' vw,', '').split("chrSheet = () =>")[1][:6000], 'left'
io.open('c1695_patch.py', 'w', encoding='utf-8').write('C1695_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
