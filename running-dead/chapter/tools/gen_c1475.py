import pathlib, re
s = pathlib.Path('c1474.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
a = s.index("  let chFirstMixN = null;\n"); b = s.index("  function chOrange10() {")
rep(s[a:b], "")
rep(" if (chIsFirst()) chFirstMix(); }", " }")
pathlib.Path('c1475_patch.py').write_text('C1475_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
