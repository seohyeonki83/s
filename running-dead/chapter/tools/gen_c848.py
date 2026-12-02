import pathlib, re
s = pathlib.Path('c847.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c848: 뽑기 창 설명 문구 전부 삭제 — 배너(제목·설명) · 보관함 제목 없음. 위 = 무기 상태 줄만 · 아래 = 뽑기 버튼 ══
rep('''      openSheet(`<div class="gc2"><div class="gcs"><div class="ban"><div class="bg"></div><div class="t">무기 뽑기</div><div class="s">한 번에 무기 ${CH_GC_N}개 · 가진 것 중 가장 높은 등급이 자동으로 쓰입니다</div></div>` +
        `<div class="bh">보관함<span>같은 무기 · 같은 등급 10개 → 다음 등급 1개</span></div>${CH_WP_K.map(row).join('')}</div>` +''',
'''      openSheet(`<div class="gc2"><div class="gcs">${CH_WP_K.map(row).join('')}</div>` +''')
pathlib.Path('c848_patch.py').write_text('C848_R = ' + repr(R) + '\n')
print(len(R))
