import pathlib
s = pathlib.Path('c633.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c634: 감염시키는 시간 — 나 5% · 동료 10% 더 짧게
rep("* (CHAPTER ? (z === me ? 0.9 : 0.94) : 1);   /* c453: 동료 6% · c452: 나 10% 짧게 */", "* (CHAPTER ? (z === me ? 0.9 * 0.95 : 0.94 * 0.9) : 1);   /* c634: 나 5% · 동료 10% 더 */   /* c453: 동료 6% · c452: 나 10% 짧게 */")
rep("const myBiteLen = (n = up.bite) => INFECT / MY_INFECT * biteK(n) * (CHAPTER ? 0.9 : 1);", "const myBiteLen = (n = up.bite) => INFECT / MY_INFECT * biteK(n) * (CHAPTER ? 0.9 * 0.95 : 1);   /* c634 */")
pathlib.Path('c634_patch.py').write_text('C634_R = ' + repr(R) + '\n')
print(len(R))
