import pathlib, re
s = pathlib.Path('c877.mjs').read_text()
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


# ══ c878: 뽑기 버튼에 덤 강화제 표시 — "뽑기" 아래 작은 줄 "무기 5 · 강화제 1~5 (5종 아이콘)" ══
rep('<button class="pull" data-pull="1"><span>뽑기 · ${CH_GC_N}개</span>',
    '<button class="pull" data-pull="1"><span class="pt"><span>뽑기</span><small>무기 ${CH_GC_N} · <span class="ei">${CH_EU_TABS.map((k) => chEnhImg(k, 13)).join(\'\')}</span> 강화제 1~5</small></span>')
CSS = r'''#outg .gc2 .pull{padding:9px 0!important}#outg .gc2 .pull .pt{display:flex;flex-direction:column;align-items:center;line-height:1.1}#outg .gc2 .pull .pt small{display:flex;align-items:center;gap:4px;margin-top:3px;font:800 12px system-ui;color:#ecdcff}#outg .gc2 .pull .pt .ei{display:inline-flex;gap:1px}#outg .gc2 .pull .pt .ei img{width:13px;height:13px}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c878_patch.py').write_text('C878_R = ' + repr(R) + '\n')
print(len(R))
