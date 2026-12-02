import pathlib, re
s = pathlib.Path('c851.mjs').read_text()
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


# ══ c852: 무기 강화 카드 — 능력치 이름 없앰 · 그 자리에 열리는 등급 (왼쪽) · 설명은 짧게, 내부 수치(미는 힘 · 공격력 연동 · 판 안 기본값) 빼기 · 값은 +로 · 오작동 5 ~ 25% ══
A = s.index("    const inj4 = (who) => ["); Z = s.index("    const CH_WP_BASE = ")
rep(s[A:Z], r'''    const inj4 = (who) => [   /* c852: 짧게 · 내부 수치 빼기 */
      { ds: `${who} 덩치로 변하면 앞쪽 적을 한꺼번에 때립니다.`, v: (L) => L ? `범위 공격 거리 ×${(0.2 * L).toFixed(1)}` : '범위 공격 없음' },
      { ds: `${who} 히드라로 변하면 사거리가 늘어납니다.`, v: (L) => `사거리 +${5 * L}%` },
      { ds: `${who} 덩치로 변하면 힘이 세집니다.`, v: (L) => `힘 +${chEuF(0.3 * L)}` },
      { ds: `${who} 히드라로 변하면 공격을 확률로 피합니다.`, v: (L) => L ? `회피 ${chEuF(5 + (L - 1) * 25 / 9)}%` : '회피 없음' }];
    const CH_EU2 = {   /* c843 · c852: 무기 강화 설명 · 지금/다음 (L = 0 ~ 10) */
      taser: [{ ds: '감전이 더 오래갑니다.', v: (L) => `감전 +${chEuF(0.3 * L)}초` },
        { ds: '감전된 적이 주변 사람에게 피해를 줍니다.', v: (L) => L ? `범위 = 내 공격 거리의 ${Math.round(70 * (1 + 2 * (L - 1) / 9))}%` : '방전 없음' },
        { ds: '감전된 기계가 오작동해 인간을 공격합니다.', v: (L) => L ? `오작동 확률 ${chP(L, 5, 25)}%` : '오작동 없음' },
        { ds: '오작동한 기계가 나를 따릅니다.', v: (L) => L ? `${chP(L, 30, 120)}초 동안 따라옴` : '따라오지 않음' }],
      cash: [{ ds: '유혹 시간이 늘어납니다.', v: (L) => `유혹 +${chEuF(0.6 * L)}초` },
        { ds: '기계도 뿌린 돈에 홀립니다.', v: (L) => L ? `기계 홀릴 확률 ${chP(L, 30, 100)}%` : '기계는 홀리지 않음' },
        { ds: '더 빠르게 달려옵니다.', v: (L) => `달려오는 속도 +${20 * L}%` },
        { ds: '보스도 뿌린 돈에 홀립니다.', v: (L) => L ? `보스 홀릴 확률 ${chP(L, 30, 100)}%` : '보스는 홀리지 않음' }],
      bomb: [{ ds: '산성이 더 오래갑니다.', v: (L) => `산성 +${chEuF(0.6 * L)}초` },
        { ds: '산성이 묻은 적이 느려집니다.', v: (L) => L ? `${chP(L, 10, 90)}% 느려짐` : '느려지지 않음' },
        { ds: '산성이 묻은 적이 쓰러지면 확률로 새끼 좀비가 생깁니다.', v: (L) => L ? `확률 ${5 * L}%` : '생기지 않음' },
        { ds: '산성이 묻은 적을 덮치면 더 많이 회복합니다.', v: (L) => L ? `회복 +${10 * L}%` : '추가 회복 없음' }],
      awaken: inj4('내가'), mutate: inj4('동료가'),
    };
''')
# 카드 — 머리 = 열리는 등급 (왼쪽, 등급 색) · 단계 (오른쪽) · 바로 설명
rep("""        if (!chEuOpen(ehSel, i)) { const G = CH_GR[i + 1]; return `<div class="ehc e2 lk"><div class="h"><div class="n1">🔒 ${u.nm}</div><div class="lv lkg" style="color:${G.col}">${G.nm} 등급에서 열림</div></div><div class="dd">${T.ds}</div>""",
    """        const UG = CH_GR[i + 1];   /* c852: 이름 대신 열리는 등급 */
        if (!chEuOpen(ehSel, i)) { return `<div class="ehc e2 lk"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}</div><div class="lv lkg">🔒</div></div><div class="dd">${T.ds}</div>""")
rep("""data-u="${u.id}"><div class="h"><div class="n1">${u.nm}</div><div class="lv">${mx ? 'MAX' : L + '/10'}</div></div>` +
          `<div class="g10">${Array.from({ length: 10 }, (_, j) => `<i class="${j < L ? 'on' : ''}"></i>`).join('')}</div><div class="dd">${T.ds}</div>` +""",
    """data-u="${u.id}"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}</div><div class="lv">${mx ? 'MAX' : L + '/10'}</div></div>` +
          `<div class="dd">${T.ds}</div><div class="g10">${Array.from({ length: 10 }, (_, j) => `<i class="${j < L ? 'on' : ''}"></i>`).join('')}</div>` +""")
# 오작동 확률 5 ~ 25%
sub("const r = 0.02 * chEu('taser_mal');", "const r = 0.02 * chEu('taser_mal');", "const mL = chEu('taser_mal'), r = mL ? (5 + 20 * (mL - 1) / 9) / 100 : 0;")
sub("else if (k === 'taser') t = `감전 ", "${2 * chEu('taser_mal')}%", "${Math.round(5 + 20 * (chEu('taser_mal') - 1) / 9)}%")
CSS = r'''#outg .eh2 .ehc.e2 .n1{font-size:15px;letter-spacing:1px}#outg .eh2 .ehc.e2 .dd{margin-top:3px;min-height:0!important}#outg .eh2 .ehc.e2 .g10{margin:7px 0 6px!important}#outg .eh2 .ehc.lk .lkg{font-size:14px!important}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c852_patch.py').write_text('C852_R = ' + repr(R) + '\n')
print(len(R))
