import pathlib
s = pathlib.Path('c657.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c658: 스테이지 1 쉬움 동료 미션은 50마리 그대로
rep("chMisAlly = (n, d) => n === 1 && d === 'e' ? 100   /* c656 */", "chMisAlly = (n, d) => n === 1 && d === 'e' ? 50   /* c658 */")
pathlib.Path('c658_patch.py').write_text('C658_R = ' + repr(R) + '\n')
print(len(R))
