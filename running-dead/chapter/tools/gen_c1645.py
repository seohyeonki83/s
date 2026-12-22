import pathlib
s = pathlib.Path('c1644.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
def line(start, f):
    L = [l for l in s.split('\n') if l.startswith(start)]; assert len(L) == 1, (len(L), start); new = f(L[0]); assert new != L[0], start; rep(L[0], new)
def sub(l, *prs):
    for a, b in prs: assert l.count(a) >= 1, a[:90]; l = l.replace(a, b)
    return l

# ── c1645: 난이도 둘 (보통 = 전의 쉬움 · 어려움). 전의 보통('n')은 판에서 빠지고 수치 표에만 남는다 (다시 부르려면 CH_DIFS · CH_DIF_NM에 넣는다) ──
rep("  const CH_DIF_NM = { e: '쉬움', n: '보통', h: '어려움' };", """  const CH_DIFS = ['e', 'h'], CH_DIF_NM = { e: '보통', h: '어려움' };   /* c1645: 쓰는 난이도 둘 — e = 전의 쉬움. 전의 보통(n)은 아래 수치 표들에 n 칸으로만 남아 있다 */""")
E = "['e', 'n', 'h']"
i0 = s.count(E); assert i0 >= 12, i0
# 한 줄에 다른 수정이 겹치지 않는 목록들 (줄 통째로)
for ln in s.split('\n'):
    if E not in ln or ln.startswith('  const chUnlocked') or ln.startswith('  const chBrDefD') or 'CH_FUND = {' in ln or 'if (false) h +=' in ln: continue
    assert s.count(ln) == 1, ln[:80]; rep(ln, ln.replace(E, 'CH_DIFS'))
line('  const chUnlocked = ', lambda l: "  const chUnlocked = (st, d) => (st === 1 || CH_DIFS.some((q) => CH_SV.clr[(st - 1) + q])) && (d === 'e' || CH_SV.clr[st + 'e']);")
rep("d === 'n' ? '쉬움을 클리어하면 열려' : '보통을 클리어하면 열려';", "'보통을 클리어하면 열려';")
rep("return d === 'e' || chBrC(k, d === 'n' ? 'e' : 'n'); };", "return d === 'e' || chBrC(k, 'e'); };")
rep("return d === 'n' ? '쉬움을 클리어하면 열려요' : '보통을 클리어하면 열려요'; };", "return '보통을 클리어하면 열려요'; };")
line('  const chBrDefD = ', lambda l: sub(l, (E, 'CH_DIFS'), ("['h', 'n', 'e']", "['h', 'e']")))
line("    const defD = (n) => ", lambda l: sub(l, ("['h', 'n', 'e']", "['h', 'e']")))
line("      if (false) h += ", lambda l: sub(l, (E, 'CH_DIFS'), ("{ e: '쉬', n: '보', h: '어' }", "{ e: '보', h: '어' }")))
for k in ('1', '2', '3'):
    L = [l for l in s.split('\n') if f'class="nd tbn" data-tb="{k}"' in l and 'if (false)' not in l]
    for l in L:
        new = l.replace("['e', 'n', 'h', 'g']", "[...CH_DIFS, 'g']").replace("{ e: '쉬', n: '보', h: '어', g: '무' }", "{ e: '보', h: '어', g: '무' }"); assert new != l; rep(l, new)

# 보상 — 전의 보통 몫을 반씩 나눠 얹는다. 그 칸의 전의 보통을 이미 깬 저장은 이미 받은 몫이라 안 얹는다 · 대보스 칸은 처음부터 어려움뿐이라 그대로
a = "  const chMisNeed = (key) =>"
rep(a, """  const CH_FUND_G = { e: 30, n: 50, h: 80 };   /* 성장 기금 — 처음 깰 때마다 보석 */
  const chHalfK = (S, key, t = '') => key.slice(-1) === 'n' || /^b\\d+_9_/.test(key) || S[key.slice(0, -1) + 'n' + t] ? 0 : 0.5;   /* c1645: 빠진 난이도(n) 보상에서 얹을 몫 · key = 칸 + 난이도 */
  const chClrRw = (key) => { const d = key.slice(-1), k = chHalfK(CH_SV.clr || {}, key), f = (T) => (T[d] || 0) + T.n * k; return { g: f(CH_CLR_G), gem: f(CH_GEM_CLR), fund: f(CH_FUND_G), tp: CH_TP_CLR * (1 + k) }; };   /* 첫 클리어 */
  const chSubRw1 = (key, t) => { const d = key.slice(-1), k = chHalfK(CH_SV.sub || {}, key, t); return { g: CH_SUB_G * (1 + k), gem: CH_GEM_SUB * (1 + k), tp: chTpSub(0, d) + chTpSub(0, 'n') * k }; };   /* 서브 미션 반쪽 (t = '0' · '1') */
  const chSubRw = (key) => { const S = CH_SV.sub || {}, all = S[key + '0'] && S[key + '1'], o = { g: 0, gem: 0, tp: 0 }; for (const t of ['0', '1']) if (all || !S[key + t]) { const r = chSubRw1(key, t); for (const q in o) o[q] += r[q]; } return o; };   /* 아직 받을 몫 (다 받았으면 전체 — 표시용) */
  const chRunKey = () => CH_BR ? chBrK(CH_BR.k) + CH_DIF : (CH_TB ? 'tb' : CH_STG) + CH_DIF;
  if (!CH_SV.d2) {   /* c1645: 난이도 셋 → 둘 — 이미 깬 칸에 얹힌 몫을 한 번 준다 (특성 포인트는 기록으로 세니까 저절로) */
    for (const k of Object.keys(CH_SV.clr || {})) if (CH_SV.clr[k] && chHalfK(CH_SV.clr, k)) { CH_SV.genes += CH_CLR_G.n / 2; CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_CLR.n / 2 + (CH_SV.shop && CH_SV.shop.fund ? CH_FUND_G.n / 2 : 0); }
    for (const k of Object.keys(CH_SV.sub || {})) if (CH_SV.sub[k] && chHalfK(CH_SV.sub, k.slice(0, -1), k.slice(-1))) { CH_SV.genes += CH_SUB_G / 2; CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_SUB / 2; }
    CH_SV.d2 = 1; chSave(); }
""" + a)
line('  const chTpAll = ', lambda l: sub(l, ("CH_TP_CLR * Object.keys(CH_SV.clr || {}).length", "Object.keys(CH_SV.clr || {}).reduce((t, k) => t + chClrRw(k).tp, 0) /* c1645 */"), ("t + chTpSub(parseInt(k, 10), (k.match(/[enh]/) || ['e'])[0])", "t + chSubRw1(k.slice(0, -1), k.slice(-1)).tp")))
rep("      const g = CH_CLR_G[d], got = cleared(key);", "      const cr = chClrRw(key), got = cleared(key);")
rep("${CH_GENE_I()}${g} · ${CH_TP_I(14)}${CH_TP_CLR} · ${CH_GEM_I(14)}${CH_GEM_CLR[d]}", "${CH_GENE_I()}${cr.g} · ${CH_TP_I(14)}${cr.tp} · ${CH_GEM_I(14)}${cr.gem}")
rep("${CH_GENE_I()}${CH_CLR_G[d]} · ${CH_TP_I(14)}${CH_TP_CLR} · ${CH_GEM_I(14)}${CH_GEM_CLR[d]}", "${CH_GENE_I()}${chClrRw(key).g} · ${CH_TP_I(14)}${chClrRw(key).tp} · ${CH_GEM_I(14)}${chClrRw(key).gem}")
rep("${CH_GENE_I()}${CH_SUB_G * m} · ${CH_TP_I(14)}${chTpSub(n, d) * m} · ${CH_GEM_I(14)}${CH_GEM_SUB * m}", "${CH_GENE_I()}${chSubRw(key).g} · ${CH_TP_I(14)}${chSubRw(key).tp} · ${CH_GEM_I(14)}${chSubRw(key).gem}", 2)
# 결과 창
C = [("const g = CH_CLR_G[CH_DIF]; add += g;", "const cr = chClrRw(key), g = cr.g; add += g;"), ("' 첫 클리어 · ✦+' + CH_TP_CLR + ' · 💎+' + CH_GEM_CLR[CH_DIF]", "' 첫 클리어 · ✦+' + cr.tp + ' · 💎+' + cr.gem"), ("(CH_SV.gem || 0) + CH_GEM_CLR[CH_DIF];", "(CH_SV.gem || 0) + cr.gem;")]
G = [("add += CH_SUB_G * nd;", "const sr = chSubRw(key); add += sr.g;"), ("chTpSub(CH_STG) * nd + ' · 💎+' + CH_GEM_SUB * nd, CH_SUB_G * nd, true", "sr.tp + ' · 💎+' + sr.gem, sr.g, true"), ("(CH_SV.gem || 0) + CH_GEM_SUB * nd;", "(CH_SV.gem || 0) + sr.gem;")]
n = 0
for l in s.split('\n'):
    if 'const g = CH_CLR_G[CH_DIF]; add += g;' in l: rep(l, sub(l, *C)); n += 1
    elif 'add += CH_SUB_G * nd;' in l: rep(l, sub(l, *G)); n += 1
assert n == 4, n
rep("const fg = { e: 30, n: 50, h: 80 }[CH_DIF];", "const fg = chFundAdd;")
rep("chRunOver = true; paused = true; stopInput(); chFirstClr = false;", "chRunOver = true; paused = true; stopInput(); chFirstClr = false; const chFundAdd = chClrRw(chRunKey()).fund;")
line('    const CH_FUND = { e: 30', lambda l: sub(l, ("const CH_FUND = { e: 30, n: 50, h: 80 }, ", "const "), (E, 'CH_DIFS')))
rep("(쉬움 30 · 보통 50 · 어려움 80)", "(${CH_DIFS.map((q) => CH_DIF_NM[q] + ' ' + (CH_FUND_G[q] + CH_FUND_G.n / 2)).join(' · ')})")
rep("<br>쉬움 30 · 보통 50 · 어려움 80</small>", "<br>${CH_DIFS.map((q) => CH_DIF_NM[q] + ' ' + (CH_FUND_G[q] + CH_FUND_G.n / 2)).join(' · ')}</small>")
rep("if (CH_SV.clr[k] && CH_FUND[k.slice(-1)]) g += CH_FUND[k.slice(-1)];", "if (CH_SV.clr[k]) g += chClrRw(k).fund;")
# 판 안 서브 미션 표시
rep("const nd = chMisNeed(CH_STG + CH_DIF), got = !nd, el =", "const nd = chMisNeed(chRunKey()), got = !nd, sr = chSubRw(chRunKey()), el =")
rep("${got ? '' : '+'}${CH_SUB_G * (nd || 2)}<", "${got ? '' : '+'}${sr.g}<")
rep("fail = chMisBad(i), nd = chMisNeed(CH_STG + CH_DIF) || 2;", "fail = chMisBad(i), sr = chSubRw(chRunKey());")
rep("${CH_GENE_I(15)}${CH_SUB_G * nd}<", "${CH_GENE_I(15)}${sr.g}<")
rep("${CH_TP_I(14)}${chTpSub(CH_STG, CH_DIF) * nd}<", "${CH_TP_I(14)}${sr.tp}<")
rep("${CH_GEM_I(14)}${CH_GEM_SUB * nd}<", "${CH_GEM_I(14)}${sr.gem}<")

# ── 적 세기 — 맵 번호(1~4 되풀이)가 아니라 실제 스테이지 번호(챕터가 넘어가도 이어서)로 오른다. 타입 B는 전처럼 늘 1 ──
a = "  const chBrC = (k, d) =>"
rep(a, """  const CH_DIF_UP = { e: 0, n: 0.04, h: 0.06 };   /* c1645: 난이도마다 적 세기 더하기 (어려움 8% → 6%) */
  const CH_STG_UP = { a: 0.13, n: 4, b: 0.12 };   /* c1645: 스테이지마다 적 세기 — n스테이지까지 a씩 · 그 뒤 b씩 (더하기, 복리 아님) */
  const chStgNo = () => CH_BR && !CH_TB ? (chBrM().ch - 1) * 8 + Math.min(8, +CH_BR.k.split('_')[0]) : CH_STG;   /* 챕터마다 8칸 · 대보스 칸 = 8번째와 같은 세기 */
  const chStgUp = () => { const m = Math.max(0, chStgNo() - 1), k = CH_STG_UP.n - 1; return CH_STG_UP.a * Math.min(m, k) + CH_STG_UP.b * Math.max(0, m - k); };
""" + a)
rep("(1 + (0.13 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0)", "(1 + (chStgUp() /* c1645 */ + CH_DIF_UP[CH_DIF]")
rep("const b = 0.13 * Math.max(0, CH_STG - 1) + 0.04, d = CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0;", "const b = chStgUp() + 0.04, d = CH_DIF_UP[CH_DIF];")

pathlib.Path('c1645_patch.py').write_text('C1645_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
