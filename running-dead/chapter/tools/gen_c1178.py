import pathlib
s = pathlib.Path('c1177.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); R.append((a, b))
rep('<div class="sub">Lv ${level} → Lv ${level + 1} · 능력 하나를 고르세요</div><div class="cards">`', '<div class="sub">Lv ${level} → Lv ${level + 1} · 능력 하나를 고르세요</div><div class="det"></div><div class="cards">`   /* c1178: 설명 칸을 카드 위로 */')
rep('<div class="sub">장비 하나를 고르세요</div><div class="cards">`', '<div class="sub">장비 하나를 고르세요</div><div class="det"></div><div class="cards">`   /* c1178: 설명 칸을 카드 위로 */')
L = s.split('\n')
D = '      `</div><div class="det"></div><button class="ok okBtn">확인</button>`;   /* c274: 설명 칸 */'
idx = [i for i, l in enumerate(L) if l == D]
assert len(idx) == 2
for i in idx:
    a = L[i-1] + '\n' + D; assert s.count(a) == 1
    R.append((a, L[i-1] + '\n' + '      `</div><button class="ok okBtn">확인</button>`;   /* c274: 설명 칸 · c1178: 카드 위로 옮김 */'))
pathlib.Path('c1178_patch.py').write_text('C1178_R = ' + repr(R) + '\n'); print('GEN_OK')
