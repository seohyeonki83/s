import pathlib, re
s = pathlib.Path('c1081.mjs').read_text()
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

# c1082: 뽑기 · 합성 · 강화 밸런스 다시 (상점이 생겨서 조금만 결제해도 다 끝나던 문제)
#   스페셜 · 한정 보급: 고급 97 · 전설 3 % · 신화 이상은 안 나온다 (탕탕 · 카피바라처럼 상점은 위에서 세 번째 등급까지, 그 위는 합성으로만)
#     10회마다 전설 확정 없앰 · 50회 안에 전설 확정 · 10회 270 → 250 (묶음 할인 — 보석당 가치가 일반 뽑기보다 조금 낫게)
#   합성: 일반 10 → 고급 · 고급 8 → 10 → 전설 · 전설 3 → 4 → 신화 · 신화 2 → 5 → 초월 (초월 1장 = 전설 20장 = 고급 200장)
#   강화 비용: 단계마다 +1 → +2 (10 · 12 · … · 28, 한 가지 만렙 145 → 190)
#   강화 되돌리기: 강화 버튼 옆 — 그 무기에 쓴 강화제를 다 돌려받는다 (두 번 눌러야 된다)

sub("const CH_GC_N = 5, CH_SP_P = [0, 90, 9.5, 0.5, 0], CH_SP_COST = { 1: 30, 10: 270 }", "CH_SP_P = [0, 90, 9.5, 0.5, 0], CH_SP_COST = { 1: 30, 10: 270 }", "CH_SP_P = [0, 97, 3, 0, 0] /* c1082 */, CH_SP_COST = { 1: 30, 10: 250 } /* c1082 */")
sub("if (sp) { CH_SV.spN = (CH_SV.spN || 0) + 1;", "if (gr < 2 && CH_SV.spN % 10 === 0) gr = 2; if (gr < 3 && CH_SV.spM >= CH_SP_PITY) gr = 3; if (gr >= 3) CH_SV.spM = 0; }", "if (gr < 2 && CH_SV.spM >= CH_SP_PITY) gr = 2; if (gr >= 2) CH_SV.spM = 0; }   /* c1082: 50회 안에 전설 확정 · 10회 보장 없음 */")
sub("스페셜·한정 보급: 10회마다 전설 이상", "스페셜·한정 보급: 10회마다 전설 이상 · ${CH_SP_PITY}회 안에 신화 확정 (천장 공유)", "스페셜·한정 보급: ${CH_SP_PITY}회 안에 전설 확정 (스페셜·한정 공유) · 신화 · 초월은 합성으로만")
sub("const CH_MG = [10, 8, 3, 2];", "const CH_MG = [10, 8, 3, 2];", "const CH_MG = [10, 10, 4, 5];   /* c1082: 고급 10 → 전설 · 전설 4 → 신화 · 신화 5 → 초월 */")
sub("const chEuCost = (lv) => 10 + lv;", "10 + lv;", "10 + 2 * lv;   /* c1082: 단계마다 +2 (10 · 12 · … · 28) */")

# 배너 — 신화가 안 나오니 그림 · 글도 맞춘다
sub("""${n === 10 ? '<i class="bdg">전설 확정</i>' : ''}""", """${n === 10 ? '<i class="bdg">전설 확정</i>' : ''}""", """${n === 10 ? `<i class="bdg">${Math.round((1 - CH_SP_COST[10] / (CH_SP_COST[1] * 10)) * 100)}% 할인</i>` : ''}""")
subs("chWpImg(sk[0], 2, 52)", [("<span>신화 확정</span>", "<span>전설 확정</span>"), ("chWpImg(sk[0], 2, 52)}</span><span class=\"gcd c0\">${chWpImg(sk[1], 3, 60)}</span><span class=\"gcd c2\">${chWpImg(sk[2], 2, 52)", "chWpImg(sk[0], 1, 52)}</span><span class=\"gcd c0\">${chWpImg(sk[1], 2, 60)}</span><span class=\"gcd c2\">${chWpImg(sk[2], 1, 52)")])
sub("chWpImg(lk[0], 3, 64)", "chWpImg(lk[0], 3, 64)}</span><span class=\"gcd c2\">${chWpImg(lk[1], 3, 64)", "chWpImg(lk[0], 2, 64)}</span><span class=\"gcd c2\">${chWpImg(lk[1], 2, 64)")

# 강화 되돌리기 버튼
rep("#outg .eh2 .up1:disabled{background:#3a4250;box-shadow:none;color:#8a93a3}",
    "#outg .eh2 .up1:disabled{background:#3a4250;box-shadow:none;color:#8a93a3}#outg .eh2 .ubr{display:flex;gap:8px}#outg .eh2 .ubr .up1{flex:1;width:auto;min-width:0}#outg .eh2 .rs1{flex:none;width:84px;height:50px;border:0;border-radius:14px;background:linear-gradient(#5a6578,#3d4656);box-shadow:0 3px 0 #252c38;font:900 14px system-ui;color:#e8ecf2;line-height:1.15}#outg .eh2 .rs1.on{background:linear-gradient(#ff7a7a,#d8344a);box-shadow:0 3px 0 #7a1424;color:#fff}#outg .eh2 .rs1:disabled{background:#2c333f;box-shadow:none;color:#6a7384}")
sub("openSheet(`<div class=\"eh2\">${head}", "${upb}</div></div>`", "<div class=\"ubr\">${upb}<button class=\"rs1\" data-eur=\"1\" ${chEuSpent(ehSel) ? '' : 'disabled data-why=\"되돌릴 강화가 없습니다\"'}>되돌리기</button></div></div></div>`")
sub("const id = b.dataset.eu; if (!id) return; const L = chEu(id), c = chEuCost(L);", "const id = b.dataset.eu; if (!id) return;",
    """if (b.dataset.eur) {   /* c1082: 강화 되돌리기 — 한 번 더 눌러야 된다 */
            if (!b.classList.contains('on')) { b.classList.add('on'); b.textContent = '한 번 더'; setTimeout(() => { if (b.isConnected) { b.classList.remove('on'); b.textContent = '되돌리기'; } }, 3000); return; }
            const r = chEuSpent(ehSel); if (!r) return; CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ehSel] = have(ehSel) + r; for (const u of CH_EU[ehSel]) if (CH_SV.eu) delete CH_SV.eu[u.id]; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } ehSheet();
            const hv = sheet && sheet.querySelector('.ehw span.on b'); if (hv) { chTip(hv, '강화제 +' + r); if (hv.animate) hv.animate([{ transform: 'scale(1.8)', color: '#5fd38f' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 600, easing: 'ease-out' }); } return; }
          const id = b.dataset.eu; if (!id) return;""")
rep("  const chEuLin = (id, a, b) =>", "  const chEuSpent = (k) => (CH_EU[k] || []).reduce((s, u) => { let t = 0; for (let l = 0; l < chEu(u.id); l++) t += chEuCost(l); return s + t; }, 0);   /* c1082: 그 무기에 쓴 강화제 (되돌리기) */\n  const chEuLin = (id, a, b) =>")

pathlib.Path('c1082_patch.py').write_text('C1082_R = ' + repr(R) + '\n')
print(len(R))
