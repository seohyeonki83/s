import pathlib
s = pathlib.Path('c664.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c665: 챕터 — 일시정지 버튼은 오른쪽 맨 아래 (미니맵 밑에서 내림)
rep("    el.style.top = `calc(${6 + MM_SH + 6}px + env(safe-area-inset-top, 0px))`; el.style.right = `calc(max(16px, env(safe-area-inset-right, 0px)) + ${dx}px)`;\n  }",
    "    el.style.top = `calc(${6 + MM_SH + 6}px + env(safe-area-inset-top, 0px))`; el.style.right = `calc(max(16px, env(safe-area-inset-right, 0px)) + ${dx}px)`;\n    if (CHAPTER && id === 'pause') { el.style.top = 'auto'; el.style.bottom = 'calc(10px + env(safe-area-inset-bottom, 0px))'; }   /* c665: 오른쪽 맨 아래 */\n  }")
pathlib.Path('c665_patch.py').write_text('C665_R = ' + repr(R) + '\n')
print(len(R))
