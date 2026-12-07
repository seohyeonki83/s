C1143_R = [('* (z.bombing ? 3 : 1); }', '* (z.bombing ? 5 /* c1143: 자폭 중 5배 */ : 1); }'), ('z.force = (z.force || 1) * 3; }', 'z.force = (z.force || 1) * 5 /* c1143: 자폭 중 5배 */; }')]
