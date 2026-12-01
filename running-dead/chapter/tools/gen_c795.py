import pathlib, re
s = pathlib.Path('c794.mjs').read_text()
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

# ══ c795: 이름 정리 — 판 안 보물상자 패시브 = 도구 · 판 안 사용형 = 무기 · 아웃게임(박스 5종 · 뽑기) = 장비 ══
rep("name: '장비/도구 강화', desc: '내가 가진 모든 장비와 도구를 강화합니다.',", "name: '도구/무기 강화', desc: '내가 가진 모든 도구와 무기를 강화합니다.',   /* c795: 이름 정리 */")
rep("brain: () => `모든 장비/도구 강화 ${n}단계`,", "brain: () => `모든 도구/무기 강화 ${n}단계`,")
rep("book: () => `도구 쿨타임 -", "book: () => `무기 쿨타임 -")
rep("산성 무기나 장비가 없으면", "산성 무기나 도구가 없으면")
rep("장비는 이 특성과 상관없이 10단계까지입니다.'", "도구는 이 특성과 상관없이 6단계까지입니다.'")
pathlib.Path('c795_patch.py').write_text('C795_R = ' + repr(R) + '\n')
print(len(R))
