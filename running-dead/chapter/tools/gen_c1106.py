import pathlib
s = pathlib.Path('c1105.mjs').read_text()
A = "(0.556 + 0.944 * Math.max(0, Math.min(10, n)) / 10);   /* c1104: 처음 4칸 (인지거리 7.2의 55.6%) → 10단계 150% 그대로 */"
assert s.count(A) == 1
R = [(A, "(0.4167 + 1.0833 * Math.max(0, Math.min(10, n)) / 10);   /* c1106: 처음 3칸 (4칸에서 25% 줄임 · 인지거리 7.2의 41.7%) → 10단계 150% 그대로 */   /* c1104: 처음 4칸 */")]
pathlib.Path('c1106_patch.py').write_text('C1106_R = ' + repr(R) + '\n'); print('GEN_OK')
