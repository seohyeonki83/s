import pathlib
s = pathlib.Path('c1271.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
a = s.index("    const chP = (L, a, b) =>")
b = s.index("    };\n", s.index("    const CH_EU2 = {")) + len("    };\n")
blk = s[a:b]
rep(blk, "")
hoist = "\n".join(l[2:] if l.startswith("  ") else l for l in blk.rstrip("\n").split("\n")) + "   /* c1272: 판 안 무기 돋보기에서도 쓰려고 밖으로 */\n"
rep("  const chEuOpen = (k, i) =>", hoist + "  const chEuOpen = (k, i) =>")
# 판 안 무기 돋보기: 무기 강화 (등급마다 효과)
old = "`<div style=\"margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15)\"><div style=\"font:800 12px/1 var(--font);color:${col};margin-bottom:7px\">판 안 강화</div>"
new = "chWpEuBox(k, col) + " + old
rep(old, new)
rep("  function chWpInfo(k) {", """  const CH_EU_ONLY = new Set(['추가 유혹', '기계 유혹', '광적인 집착', '보스 유혹', '방전', '오작동', '오작동 유지', '끈적임', '새끼 번식', '포식', '흡혈', '치명타', '힐링', '피해 증가', '혼란', '덩치 범위 공격', '히드라 사거리', '덩치 힘', '히드라 회피']);
  function chWpEuBox(k, col) {   /* c1272: 판 안 무기 돋보기 — 지금 적용 중인 무기 강화 (등급마다 효과 한 줄) */
    if (!CH_EU[k] || !CH_EU2[k]) return '';
    const GN = ['고급', '전설', '신화', '초월'], GC = ['#4aa8ff', '#c06cff', '#ff5a5a', '#ffcc33'];
    const rows = CH_EU[k].map((u, i) => { if (!chEuOpen(k, i)) return ''; const L = chEu(u.id);
      return `<div style="display:flex;align-items:baseline;gap:8px;padding:3px 0"><span style="flex:none;font:800 12px/1.4 var(--font);color:${GC[i]}">${GN[i]}</span><span style="flex:1;color:#9aa6b8">${u.nm} ${L}단계</span><b style="color:#fff;font-weight:800;text-align:right">${CH_EU2[k][i].v(L)}</b></div>`; }).join('');
    return `<div style="margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)"><div style="font:800 12px/1 var(--font);color:${col};margin-bottom:5px">무기 강화</div>${rows || '<div style="color:#9aa6b8">일반 · 무기 강화 없음</div>'}</div>`;
  }
  function chWpInfo(k) {""")
rep("    const fix = chWpFix(k).map(", "    const fix = chWpFix(k).filter(([a]) => !CH_EU_ONLY.has(a) /* c1272: 무기 강화 칸으로 옮김 */).map(")
rep("R.push(['가득 충전', s(40 * (1 - bookCut()))]", "R.push(['가득 충전', s(50 /* c1272: c1267 50초 */ * (1 - bookCut()))]")
pathlib.Path('c1272_patch.py').write_text('C1272_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
