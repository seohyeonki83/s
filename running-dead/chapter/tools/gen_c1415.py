import pathlib
s = pathlib.Path('c1414.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep(", G = chLimMakeG(T, null, CH_TB_SQ_P)", ", G = chTbMakeG(T, CH_TB_SQ_P)")
rep("  function chTbSquad() {", """  function chTbMakeG(T, P) {                    // c1415: 진압대 한 팀 — 한계 도전 그룹과 같지만 1종류만으로도 짤 수 있다 (1 ~ 3종) · 점수 상한을 넘지 않는 한 채운다
    for (let t = 0; ; t++) { const n = 1 + Math.floor(Math.random() * 3), sh = T.slice(); for (let i = sh.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [sh[i], sh[j]] = [sh[j], sh[i]]; } const ts = sh.slice(0, n);   /* 고르게 섞기 */
      let sc = ts.reduce((a, k) => a + CH_LIM_SC[k], 0); if (sc > P && t < 500) continue;
      const u = ts.slice(); for (;;) { const ok = ts.filter((k) => sc + CH_LIM_SC[k] <= P); if (!ok.length) break; const k = ok[Math.floor(Math.random() * ok.length)]; u.push(k); sc += CH_LIM_SC[k]; }
      return { u: u.sort(() => Math.random() - 0.5), s: sc }; }
  }
  function chTbSquad() {""")
import pathlib; pathlib.Path('c1415_patch.py').write_text('C1415_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
