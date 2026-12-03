import pathlib, re
s = pathlib.Path('c906.mjs').read_text()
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


# ══ c907: 첫 발견 소개글 새로 · 빨강 · 터렛도 소개 (노랑 · 주황 · 보스는 소개 없음) · 제압 로봇 → '진압 로봇' · 사각 로봇 → '군사 로봇' ══
rep("say: CHAPTER ? '물어뜯어 체력을 회복하세요' : '살점을 뜯어먹어 체력을 회복하세요' }", "say: CHAPTER ? '인간 발견!<br>물어뜯어 체력을 회복해라' /* c907 */ : '살점을 뜯어먹어 체력을 회복하세요' }")
rep("say: CHAPTER ? '총을 든 경찰입니다.<br>멀리서 쏩니다.' : '건법 씀' }", "say: CHAPTER ? '멀리서 공격하는 인간!!<br>조심해라' /* c907 */ : '건법 씀' }")
rep("name: '군인', say: '훈련된 인간입니다.' }", "name: '군인', say: '훈련된 인간!<br>강하다!' /* c907 */ }")
rep("say: CHAPTER ? '매우 위험한 인간입니다.<br>제거 1순위' : '발빠른 저격수<br>제거 1순위' }", "say: CHAPTER ? '매우 위험!!<br>제거 대상 1순위' /* c907 */ : '발빠른 저격수<br>제거 1순위' }")
rep("sg: { col: '#8a2aa8', name: '제압 로봇', say: '산탄을 쏘는 제압용 로봇입니다.' }   /* c901 */", "sg: { col: '#8a2aa8', name: '진압 로봇', say: '범위 공격을 하는<br>까다로운 기계' }   /* c907 · c901 */")
rep("robot: { col: '#2f5a1a', name: '사각 로봇', say: '인간이 다루는 튼튼한 로봇입니다.' },", "robot: { col: '#2f5a1a', name: '군사 로봇', say: '군이 만든<br>튼튼한 기계' } /* c907 */,")
rep("turret: { col: '#8a93a3', name: '터렛', say: '건널목을 지키는 고정 포대입니다.' },", "turret: { col: '#8a93a3', name: '터렛', say: '방어용 군사 시설!!<br>매우 튼튼하다' } /* c907 */,")
rep("drone: { col: '#7fe3ff', name: '드론', say: '하늘에서 총을 쏘는 드론입니다.' },", "drone: { col: '#7fe3ff', name: '드론', say: '비행하는 기계<br>방치하면 위험!!' } /* c907 */,")
rep("red: { col: '#ff4a3d', name: '자경단', say: '몽둥이로 때려 밀어냅니다.' },", "red: { col: '#ff4a3d', name: '싸움꾼', say: '호전적인 인간!!<br>무기를 들었다' } /* c907 */,")
rep("pinkA: { col: '#ff5fa8', name: '괴력 인간' /* c840 */, say: '강해 보이는 인간입니다. 훌륭한 동료가 될 것입니다.' },", "pinkA: { col: '#ff5fa8', name: '괴력 인간' /* c840 */, say: '덩치 큰 인간!!<br>강한 동료가 될 것이다' } /* c907 */,")
rep("pinkH: { col: '#ff5fa8', name: '흉악한 인간' /* c840 */, say: '민첩해 보이는 인간입니다. 동료로 만들면 쓸모 있을 것입니다.' },", "pinkH: { col: '#ff5fa8', name: '흉악범' /* c907 */, say: '흉악한 인간!!<br>쓸모 있는 동료가 될 것이다' } /* c907 */,")
# 빨강 · 터렛도 소개 (건트럭 포탑 · 보스는 빼고)
rep("if (SV[k] || k === 'red' || k === 'attacker' || k === 'guard' || k === 'turret' || !(iSee(b) || zSeen(b))) continue;", "if (SV[k] || k === 'attacker' || k === 'guard' || b.gtCar || !(iSee(b) || zSeen(b))) continue;   /* c907: 빨강 · 터렛도 소개 (노랑 · 주황 · 건트럭 포탑은 빼고) */")
pathlib.Path('c907_patch.py').write_text('C907_R = ' + repr(R) + '\n')
print(len(R))
