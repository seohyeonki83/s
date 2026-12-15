import pathlib
s = pathlib.Path('c1369.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("tip = tipN ? `<div class=\"ehtip\" style=\"", "tip = tipN ? `<style>@keyframes ehTipB{0%,100%{filter:brightness(1);box-shadow:0 3px 10px rgba(0,0,0,.45)}50%{filter:brightness(1.4);box-shadow:0 0 20px 5px rgba(255,225,100,.95)}}</style><div class=\"ehtip\" style=\"animation:ehTipB .9s ease-in-out infinite; /* c1370: 밝게 깜빡 */")
import pathlib; pathlib.Path('c1370_patch.py').write_text('C1370_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
