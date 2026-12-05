import pathlib, re
s = pathlib.Path('c1020.mjs').read_text()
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

# ── 분노 바이러스 설명: '붉은 기운' 빼고 한 문장 ──
rep("'잠시 동안 붉은 기운을 뿜으며 내 공격 속도와 이동 속도가 빨라집니다.', '잠시 동안 붉은 기운을 뿜으며 내 공격 속도와 이동 속도가 빨라집니다. 덩치 · 히드라로 변해 있어도 그대로 적용됩니다. 동료는 빨라지지 않습니다.'",
    "'잠시 동안 나의 모든 속도가 빨라집니다.', '잠시 동안 나의 모든 속도가 빨라집니다.'")

pathlib.Path('c1021_patch.py').write_text('C1021_R = ' + repr(R) + '\n')
print(len(R))
