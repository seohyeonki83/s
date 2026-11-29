import pathlib
s = pathlib.Path('c647.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c648: 이미 받은 서브 미션은 판 시작부터 노란색(달성) — 달성 연출 없음 · 져도 취소 X 없음. 1-쉬움 보물상자 10 → 11개
rep("const chMis = [{ done: false }, { done: false }];", "const chMis = [0, 1].map((i) => { const p = CH_RUN && !!(CH_SV.sub || {})[CH_STG + CH_DIF + i]; return { done: p, shown: p, prev: p }; });   /* c648: 이미 받은 미션은 처음부터 달성 */")
rep("const dn = chMis[i].done, cx = lost && dn;", "const dn = chMis[i].done, cx = lost && dn && !chMis[i].prev;   /* c648 */")
rep("const ch = chMisChest(CH_STG, CH_DIF); if (ch) return `보물상자 ${Math.min(ch, chChestN)}/${ch}`;", "const ch = chMisChest(CH_STG, CH_DIF); if (ch) return `보물상자 ${chMis[0].done ? ch : Math.min(ch, chChestN)}/${ch}`;")
rep("chMisChest = (n, d) => n === 1 && d === 'e' ? 10   /* c647 · c643 */ :", "chMisChest = (n, d) => n === 1 && d === 'e' ? 11   /* c648 · c647 · c643 */ :")
pathlib.Path('c648_patch.py').write_text('C648_R = ' + repr(R) + '\n')
print(len(R))
