import pathlib, re
s = pathlib.Path('c712.mjs').read_text()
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


# ══ c713: 현금 알아채는 거리 시작 1.2배 더 (4.32 → 5.18칸, 단계 폭은 그대로) · 기계 유혹 1단계 2초 → 10단계 6초 ══
rep("  const chCashR = (n) => SIGHT * 0.5 * 1.2 + ", "  const chCashR = (n) => SIGHT * 0.5 * 1.2 * 1.2 /* c713 */ + ")
sub("{ id: 'cash_mach', nm: '기계 유혹',", "`기계가 ${chEuF(1 + (L - 1) * 4 / 9)}초 동안 홀림`", "`기계가 ${chEuF(2 + (L - 1) * 4 / 9)}초 동안 홀림`")
sub("const r = chEuNew('cash_mach', 1, 5); if (!r) return;", "chEuNew('cash_mach', 1, 5)", "chEuNew('cash_mach', 2, 6) /* c713: 2초 ~ 6초 */")
sub("else if (k === 'cash') t = `유혹 ${chEuF(chEuLin('cash_str', 3, 8))}초`", "chEuNew('cash_mach', 1, 5)", "chEuNew('cash_mach', 2, 6)")
sub("cash: [{ ds: '비트코인을 섞어 뿌립니다.", "chEuNew0(L, 1, 5)", "chEuNew0(L, 2, 6)")
pathlib.Path('c713_patch.py').write_text('C713_R = ' + repr(R) + '\n')
print(len(R))
