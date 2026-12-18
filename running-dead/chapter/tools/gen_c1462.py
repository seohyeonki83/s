import pathlib
s = pathlib.Path('c1461.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 지도 스페셜 칸: 개수 (×N) 없이 아이콘만 — 눌러서 패널에서 내용 확인
rep("<span class=\"ic\">${chBrSpI(s2, 30)}</span>${s2.k !== 'chr' ? `<span class=\"ct\">×${s2.n}</span>` : ''}", "<span class=\"ic\">${chBrSpI(s2, 30)}</span>")
pathlib.Path('c1462_patch.py').write_text('C1462_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
