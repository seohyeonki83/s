import pathlib
s = pathlib.Path('c701.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
# c702: 변이 인간 소개 — 덩치 / 히드라 따로 (각각 처음 볼 때 한 번)
rep("    pink: { col: '#ff5fa8', name: '변이 인간', say: '감염시키면 변이 동료가 됩니다.' },",
    "    pink: { col: '#ff5fa8', name: '변이 인간', say: '감염시키면 변이 동료가 됩니다.' },\n"
    "    pinkA: { col: '#ff5fa8', name: '변이 인간', say: '강해 보이는 인간입니다. 훌륭한 동료가 될 것입니다.' },   // c702: 덩치 좀비가 될 사람\n"
    "    pinkH: { col: '#ff5fa8', name: '변이 인간', say: '민첩해 보이는 인간입니다. 동료로 만들면 쓸모 있을 것입니다.' },   // c702: 히드라 좀비가 될 사람")
rep("b.boss ? 'pink'", "b.boss ? (b.boss === 'hydra' ? 'pinkH' : 'pinkA')")
pathlib.Path('c702_patch.py').write_text('C702_R = ' + repr(R) + '\n'); print(len(R))
