import pathlib
s = pathlib.Path('c1610.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("n = Math.floor(n0 * 4 / 3) + (Math.random() < (n0 * 4 / 3) % 1 ? 1 : 0);   /* c738: 3분의 1 더 */",
    "n = tcH(B) ? (Math.random() < 0.3 ? 1 + Math.floor(Math.random() * 2) : 0) /* c1611: 타입 C 집 = 30% 확률로 강화제 박스 1~2개 */ : Math.floor(n0 * 4 / 3) + (Math.random() < (n0 * 4 / 3) % 1 ? 1 : 0);   /* c738: 3분의 1 더 */")
rep("""(sec >= 0 ? '<span style="margin-left:10px;opacity:.85">' + sec + '초</span>' : '') /* c1607: 판 시간 (표시만) */""",
    """(sec >= 0 ? '<span style="margin-left:14px;padding:2px 9px;border-radius:9px;background:rgba(0,0,0,.45);font-weight:800;font-size:1.25em;color:#fff">⏱ ' + sec + '초</span>' : '') /* c1607: 판 시간 (표시만) · c1611: 크게 · 따로 보이게 */""")
pathlib.Path('c1611_patch.py').write_text('C1611_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
