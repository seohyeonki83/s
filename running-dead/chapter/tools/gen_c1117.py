import pathlib
s = pathlib.Path('c1116.mjs').read_text()
R = []
def line(pred, fn):
    L = [l for l in s.split('\n') if pred(l)]
    assert len(L) == 1, len(L)
    n = fn(L[0]); assert n != L[0]; R.append((L[0], n))
line(lambda l: l.startswith("  const chWpnMax = () => 10;   /* c1112"), lambda l: l.replace("() => 10;   /* c1112: 다시 10단계 ·", "() => 8;   /* c1117: 다시 8단계 · c1112: 10단계 ·"))
line(lambda l: l.startswith("  const lvW = (k) => CHAPTER ? lv(k) : lv(k);"), lambda l: l.replace("CHAPTER ? lv(k) : lv(k);   /* c1112: 10단계라 그대로 ·", "CHAPTER ? lv(k) * 10 / 8 : lv(k);   /* c1117: 다시 8단계 → 10단계 수치 ·"))
line(lambda l: "CH_STAT[k] = (n) => f(Math.min(10, n)); } if (CH_SHORT[k]) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(Math.min(10, n)); } }" in l, lambda l: l.replace("f(Math.min(10, n))", "f(Math.min(10, n * 10 / 8))"))
line(lambda l: "CH_STAT[k] = (n) => f(Math.min(10, n)); }   /* c1108: 무기" in l, lambda l: l.replace("f(Math.min(10, n))", "f(Math.min(10, n * 10 / 8))"))
line(lambda l: l.startswith("  const chStarsK = (k, n) =>"), lambda l: l.replace("CHAPTER && n > 5 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 5)}</span>` /* c1112: 다시 흰 ★5 · 빨간 ★5 */", "CHAPTER && n > 4 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 4)}</span>` /* c1117: 다시 흰 ★4 · 빨간 ★4 */"))
pathlib.Path('c1117_patch.py').write_text('C1117_R = ' + repr(R) + '\n'); print('GEN_OK')
