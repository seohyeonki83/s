import pathlib, re
s = pathlib.Path('c1056.mjs').read_text()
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

# c1057: 스테이지 2도 A형 — 1~4 모두 같은 판 (난이도만 다르다) · 보스 체력 +15%
rep("const chBossI = (n, d) => n === 2 ?", "const CH_B_STG = 0;   /* c1057: Type B 스테이지 없음 (2도 A형) */\n  const chBossI = (n, d) => n === CH_B_STG ?")
rep("const chClrText = (d, n = CH_STG) => n === 2 ?", "const chClrText = (d, n = CH_STG) => n === CH_B_STG ?")
rep("const chMisTxt = (d, i, n = CH_STG) => { if (n === 2) {", "const chMisTxt = (d, i, n = CH_STG) => { if (n === CH_B_STG) {")
rep("bo = n !== 2 || d === 'h';", "bo = n !== CH_B_STG || d === 'h';")
rep("(CH_STG === 2 ? '메인 기지", "(CH_STG === CH_B_STG ? '메인 기지")
rep("const CH_TYPEB = CH_RUN && CH_STG === 2;", "const CH_TYPEB = CH_RUN && CH_STG === CH_B_STG;")
rep("const chUnlocked = (st, d) => st <= 2 /* c1015: 만든 타입은 바로 */ || (", "const chUnlocked = (st, d) => (")
subs("const chMisChest = (n, d) =>", [("n === 1 && d === 'e' ? 8", "d === 'e' ? 8"), ("n === 1 && d === 'n' ? 10", "d === 'n' ? 10"), ("n === 1 && d === 'h' ? 15", "d === 'h' ? 15"), ("chMisAlly = (n, d) => n === 1 && d === 'e' ? 50", "chMisAlly = (n, d) => d === 'e' ? 50"), ("n === 1 && d === 'n' ? 70", "d === 'n' ? 70"), ("n === 1 && d === 'h' ? 80", "d === 'h' ? 80")])
rep("2: '모든 병력은 북쪽 군사기지에서 나온다. 검문소를 넘어 기지 한가운데까지 밀고 들어가라. 그곳이 무너지면 군은 머리를 잃는다.'",
    "2: '모든 병력은 북쪽 군사기지에서 나온다. 기지로 가는 길목의 도시를 삼키고, 막아서는 군대를 무너뜨려라.'", 2)
rep("car.hpK *= CH_SK;   /* c1007:", "car.hpK *= CH_SK * 1.15 /* c1057: 보스 체력 15% ↑ */;   /* c1007:")

pathlib.Path('c1057_patch.py').write_text('C1057_R = ' + repr(R) + '\n')
print(len(R))
