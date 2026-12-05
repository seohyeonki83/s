import pathlib, re
s = pathlib.Path('c1041.mjs').read_text()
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

# c1042: 소탕 보상 창 — % 빼고 '서브 미션 완료 N개' · 지금 칸 '현재' 표시 · 설명 2줄만 (강화제 아이콘 크게)
rep("`<th${on(q)}>서브 미션 ${i}개<small>${q}%</small></th>`", "`<th${on(q)}>${q === p ? '<em>현재</em>' : ''}서브 미션 완료<small>${i}개</small></th>`")
rep("<ul><li>서브 미션을 하나 깰 때마다 보상 +10%</li><li>강화제는 6종류에 골고루 나눠 줍니다<span class=\"ei6\">${CH_EU_TABS.map((k) => chEnhImg(k, 15)).join('')}</span></li><li>보석 · 특성 포인트는 나오지 않습니다</li><li>클리어한 난이도만 소탕할 수 있습니다</li></ul>",
    "<ul><li>서브 미션을 하나 깰 때마다 보상 +10%</li><li>강화제 6종을 골고루 나눠줍니다<span class=\"ei6\">${CH_EU_TABS.map((k) => chEnhImg(k, 22)).join('')}</span></li></ul>")
rep("${CH_DIF_NM[selD]} · 보상 ${p}%</div>", "${CH_DIF_NM[selD]}</div>")
rep("#outg .swp th small{display:block;font:900 15px system-ui;color:#cfe0ff;margin-top:2px}",
    "#outg .swp th small{display:block;font:900 17px system-ui;color:#cfe0ff;margin-top:3px}#outg .swp th{position:relative;padding:4px 4px 8px;font-size:11px;letter-spacing:-.3px;word-break:keep-all}#outg .swp td.k{width:1%}#outg .swp th em{position:absolute;left:50%;top:-22px;transform:translateX(-50%);padding:2px 9px;border-radius:9px;background:#5fa8ff;color:#0d1a2e;font:900 11px/1.3 system-ui;font-style:normal;white-space:nowrap}#outg .swp th.on,#outg .swp td.on{box-shadow:inset 2px 0 0 #5fa8ff,inset -2px 0 0 #5fa8ff}#outg .swp table{margin-top:16px}#outg .swp .ei6{display:flex!important;gap:6px;margin:8px 0 0 0!important}")

pathlib.Path('c1042_patch.py').write_text('C1042_R = ' + repr(R) + '\n')
print(len(R))
