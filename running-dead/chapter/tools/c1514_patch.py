C1514_R = [('const chUpCost = (k) => CH_UP_COST + chUpRound();', 'const chUpCost = (k) => CH_UP_COST + Math.floor(chUpRound() / 2) /* c1514: 레벨 2마다 +1 (50 · 50 · 51 · 51 …) */;')]
