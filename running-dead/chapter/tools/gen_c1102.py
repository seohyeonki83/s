import pathlib
s = pathlib.Path('c1101.mjs').read_text()
L = s.split('\n')
R = []
done = set()
def line_edit(pred, fn, expect=None):
    idx = [i for i, l in enumerate(L) if pred(l)]
    if expect is not None: assert len(idx) == expect, (expect, len(idx))
    for i in idx:
        assert i not in done; done.add(i)
        new = fn(L[i]); assert new != L[i]
        R.append((L[i], new))
def sub(old, new, cnt=1):
    def f(l):
        assert l.count(old) >= 1; return l.replace(old, new)
    return f
def chain(*fs):
    def f(l):
        for g in fs: l = g(l)
        return l
    return f
# 1. 효과 단계 = 단계 그대로
line_edit(lambda l: "lv(k) * 5 / 6 /* c776: 장비 6단계 */" in l, sub("lv(k) * 5 / 6 /* c776: 장비 6단계 */", "lv(k) /* c1102: 장비 5단계 — 예전 5단계 수치 그대로 (c776 6단계 × 5/6 없앰) */"), 1)
# 2. 방탄복 넉백 흡수
line_edit(lambda l: "lv('vest') * 10 / 6 /* c776" in l, sub("lv('vest') * 10 / 6 /* c776: 6단계에 예전 10단계 */", "lv('vest') * 2 /* c1102: 5단계에 예전 10단계 */"), 1)
# 3. 혈액팩
line_edit(lambda l: "lv('blood') > 0 ? 0.88 / 6 : 0.12" in l, sub("0.88 / 6 : 0.12", "0.88 / 5 /* c1102: 5번 강화로 100% */ : 0.12"), 1)
# 4. 최대 단계
line_edit(lambda l: l.startswith("  const chLvMax = (k) =>"), sub(": (CHAPTER ? 6 : 10);", ": (CHAPTER ? 5 /* c1102: 장비 5단계 */ : 10);"), 1)
# 5. 설명 숫자 n*5/6 → n  ·  n*10/6 → n*2
line_edit(lambda l: ("n * 5 / 6" in l or "n * 10 / 6" in l) and "lv(k)" not in l, lambda l: l.replace("(n * 5 / 6)", "(n)").replace("f(n * 5 / 6)", "f(n)").replace("n * 10 / 6", "n * 2"))
# 6. 줄기세포 — 5단계에 같은 끝값 (무적 10.5초 · 8마리)
line_edit(lambda l: l.startswith("  const chReviveInv = (n = lv('revive')) =>"), sub("3 + 1.5 * (n - 1)", "3 + 1.875 * (n - 1) /* c1102: 5단계 */"), 1)
line_edit(lambda l: l.startswith("  const chReviveN = (n = lv('revive')) =>"), sub("n >= 1 ? n + 2 : 0", "n >= 1 ? Math.round(3 + 1.25 * (n - 1)) /* c1102: 5단계 — 3 · 4 · 5 · 7 · 8 */ : 0"), 1)
line_edit(lambda l: "`좀비 ${n + 2}마리 · 무적 ${3 + 1.5 * (n - 1)}초`" in l, sub("`좀비 ${n + 2}마리 · 무적 ${3 + 1.5 * (n - 1)}초`", "`좀비 ${Math.round(3 + 1.25 * (n - 1))}마리 · 무적 ${chEuF(3 + 1.875 * (n - 1))}초`"), 1)
# 7. 설명 소수 — 0.5 단위 → 소수 첫째 자리까지
line_edit(lambda l: l.startswith("  const chHalfTxt = (s) =>"), sub("const v = Math.round(parseFloat(m) * 2) / 2; return v % 1 ? v.toFixed(1) : String(v);", "const v = Math.round(parseFloat(m) * 10) / 10; return String(v);   /* c1102: 소수 첫째 자리까지 */"), 1)
# 8. 배지 숫자 — 정수 → 소수 첫째 자리까지
line_edit(lambda l: "/* c1098: 배지 숫자 반올림" in l or ("aBadges)) el.querySelector('.pc').textContent = String(a[k]())" in l), lambda l: l.replace("x ? m : String(Math.round(parseFloat(m)))", "x ? m : String(Math.round(parseFloat(m) * 10) / 10) /* c1102: 소수 첫째 자리까지 */"), 2)
# 9. 배지: 촉매제 · 혈액팩이 옛 공식(30% · 60%)으로 나오던 것 → 설명과 같은 값 (50% · 100%)
line_edit(lambda l: l.startswith("  const CH_BADGE = { rage:"), sub("const CH_BADGE = { rage:", "const CH_BADGE = { catalyst: () => '+' + (5 + 9 * lvE('catalyst')) + '%', blood: () => '+' + (12 + 17.6 * lvE('blood')) + '%' /* c1102: 설명과 같은 값 */, rage:"), 1)
print(len(R))
pathlib.Path('c1102_patch.py').write_text('C1102_R = ' + repr(R) + '\n'); print('GEN_OK')
