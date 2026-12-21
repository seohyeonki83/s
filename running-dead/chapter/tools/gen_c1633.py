import pathlib
s = pathlib.Path('c1632.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if ((on && !was) || (bad && !wasB)) { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } }",
    "if ((on && !was) || (bad && !wasB)) { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); clearTimeout(r.popT); r.popT = setTimeout(() => r.classList.remove('pop'), 1100); /* c1633: 연출은 한 번만 — 초 표시가 매초 다시 그려도 반복되지 않게 */ } }")
pathlib.Path('c1633_patch.py').write_text('C1633_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
