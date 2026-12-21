import pathlib
s = pathlib.Path('c1638.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep(".bdc.sp{border-color:#ffd34d;background:#231c08}", ".bdc.sp{border-color:#ffd34d;background:#231c08}\n.bdc.sp.spop{animation:spop .75s cubic-bezier(.2,1.6,.4,1);z-index:9}\n@keyframes spop{0%{transform:scale(1);filter:none}25%{transform:scale(1.9);filter:drop-shadow(0 0 10px #fff3a0) drop-shadow(0 0 22px #ffd34d) brightness(1.8)}50%{transform:scale(0.85);filter:drop-shadow(0 0 8px #ffd34d) brightness(1.3)}75%{transform:scale(1.15);filter:drop-shadow(0 0 5px #ffd34d)}100%{transform:scale(1);filter:none}}   /* c1639: 칸을 누를 때마다 어려움 보상이 빛나며 팡 */")
rep("if (bq) { brPick(bq.dataset.bk, bq.dataset.bq); return; }", "if (bq) { const bk = bq.dataset.bk; brPick(bk, bq.dataset.bq); { const sq = ov.querySelector(`.bdc.sp[data-bk=\"${bk}\"]`); if (sq) { sq.classList.remove('spop'); void sq.offsetWidth; sq.classList.add('spop'); setTimeout(() => sq.classList.remove('spop'), 800); } } return; }   /* c1639: 깨든 안 깨든 누를 때마다 */")
pathlib.Path('c1639_patch.py').write_text('C1639_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
