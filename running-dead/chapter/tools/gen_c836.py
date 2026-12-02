import pathlib, re
s = pathlib.Path('c835.mjs').read_text()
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

# ══ c836: 무기 강화 제약 없앰 — 판 안 무기는 늘 10단계까지 · 특성 '무기 해금' 삭제 (찍은 포인트는 돌려받음) · c835 특성 포인트 무료는 되돌림 ══
rep("const CH_TR_ON = ['start', 'str', 'amp', 'wpn', 'luck'];", "const CH_TR_ON = ['start', 'str', 'amp', 'luck'];   /* c836: 무기 해금 삭제 */")
rep("const chWpnMax = () => { const L = chTrStep('wpn');   /* c668 */ return 2 + Math.min(6, L) + (L >= 8 ? 1 : 0) + (L >= 10 ? 1 : 0); };", "const chWpnMax = () => 10;   /* c836: 무기 강화 제약 없음 — 늘 10단계까지 */")
rep("    { k: 'wpn', ic: '🔓', nm: '무기 해금', step: true, fx: (L) => { const S = Math.floor(L / 3); return `무기 강화 한도 ${2 + Math.min(6, S) + (S >= 8 ? 1 : 0) + (S >= 10 ? 1 : 0)}단계` + (S === 7 ? ' (다음 단계에서 9단계 해금)' : S === 9 ? ' (다음 단계에서 10단계 해금)' : ''); } },\n", "")
rep("const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX) return;   /* c835: 포인트 제약 없음 */", "const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX || chTpLeft() < chTrCost(l)) return;   /* c836: 포인트 필요 (c835 되돌림) */")
rep("<button class=\"up\" data-tr=\"${D.k}\">", "<button class=\"up\" data-tr=\"${D.k}\" ${tp < c ? 'disabled' : ''}>")

pathlib.Path('c836_patch.py').write_text('C836_R = ' + repr(R) + '\n')
print(len(R))
