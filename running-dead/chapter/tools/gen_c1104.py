import pathlib
s = pathlib.Path('c1103.mjs').read_text()
A = "(0.7 + 0.8 * Math.max(0, Math.min(10, n)) / 10);   /* c1087: 내 인지거리의 70% (0단계) → 150% (10단계) */"
assert s.count(A) == 1
R = [(A, "(0.556 + 0.944 * Math.max(0, Math.min(10, n)) / 10);   /* c1104: 처음 4칸 (인지거리 7.2의 55.6%) → 10단계 150% 그대로 */   /* c1087: 내 인지거리의 70% (0단계) → 150% (10단계) */")]
pathlib.Path('c1104_patch.py').write_text('C1104_R = ' + repr(R) + '\n'); print('GEN_OK')
