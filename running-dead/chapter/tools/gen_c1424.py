import pathlib
s = pathlib.Path('c1423.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("#chtbt.bad{color:#ff6a6a}", "#chtbt.bad{color:#ff6a6a}#chtbt.hot{font-size:34px;color:#ff2424;text-shadow:0 0 12px rgba(255,20,0,0.95),0 2px 4px #000}#chtbt.hot .me{font-size:30px}#chtbt.hot .n{display:inline-block;animation:tbpop 0.5s cubic-bezier(.2,1.6,.4,1)}@keyframes tbpop{0%{transform:scale(1.9);color:#fff;text-shadow:0 0 26px #ff2a00,0 0 50px #ff2a00}45%{transform:scale(0.9)}100%{transform:scale(1)}}")
rep("r.innerHTML = '<span class=\"me\">💀</span><span>' + t + '</span>'; r.classList.toggle('bad', v <= 30);", "r.innerHTML = '<span class=\"me\">💀</span><span class=\"n\">' + t + '</span>'; r.classList.toggle('bad', v <= 30); r.classList.toggle('hot', v <= 15);   /* c1424: 15초부터 빨갛고 크게 — 초마다 팡 */")
import pathlib; pathlib.Path('c1424_patch.py').write_text('C1424_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
