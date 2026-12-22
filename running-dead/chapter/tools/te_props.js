  const CH_TE_PROP = {   // c1642: 타입 E — 길거리 소품 대도시판 (크기 · 부딪힘 · 내구는 그대로, 그림만)
    lamp:    (g, w, h) => { chPole(g, 36, 318, 36, 30, 6, '#3a3f47'); chBx(g, 27, 306, 18, 20, '#2f343c'); chBx(g, 8, 16, 74, 11, '#2f343c'); chFl(g, 11, 27, 24, 6, '#eaf5ff'); chFl(g, 55, 27, 24, 6, '#eaf5ff'); },   // 가는 기둥 · 양쪽으로 뻗은 납작한 등
    bench:   (g, w, h) => { chFl(g, 32, 14, 6, 36, '#4a4f5c'); chFl(g, 154, 14, 6, 36, '#4a4f5c'); chBx(g, 22, 12, 148, 11, '#b07a45'); chBx(g, 18, 62, 24, 34, '#a3a8ad'); chBx(g, 150, 62, 24, 34, '#a3a8ad'); chBx(g, 10, 48, 172, 15, '#bd8650'); },   // 콘크리트 다리 · 원목 앉는 판 · 등받이 한 줄
    bin:     (g, w, h) => { chBx(g, 16, 24, 45, 70, '#c5cacf'); chFl(g, 16, 60, 45, 10, '#2fa39a'); chBx(g, 11, 10, 55, 15, '#3a3f47'); chFl(g, 27, 32, 23, 8, '#22262c'); },   // 스테인리스 통 · 청록 띠
    planter: (g, w, h) => { chDot(g, 45, 36, 28, '#3f8a4a'); g.beginPath(); g.arc(37, 28, 11, 0, 6.283); g.fillStyle = '#57a35d'; g.fill(); chBx(g, 12, 60, 66, 42, '#bcc1c6'); chFl(g, 12, 60, 66, 8, '#9aa0a5'); },   // 콘크리트 화분 · 둥글게 다듬은 나무
    booth:   (g, w, h) => { chBx(g, 22, 236, 78, 14, '#3a3f47'); chBx(g, 30, 22, 62, 216, '#2a2e35'); chFl(g, 38, 36, 46, 112, '#5cc6df'); chFl(g, 44, 44, 34, 28, '#eaf5ff'); for (const y of [82, 96, 110, 124]) chFl(g, 44, y, y % 28 ? 34 : 22, 6, '#eaf5ff'); chFl(g, 38, 160, 46, 30, '#3a404a'); chDot(g, 61, 175, 7, '#5cc6df'); },   // 안내 키오스크 (화면)
  };
  if (CH_TYPEE) for (const k in CH_TE_PROP) CH_PROP_OUT[k].draw = CH_TE_PROP[k];
