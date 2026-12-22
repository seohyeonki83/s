import pathlib
s = pathlib.Path('c1642.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def span(a, b):   # a에서 시작해 그 뒤 첫 b까지 (원문 그대로)
    assert s.count(a) == 1, (s.count(a), a[:90])
    i = s.index(a); return s[i:s.index(b, i) + len(b)]

# ── c1643 ──
# 1) 지도: 튜토리얼 칸에서 1스테이지 세 갈래로 다 이어진다 (전에는 가운데 줄로만 선이 갔다)
rep("s += ln(88, mid, gl(1), LY[1], B.pk[1] !== undefined ? 'done' : 'next');",
    "for (const l of B.col[1].L) s += ln(88, mid, gl(1), LY[l], B.pk[1] === l ? 'done' : B.pk[1] === undefined ? 'next' : 'dim');   /* c1643: 튜토리얼에서 1스테이지 갈래마다 선 */")

# 2) 이미 있는 지도 — 1스테이지가 한 줄이던 옛 지도: 아직 한 번도 안 들어갔으면 새 규칙(세 갈래)으로 다시 깐다 (들어갔던 지도는 고른 길이 있어서 그대로)
rep("pk: {}, got: {}, last: '1_1' }; };", "pk: {}, got: {}, last: '1_1', gv: 1 /* c1643 */ }; };")
a = "    return CH_SV.br; };"
rep(a, """    if (!(CH_SV.br.gv >= 1)) { const B = CH_SV.br;   /* c1643: 1스테이지가 한 줄이던 옛 지도 — 아직 한 번도 안 들어갔으면 새 규칙(세 갈래)으로 다시 깐다 */
      if (B.col[1].L.length < CH_BR_L1.length && !Object.keys(B.pk).length && !Object.keys(B.got).some((k) => B.got[k]) && !Object.keys(CH_SV.clr).some((k) => k.startsWith('b' + B.ch + '_'))) CH_SV.br = chBrGen(B.ch);
      CH_SV.br.gv = 1; chSave(); }
""" + a)
rep("const col = [null, { L: [0, 1, 2] /* c1640: 1스테이지부터 3갈래 (튜토리얼 다음 바로) */ }], E = {};",
    "const col = [null, { L: CH_BR_L1.slice() /* c1640: 1스테이지부터 3갈래 (튜토리얼 다음 바로) */ }], E = {};")
a = "  const chBrGen = (ch) => {"
rep(a, "  const CH_BR_L1 = [0, 1, 2];   /* c1643: 1스테이지 갈래 (옛 지도 판별도 이걸 본다) */\n" + a)

# 3) 칸을 누를 때 어려움 보상 강조 — 캐릭터도 제자리에서 (그림 한가운데 기준) · 반짝임 시간 절반 · 약하게 · 전체 시간 짧게
DUR, PK = 0.5, 1.5                      # 전체 시간(초) · 가장 커질 때 배율  (전: 0.75초 · 1.9배)
G0 = "drop-shadow(0 0 0 rgba(255,211,77,0)) brightness(1)"; G1 = "drop-shadow(0 0 4px #ffd34d) brightness(1.2)"   # 반짝임 (전: 5px + 11px · 밝기 1.4)
SH = "drop-shadow(0 2px 3px rgba(0,0,0,.7)) "; TR = "translate(-50%,-54%) "
assert s.count("transform:" + TR.strip() + ";pointer-events:none;filter:" + SH.strip() + ";z-index:2}") == 1   # 캐릭터 그림의 제자리 값과 같은지
def kf(nm, t, f):   # 반짝임은 0 → 22% → 30%에서 끝 (0.15초 — 전 0.3초의 절반)
    sc = lambda v: "transform:" + t + "scale(" + str(v) + ")"
    return "@keyframes " + nm + "{0%{" + sc(1) + ";filter:" + f + G0 + "}22%{" + sc(PK) + ";filter:" + f + G1 + "}30%{filter:" + f + G0 + "}55%{" + sc(0.94) + "}80%{" + sc(1.04) + "}100%{" + sc(1) + ";filter:" + f + G0 + "}}"
rep("animation:spop .75s cubic-bezier(.2,1.6,.4,1)}", "animation:spop " + str(DUR) + "s cubic-bezier(.2,1.6,.4,1)}.bdc.sp.spop .ic.chb{animation-name:spopc}")
rep(span("@keyframes spop{", "100%{scale:1;filter:none}}"), kf('spop', '', '') + kf('spopc', TR, SH))   # 캐릭터 = 같은 연출 · 제자리 옮김 값(가운데 맞춤)을 그대로 품는다
rep("setTimeout(() => sq.classList.remove('spop'), 800)", "setTimeout(() => sq.classList.remove('spop'), " + str(int(DUR * 1000) + 50) + ")")
# 위쪽 '보상' 줄의 스페셜 글자 — 가운데 기준 · 약하게 · 짧게 (전: 왼쪽 기준 · 0.8초 · 1.35배)
rep("animation:spc .8s cubic-bezier(.2,1.6,.4,1);transform-origin:left center}", "animation:spc .45s cubic-bezier(.2,1.6,.4,1);transform-origin:center}")
rep(span("@keyframes spc{", "100%{transform:scale(1);filter:none}}"),
    "@keyframes spc{0%{transform:scale(1);filter:" + G0 + "}28%{transform:scale(1.1);filter:" + G1 + "}45%{filter:" + G0 + "}60%{transform:scale(.98)}100%{transform:scale(1);filter:" + G0 + "}}")

# 4) 타입 C — 군수공장에서 군사 로봇이 나올 차례마다 절반은 군인이 대신
a = "  const CH_TC_FCD = 50;"
rep(a, "  const CH_TC_RSOL = 0.5;   /* c1643: 군수공장 출동 — 군사 로봇 자리에 군인이 대신 나올 확률 */\n" + a)
a = "F.forEach((t, i) => { const [x, z] = chTcPut(M, i, F.length); hunt(t === 'tr' ? chTcTrainee(x, z)"
rep(a, "F.forEach((t, i) => { if (t === 'robot' && Math.random() < CH_TC_RSOL) t = 'soldier';   /* c1643 */ const [x, z] = chTcPut(M, i, F.length); hunt(t === 'tr' ? chTcTrainee(x, z)")

pathlib.Path('c1643_patch.py').write_text('C1643_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
