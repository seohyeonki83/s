import pathlib, re
s = pathlib.Path('c1055.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1056: 무기 돋보기 창 — 단계 목록을 손가락으로 밀어 볼 수 있게 (화면 전체 touchmove 막기에서 뺀다)
rep("  document.addEventListener('touchmove', (e) => e.preventDefault(), { passive: false });",
    "  document.addEventListener('touchmove', (e) => { const t = e.target; if (t && t.closest && t.closest('.wlv')) return; e.preventDefault(); }, { passive: false });   /* c1056: 무기 단계 목록은 스크롤 */")
rep("touch-action:pan-y\">${rows}</div>", "touch-action:pan-y;overscroll-behavior:contain\">${rows}</div>")

pathlib.Path('c1056_patch.py').write_text('C1056_R = ' + repr(R) + '\n')
print(len(R))
