import pathlib, re
s = pathlib.Path('c790.mjs').read_text()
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


# ══ c791: 장비 설명 숫자 — 소수는 0.5 단위로 반올림 (18.333… → 18.5, 21.7 → 21.5) ══
rep("  const chEuF = (v) => String(+(+v).toFixed(1));", "  const chEuF = (v) => String(+(+v).toFixed(1));\n  const chHalfTxt = (s) => typeof s === 'string' ? s.replace(/\\d+\\.\\d+/g, (m) => { const v = Math.round(parseFloat(m) * 2) / 2; return v % 1 ? v.toFixed(1) : String(v); }) : s;   /* c791: 장비 설명의 소수 → 0.5 단위 */")
rep("{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(n * 5 / 6); }", "{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => chHalfTxt(f(n * 5 / 6)); }")
rep("{ const f = CH_STAT[k]; CH_STAT[k] = (n) => f(n * 5 / 6); }", "{ const f = CH_STAT[k]; CH_STAT[k] = (n) => chHalfTxt(f(n * 5 / 6)); }")
rep("CH_STAT[k] = v; }", "CH_STAT[k] = ITEM[k] && ITEM[k].passive && typeof v === 'function' ? (n) => chHalfTxt(v(n)) : v; }   /* c791 */")
pathlib.Path('c791_patch.py').write_text('C791_R = ' + repr(R) + '\n')
print(len(R))
