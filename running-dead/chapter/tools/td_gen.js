  function chWorldGenD(M) {   /* c1627: 타입 D 기본 맵 — 목업 규칙 그대로 (판마다 랜덤). 갈래가 오른쪽 · 왼쪽으로 퍼지고 세로 줄이 중간에 끊겨 T자로 갈라짐 · 방 = 최대 3칸 (정사각 · 가로 · 세로 · ㄱ자 같은 비율) · 방 옆문 · 결전의 방 입구 = 아래 · 왼쪽 · 오른쪽 · 어느 길로 가도 방 5~7개 · 갇히는 곳 없음 */   /* c1614: 타입 D — 연구소 갈래 맵. 칸 한 개 = 보스 크기. 방 · 복도는 칸마다 네모 · 방과 복도 사이는 좁은 문 (부숴야 열린다) */
    const U = CH_TD_U, R = Math.random, ri = (n) => Math.floor(R() * n), chance = (p) => R() < p, pick = (a) => a[ri(a.length)];
    const D4 = { n: [0, 1], s: [0, -1], e: [1, 0], w: [-1, 0] }, opp = { n: 's', s: 'n', e: 'w', w: 'e' };
    const P = { SLOTS: 7, SW: 3, YT: 27, KMIN: 3, KMAX: 5, PROOM: 0.85, PBR: 0.35, RUNG0: 4, RUNG1: 3, PCUT: 0.8, LW: 2, PSIDE: 0.7 };
    // 방 모양 (dx,dy) — 정사각형 · 세로 · 가로 · ㄱ자
    /* 방 면적 = 최대 3칸 */
    const SH={ sq:[[0,0]], v2:[[0,0],[0,1]], v3:[[0,0],[0,1],[0,2]], h2:[[0,0],[1,0]], h3:[[0,0],[1,0],[2,0]],
      L1:[[0,0],[1,0],[0,1]], L2:[[0,0],[1,0],[1,1]], L3:[[0,0],[0,1],[1,1]], L4:[[1,0],[0,1],[1,1]] };
    const KIND={sq:'정사각',v2:'세로',v3:'세로',h2:'가로',h3:'가로'}; for(const k in SH) if(k[0]==='L') KIND[k]='ㄱ자';
    const BANDS=[[3,5],[7,9],[11,13],[15,17],[19,21],[23,25]], inBand=y=>BANDS.findIndex(([a,b])=>y>=a&&y<=b);   /* 방 줄 — 방은 이 줄 안에만, 갈래는 줄 사이 복도에서만 → 어느 길로 가도 줄마다 방 1개 */
    const SHW={sq:2,v2:2,v3:2,h2:2,h3:2,L1:1,L2:1,L3:1,L4:1};
    function make(){
      const occ=new Map(), K=(x,y)=>x+','+y, at=(x,y)=>occ.get(K(x,y)); const rooms=[], cols=[], hor=[], junc=[], sideEdges=[]; const q2s=q=>q+'';
      const put=(x,y,v)=>occ.set(K(x,y),v);
      const lane=s=>2+s*P.SW;
      const free=(x,y,ok)=>{ if(at(x,y)) return false; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const o=at(x+dx,y+dy); if(o&&!(ok&&ok(x+dx,y+dy,o))) return false; } return true; };
      const S0=Math.floor(P.SLOTS/2), X0=lane(S0); put(X0,0,{t:'start'}); const want=P.SLOTS;
      cols.push({s:S0,x:X0,y:1,prev:[X0,0],rooms:0,id:0}); const used=new Set([S0]);
      for(let y=1;y<P.YT;y++){
        for(const c of cols.slice()){ if(c.y!==y||c.done) continue;
          if(y>=P.YT-1){ // 마지막 칸 = 복도, 위가 결전방
            if(!free(c.x,y,(X,Y)=>X===c.prev[0]&&Y===c.prev[1])) return null; put(c.x,y,{t:'c',col:c.id}); c.done=true; c.top=[c.x,y]; continue; }
          let placed=false;
          // 방 놓기
          const bi=inBand(y); c.bd=c.bd||{}; if(bi>=0 && !c.bd[bi] && R()<P.PROOM){
            /* 종류 고르기 = 지금까지 제일 적게 나온 종류부터 (정사각 · 가로 · 세로 · ㄴ자 같은 비율) */
            const kc={}; for(const kd of ['정사각','가로','세로','ㄱ자']) kc[kd]=rooms.filter(Q=>KIND[Q.k]===kd).length+R()*0.5;
            const order=Object.keys(kc).sort((a,b)=>kc[a]-kc[b]);
            const tries=[]; for(const kd of order){ const ks=Object.keys(SH).filter(k=>KIND[k]===kd); for(let i=0;i<6;i++) tries.push(pick(ks)); }
            for(let tr=0;tr<tries.length&&!placed;tr++){
              let k=tries[tr]; const sh=SH[k], SS=new Set(sh.map(q=>q+''));
              const term=sh.filter(([u,v])=>[[1,0],[-1,0],[0,1],[0,-1]].filter(([a,b])=>SS.has((u+a)+','+(v+b))).length<=1);
              const bot=sh.filter(([u,v])=>!SS.has(u+','+(v-1))), top=sh.filter(([u,v])=>!SS.has(u+','+(v+1)));
              /* 들어가기 = 아래 문 또는 옆문 (복도가 방 옆에 붙어 올라와서 옆으로 들어감) · 나가기 = 위 문 또는 옆문 (옆 복도로 나와서 위로) */
              const sideIn=R()<P.PSIDE, sideOut=R()<P.PSIDE;
              let en, dIn=0;
              if(sideIn){ dIn=pick([-1,1]); const es=(term.length?term:sh).filter(([u,v])=>!SS.has((u-dIn)+','+v));   /* 옆문도 방 끝 칸에만 — 가운데 칸에 달면 끝 칸이 막다른 구석 */ if(!es.length) continue; en=pick(es); }
              else { const ents=(term.length?term:sh).filter(q=>bot.some(b=>b+''===q+'')); if(!ents.length) continue; en=pick(ents); }
              let ex, dOut=0;
              if(sideOut){ dOut=pick([-1,1]); if(sideIn&&dOut===-dIn&&sh.length===1) dOut=dIn; const xs=(term.length?term:sh).filter(([u,v])=>!SS.has((u+dOut)+','+v)&&(sh.length===1||q2s([u,v])!==q2s(en))); if(!xs.length) continue; ex=pick(xs); }
              else { const exs=(term.length?term:sh).filter(q=>top.some(b=>b+''===q+'')&&(sh.length===1||q+''!==en+'')); if(!exs.length) continue; ex=pick(exs); }
              // 옆문으로 들어가면: 지금 칸(c.x,y) = 복도, 방 입구는 그 옆 칸
              const ox=(sideIn?c.x+dIn:c.x)-en[0], oy=y-en[1]; const cells=sh.map(([u,v])=>[u+ox,v+oy]);
              if(cells.some(([X,Y])=>Y<y||X<lane(c.s)-P.LW||X>lane(c.s)+P.LW||Y>=P.YT-1||inBand(Y)!==bi)) continue;
              const EN=[en[0]+ox,en[1]+oy], EX=[ex[0]+ox,ex[1]+oy];
              const pre=sideIn?[c.x,y]:null, post=sideOut?[EX[0]+dOut,EX[1]]:null;
              if(pre&&!free(c.x,y,(X,Y)=>X===c.prev[0]&&Y===c.prev[1]||cells.some(q=>q[0]===X&&q[1]===Y)&&X===EN[0]&&Y===EN[1])) continue;
              if(pre&&cells.some(([X,Y])=>Math.abs(X-c.x)+Math.abs(Y-y)===1&&!(X===EN[0]&&Y===EN[1]))) continue;
              const enterFrom=pre||c.prev;
              if(!cells.every(([X,Y])=>free(X,Y,(a,b,o)=>(a===enterFrom[0]&&b===enterFrom[1]&&X===(pre?EN[0]:c.x)&&Y===(pre?EN[1]:y))||cells.some(q=>q[0]===a&&q[1]===b)))) continue;
              if(post){ if(at(post[0],post[1])||cells.some(q=>q[0]===post[0]&&q[1]===post[1])) continue;
                if([[1,0],[-1,0],[0,1],[0,-1]].some(([u,v])=>{ const X=post[0]+u,Y=post[1]+v; if(X===EX[0]&&Y===EX[1]) return false; return at(X,Y)||cells.some(q=>q[0]===X&&q[1]===Y)||(pre&&X===pre[0]&&Y===pre[1]); })) continue;
                if(post[0]<lane(c.s)-P.LW-1||post[0]>lane(c.s)+P.LW+1) continue; }
              if(pre) put(c.x,y,{t:'c',col:c.id});
              const Q={id:rooms.length,k,cells,en:EN,ex:EX,col:c.id,blob:false,sideIn:dIn,sideOut:dOut}; rooms.push(Q); for(const [X,Y] of cells) put(X,Y,{t:'room',q:Q.id});
              if(pre) sideEdges.push([c.x+','+y,EN+'']);
              if(post){ put(post[0],post[1],{t:'c',col:c.id}); sideEdges.push([EX+'',post+'']); c.prev=post; c.x=post[0]; c.y=post[1]+1; }
              else { c.prev=Q.ex; c.x=Q.ex[0]; c.y=Q.ex[1]+1; }
              c.rooms++; c.bd[bi]=1; c.lastRoom=Q.ex[1]; placed=true; }
          }
          if(placed) continue;
          // 복도 한 칸
          if(!free(c.x,y,(X,Y)=>X===c.prev[0]&&Y===c.prev[1])) return null;
          put(c.x,y,{t:'c',col:c.id});
          // 끊기 (세로 줄이 여기서 끝나고 양옆으로 갈라짐 — 옆 줄에 합류하거나 빈 줄에서 새로 올라감)
          if(inBand(y)<0 && y>=4 && y<=Math.floor(P.YT*0.8) && c.s>0 && c.s<P.SLOTS-1 && R()<P.PCUT){
            const plan=[]; for(const d of [-1,1]){ const s2=c.s+d; const e=cols.find(q=>q.s===s2&&!q.done&&used.has(s2));
              if(e){ const o=at(e.x,y); if(!(o&&o.t==='c'&&o.col===e.id)||junc.some(j=>j[0]===e.x&&j[1]===y)||at(e.x,y+1)&&at(e.x,y+1).t==='room') { plan.length=0; break; }
                const path=[]; for(let X=c.x+d;X!==e.x;X+=d) path.push([X,y]); if(!path.length){plan.length=0;break;} plan.push({d,path,merge:e}); }
              else if(!used.has(s2)){ const cx=lane(s2); const path=[]; for(let X=c.x+d;X!==cx+d;X+=d) path.push([X,y]); plan.push({d,path,s2,cx}); }
              else { plan.length=0; break; } }
            const okAll=plan.length===2 && plan.every(p=>p.path.every(([X,Y],i)=>!at(X,Y)&&!at(X,Y+1)&&!at(X,Y-1)&&(p.merge||i<p.path.length-1||!at(X+p.d,Y))));
            if(okAll){ for(const p of plan){ for(const [X,Y] of p.path) put(X,Y,{t:'b'}); hor.push({cells:p.path,a:[c.x,y],kind:'cut'});
                if(p.merge) junc.push([p.merge.x,y]); else { used.add(p.s2); cols.push({s:p.s2,x:p.cx,y:y+1,prev:[p.cx,y],rooms:0,id:cols.length,from:c.id,by:y,bd:{...c.bd}}); } }
              junc.push([c.x,y]); c.done=true; c.cut=y; used.delete(c.s); continue; } }
          // 갈래 (옆 빈 줄로 꺾어 올라감)
          if(cols.filter(q=>!q.done).length<want && inBand(y)<0 && y>=1 && y<=Math.floor(P.YT*0.6) && R()<P.PBR*(y<P.YT*0.3?2:1)){
            const sides=[-1,1].filter(d=>c.s+d>=0&&c.s+d<P.SLOTS&&!used.has(c.s+d)); if(sides.length){ const d=pick(sides), s2=c.s+d, cx=lane(s2);
              const path=[]; for(let X=c.x+d;X!==cx+d;X+=d) path.push([X,y]);
              const okp=path.every(([X,Y],i)=>!at(X,Y)&&!at(X,Y+1)&&!at(X,Y-1)&&(i<path.length-1||!at(X+d,Y)));
              if(okp){ for(const [X,Y] of path) put(X,Y,{t:'b'}); hor.push({cells:path,a:[c.x,y],kind:'branch'}); junc.push([c.x,y]); used.add(s2);
                cols.push({s:s2,x:cx,y:y+1,prev:[cx,y],rooms:0,id:cols.length,from:c.id,by:y}); } } }
          c.prev=[c.x,y]; c.y=y+1;
        }
      }
      if(cols.filter(c=>c.cut==null).length<P.KMIN) return null;
      // 결전방
      /* 결전방 문 방향 = 아래 · 왼쪽 · 오른쪽 랜덤 (옆이면 복도가 한 칸 더 올라가서 꺾여 들어감) */
      const bossEdges=[];
      for(const c of cols){ if(c.cut!=null) continue; const [x,y]=c.top; let done=false;
        const dc={S:0,L:0,R:0}; for(const q of cols) if(q.bossDir) dc[q.bossDir]++; const dirs=['S','L','R'].map(d=>[d,dc[d]+R()*0.9]).sort((a,b)=>a[1]-b[1]).map(a=>a[0]);   /* 제일 적게 나온 방향부터 */
        for(const dir of dirs){ let path=[], box, door;
          if(dir==='S'){ box=[x,y+1]; door=null; }
          else { const d=dir==='L'?-1:1; path=[[x,y+1,'c'],[x+d,y+1,'b']]; box=[d<0?x-3:x+2,y+1]; door=[(x+d)+','+(y+1),(d<0?x-2:x+2)+','+(y+1)]; }
          const bc=[[0,0],[1,0],[0,1],[1,1]].map(([u,v])=>[box[0]+u,box[1]+v]);
          const mine=new Set([...path.map(p=>p[0]+','+p[1]),...bc.map(p=>p+''),x+','+y]);
          const all=[...path.map(p=>[p[0],p[1]]),...bc];
          if(all.some(([X,Y])=>at(X,Y))) continue;
          if(all.some(([X,Y])=>[[1,0],[-1,0],[0,1],[0,-1]].some(([u,v])=>{ const k=(X+u)+','+(Y+v); return at(X+u,Y+v)&&!mine.has(k); }))) continue;
          for(const [X,Y,t] of path) put(X,Y,{t,col:c.id}); for(const [X,Y] of bc) put(X,Y,{t:'boss',col:c.id});
          c.bossKey=door?door[1]:bc[0]+''; c.bossDir=dir; c.bossBox=box; if(door) bossEdges.push(door); done=true; break; }
        if(!done) return null; }
      // 가로 연결 (옆 줄끼리 · 줄 사이마다 3~5개 · 같은 칸 사이에선 2줄 이상 떨어짐)
      const ss=[...Array(P.SLOTS).keys()]; const rungs=[];
      for(let i=0;i+1<ss.length;i++){ if(ss[i+1]-ss[i]!==1) continue; const a=ss[i], b=ss[i+1]; const n=P.RUNG0+ri(P.RUNG1); const ys=[];
        for(let t=0;t<200&&ys.length<n;t++){ const y=2+ri(P.YT-4); if(inBand(y)>=0) continue; if(ys.some(q=>Math.abs(q-y)<2)) continue;
          // 왼쪽 줄에서 오른쪽 끝 칸, 오른쪽 줄에서 왼쪽 끝 칸 찾기
          let L=null, Rr=null; for(let X=lane(a)+P.LW;X>=lane(a)-P.LW;X--){ const o=at(X,y); if(o&&(o.t==='c'||o.t==='room')){ L=[X,y,o]; break; } }
          for(let X=lane(b)-P.LW;X<=lane(b)+P.LW;X++){ const o=at(X,y); if(o&&(o.t==='c'||o.t==='room')){ Rr=[X,y,o]; break; } }
          if(!L||!Rr) continue;
          const okEnd=([X,Y,o],d)=>{ if(at(X+d,Y)) return false; if(o.t==='room'){ return rooms[o.q].en+''===X+','+Y; }   /* 방 옆문은 들어오는 칸(바로 아래가 위로만 문)에만 — 다른 칸에 달면 들어오는 칸이 막다른 구석 */ return !junc.some(j=>j[0]===X&&j[1]===Y); };
          if(!okEnd(L,1)||!okEnd(Rr,-1)) continue;
          const path=[]; for(let X=L[0]+1;X<Rr[0];X++) path.push([X,y]); if(!path.length) continue;
          if(!path.every(([X,Y])=>!at(X,Y)&&!at(X,Y+1)&&!at(X,Y-1))) continue;
          for(const [X,Y] of path) put(X,Y,{t:'r'}); ys.push(y); rungs.push({cells:path,L,R:Rr}); if(L[2].t==='c') junc.push([L[0],y]); if(Rr[2].t==='c') junc.push([Rr[0],y]); } }
      return {occ,at,rooms,cols,hor,rungs,junc,used,bossEdges,sideEdges};
    }
    // 그래프 · 검사 (정사각 방은 한 덩어리 — 안에서 보스를 돌아 피할 수 있음)
    function graph(M){ const {occ,at,rooms}=M, N=k=>{ const o=occ.get(k); return o&&o.t==='room'&&rooms[o.q].blob?'Q'+o.q:k; };
      const adj=new Map(), add=(a,b)=>{ a=N(a); b=N(b); if(a===b) return; if(!adj.has(a)) adj.set(a,new Set()); adj.get(a).add(b); }, two=(a,b)=>{add(a,b);add(b,a);};
      for(const [k,o] of occ){ const [x,y]=k.split(',').map(Number); const U=at(x,y+1), E=at(x+1,y), Uk=x+','+(y+1), Ek=(x+1)+','+y;
        if(o.t==='boss') continue;
        if(U){ if(o.t==='room'&&U.t==='room'&&U.q===o.q) two(k,Uk);
          else if(o.t==='room'&&U.t!=='room'){ if(rooms[o.q].ex+''===k&&!rooms[o.q].sideOut) add(k,Uk); }
          else if(U.t==='room'){ if(rooms[U.q].en+''===Uk && !rooms[U.q].sideIn && (o.t==='c'||o.t==='start'||o.t==='b')) add(k,Uk); }
          else if((o.t==='c'||o.t==='start'||o.t==='b')&&(U.t==='c'||U.t==='boss')) add(k,Uk); }
        if(E){ if(o.t==='room'&&E.t==='room'){ if(o.q===E.q) two(k,Ek); }
          else if(o.t!=='boss'&&E.t!=='boss'&&(o.t==='r'||E.t==='r'||o.t==='b'||E.t==='b')) two(k,Ek); } }
      for(const [p,q] of (M.bossEdges||[])) add(p,q);
      for(const [p,q] of (M.sideEdges||[])) two(p,q);   /* 방 옆문 = 양쪽 */
      return adj; }
    function check(M){ const adj=graph(M), {occ,rooms}=M; const isBoss=k=>{ const o=occ.get(k); return o&&o.t==='boss'; }, rq=k=>{ if(k[0]==='Q') return +k.slice(1); const o=occ.get(k); return o&&o.t==='room'?o.q:-1; };
      let bad=false, mn=99, mx=0, steps=0; const memo=new Map();
      const go=(u,vis,rs)=>{ if(++steps>4e5){ bad=true; return true; } if(isBoss(u)){ mn=Math.min(mn,rs.size); mx=Math.max(mx,rs.size); return true; }
        let any=false; for(const w of adj.get(u)||[]){ if(vis.has(w)) continue; const v2=new Set(vis); v2.add(w); let r2=rs; const q=rq(w); if(q>=0&&!rs.has(q)){ r2=new Set(rs); r2.add(q);} if(go(w,v2,r2)) any=true; }
        if(!any) bad=true; return any; };
      const s0=[...occ].find(([k,o])=>o.t==='start')[0]; go(s0,new Set([s0]),new Set());
      const seen=new Set([s0]), q=[s0]; while(q.length){ const u=q.shift(); for(const w of adj.get(u)||[]) if(!seen.has(w)){seen.add(w);q.push(w);} }
      const allB=M.cols.every(c=>c.cut!=null||seen.has(c.bossKey));
      return {bad,mn,mx,allB,steps,adj}; }
    function gen(){ for(let t=1;t<4000;t++){ const M=make(); if(!M) continue; const r=check(M); if(r.bad||!r.allB||r.mn<5||r.mx>7) continue;
        const ks=new Set(M.rooms.map(Q=>KIND[Q.k])); if(ks.size<4) continue; if(M.cols.filter(c=>c.cut!=null).length<4) continue; M.r=r; M.tries=t; return M; } return null; }

    let G = null; for (let t = 0; t < 50 && !G; t++) G = gen();
    const { occ, rooms, cols } = G, adj = G.r.adj, Kc = (c) => c[0] + ',' + c[1], cellOf = (k) => k.split(',').map(Number);
    const edge = (a, b) => (adj.get(a) && adj.get(a).has(b)) || (adj.get(b) && adj.get(b).has(a));
    const isCor = (o) => o.t === 'c' || o.t === 'b' || o.t === 'r', JS = new Set(G.junc.map((j) => j + ''));
    const grp = (k, o) => o.t === 'room' ? 'q' + o.q : o.t === 'boss' ? 'B' + o.col : o.t === 'start' ? 'S' : null;
    // 방 목록 (시작 · 방 · 결전의 방) + 칸마다 문 자리
    const RM = new Map(); for (const [k, o] of occ) { const g = grp(k, o); if (!g) continue; if (!RM.has(g)) RM.set(g, { kind: o.t === 'start' ? 'start' : o.t === 'boss' ? 'battle' : 'room', cells: [], DR: [] }); RM.get(g).cells.push(cellOf(k)); }
    const LK = new Map(), NO = new Map(), addTo = (m, k, v) => m.set(k, (m.get(k) || []).concat(v));   // 복도 칸 — 잠긴 문 · 좁은 열린 자리
    for (const [k, o] of occ) { const c = cellOf(k);
      for (const sd of ['n', 'e']) { const q = [c[0] + D4[sd][0], c[1] + D4[sd][1]], qk = Kc(q), p = occ.get(qk); if (!p) continue;
        const ga = grp(k, o), gb = grp(qk, p); if (ga && ga === gb) continue; if (!edge(k, qk)) continue;
        if (ga && gb) continue;   // 방끼리는 벽
        if (ga || gb) { const [rk, rc, rs, ck] = ga ? [ga, c, sd, qk] : [gb, q, opp[sd], k]; RM.get(rk).DR.push([rc, rs]); addTo(LK, ck, opp[rs]); continue; }
        if (sd === 'n' && JS.has(qk)) { addTo(LK, qk, 's'); addTo(NO, k, 'n'); continue; }   // 옆에서 들어오는 자리 바로 아래 = 아래에서 위로만 여는 문
        addTo(NO, k, sd + '!'); addTo(NO, qk, opp[sd] + '!'); } }
    const b = M.b, wx = (gx) => (gx + 0.5) * U, wz = (gy) => -(gy + 0.5) * U, add = (gx, gy, t, open, ow, locks, kind) => b.push({ x: wx(gx), z: wz(gy), w: U, d: U, doors: [], open, ow, locks, kinds: {}, local: b.length, block: -1, t, zone: 0, tdK: kind });
    M.tdFloor = []; M.tdArrows = [];
    for (const Q of RM.values()) {   // 방 — 칸마다 네모. 같은 방 칸끼리는 통째로 트이고, 복도 쪽은 좁은 문 자리
      const cells = Q.cells, set = new Set(cells.map((c) => c + '')), kind = Q.kind, DR = Q.DR;
      const PT = new Map(), MID = new Map(), CL = new Map(), busy = new Set();   /* c1623: 칸막이 — 문과 문 사이 길 위에만 · 방마다 1~2개 · 절반쯤은 꽉 (부숴야 통과) · 나머지는 한쪽 끝 35% 틈 · 체력 = 튜토리얼 방 구간 벽 (집 벽) */   /* c1625: 칸막이는 칸 경계에서 한쪽 칸 안으로 4분의 1 들어가 (벽 줄과 같은 줄에 안 놓인다) · ㄴ자 칸 (모서리 두 면 벽 + 두 면 칸막이 · 상자 자리) 방마다 0~1개 */
      const hasD = (c, sd) => DR.some((d) => d[0] + '' === c + '' && d[1] === sd), inR = (c, sd) => set.has((c[0] + D4[sd][0]) + ',' + (c[1] + D4[sd][1])), onPath = new Set(DR.map((d) => d[0] + ''));
      if (kind === 'room') { const cand = [];
        for (let a = 0; a < DR.length; a++) for (let b2 = a + 1; b2 < DR.length; b2++) { const [ca, sa] = DR[a], [cb, sb] = DR[b2];
          if (ca + '' === cb + '') { const ax = (sa === 'n' || sa === 's') ? 'h' : 'v'; if (sb !== opp[sa]) continue; const per = ax === 'h' ? ['e', 'w'] : ['n', 's'];
            if (per.some((sd) => hasD(ca, sd) || set.has((ca[0] + D4[sd][0]) + ',' + (ca[1] + D4[sd][1])))) continue; cand.push(['m', ca + '', ax]); continue; }
          const prev = new Map([[ca + '', null]]), q = [ca]; while (q.length) { const u = q.shift(); for (const [dx, dy] of Object.values(D4)) { const v = [u[0] + dx, u[1] + dy]; if (set.has(v + '') && !prev.has(v + '')) { prev.set(v + '', u); q.push(v); } } }
          let v = cb; while (prev.get(v + '')) { const u = prev.get(v + ''); cand.push(['b', u + '', v + '']); v = u; } }
        const seen = new Set(), C2 = cand.filter((k) => { const t = k.join('|'); if (seen.has(t)) return false; seen.add(t); return true; }).sort(() => R() - 0.5);
        for (const k of cand) if (k[0] === 'b') { onPath.add(k[1]); onPath.add(k[2]); }
        for (const k of C2.slice(0, 1 + ri(2))) { const full = chance(0.45), gp = chance(0.5) ? 0 : 1;
          if (k[0] === 'm') { if (busy.has(k[1])) continue; busy.add(k[1]); MID.set(k[1], { ax: k[2], full, gp }); continue; }
          const a = k[1].split(',').map(Number), b2 = k[2].split(',').map(Number), sd = Object.keys(D4).find((d) => D4[d][0] === b2[0] - a[0] && D4[d][1] === b2[1] - a[1]);
          const hs = [[k[1], sd, k[2]], [k[2], opp[sd], k[1]]].filter((q) => !busy.has(q[0])); if (!hs.length) continue;
          const [h, hsd, o] = hs[ri(hs.length)]; busy.add(h); PT.set(h + hsd, { full, gp, host: true }); PT.set(o + opp[hsd], { skip: true }); }
        if (chance(0.5)) {   // ㄴ자 칸 — 모서리 두 면이 그냥 벽인 칸 (지나가는 길 아닌 칸 먼저)
          const CC = [];
          for (const c of cells) { if (busy.has(c + '')) continue;
            for (const v of ['n', 's']) for (const hh of ['e', 'w']) { if (inR(c, v) || hasD(c, v) || inR(c, hh) || hasD(c, hh)) continue;
              const opts = [1, 2].filter((op) => op === 1 ? !hasD(c, opp[hh]) : !hasD(c, opp[v])); if (opts.length) CC.push([onPath.has(c + '') ? 1 : 0, c, v, hh, opts[ri(opts.length)]]); } }
          if (CC.length) { const mn = Math.min(...CC.map((q) => q[0])), C3 = CC.filter((q) => q[0] === mn), [, c, v, hh, op] = C3[ri(C3.length)]; busy.add(c + ''); CL.set(c + '', { v, h: hh, op }); } } }
      const gapAt = (c, sd, gp) => { const x0 = wx(c[0]) - U / 2, z0 = wz(c[1]) - U / 2, t = (gp ? 1 - 0.175 : 0.175) * U; return sd === 'n' || sd === 's' ? x0 + t : z0 + t; };
      const part = (c, x0, x1, z0, z1, IN, brk) => {   // 칸 조각 하나 — IN = 칸 안쪽 면 (열림 · 벽), 나머지 면은 칸 바깥 면 그대로 (같은 방 = 통째로 트임 · 문 = 칸 한가운데 좁은 문 · 벽)
        const open = [], ow = {}, at = {}, cx = wx(c[0]), cz = wz(c[1]);
        for (const sd of ['n', 's', 'e', 'w']) { const hz = sd === 'n' || sd === 's', len = hz ? x1 - x0 : z1 - z0, mid = hz ? (x0 + x1) / 2 : (z0 + z1) / 2;
          if (IN[sd] !== undefined) { const q = IN[sd]; if (q) { open.push(sd); ow[sd] = q.w === undefined ? len : q.w; at[sd] = q.at === undefined ? mid : q.at; } continue; }
          if (inR(c, sd)) { open.push(sd); ow[sd] = len; at[sd] = mid; continue; }
          if (hasD(c, sd)) { const cc = hz ? cx : cz, lo = hz ? x0 : z0, hi = hz ? x1 : z1; if (lo <= cc - 0.2 * U + 1e-6 && hi >= cc + 0.2 * U - 1e-6) { open.push(sd); at[sd] = cc; } } }
        b.push({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: x1 - x0, d: z1 - z0, doors: [], open, ow, at, locks: [], brk, kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind }); };
      for (const c of cells) {
        if (MID.has(c + '')) { const P = MID.get(c + ''), h = P.ax === 'h', s1 = h ? 'n' : 'w', s2 = h ? 's' : 'e';   // 한 칸 방 — 가운데 칸막이로 반씩
          for (const [half, outS, inS] of [[-1, s1, s2], [1, s2, s1]]) { const o = [outS], w2 = {}, a2 = {}; if (half > 0) { o.push(inS); w2[inS] = U; } else if (!P.full) { o.push(inS); w2[inS] = 0.35 * U; a2[inS] = gapAt(c, inS, P.gp); }
            const cx = wx(c[0]) + (h ? 0 : half * U / 4), cz = wz(c[1]) + (h ? half * U / 4 : 0);
            b.push({ x: cx, z: cz, w: h ? U : U / 2, d: h ? U / 2 : U, doors: [], open: o, ow: w2, at: a2, locks: [], brk: half > 0 ? [] : [inS], kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind }); }
          M.tdFloor.push([wx(c[0]), wz(c[1]), kind]); continue; }
        const X0 = wx(c[0]) - U / 2, X1 = X0 + U, Z0 = wz(c[1]) - U / 2, Z1 = Z0 + U, OPN = {};
        M.tdFloor.push([wx(c[0]), wz(c[1]), kind]);
        const HS = ['n', 's', 'e', 'w'].find((sd) => { const P = PT.get(c + '' + sd); return P && P.host; });
        if (HS) {   // 칸막이 — 경계에서 이 칸 안으로 4분의 1
          const P = PT.get(c + '' + HS), t = 0.25 * U, wall = P.full ? null : { w: 0.35 * U, at: gapAt(c, HS, P.gp) };
          const R1 = { n: [X0, X1, Z0, Z0 + t], s: [X0, X1, Z1 - t, Z1], w: [X0, X0 + t, Z0, Z1], e: [X1 - t, X1, Z0, Z1] }[HS], R2 = { n: [X0, X1, Z0 + t, Z1], s: [X0, X1, Z0, Z1 - t], w: [X0 + t, X1, Z0, Z1], e: [X0, X1 - t, Z0, Z1] }[HS];
          part(c, ...R1, { [HS]: OPN, [opp[HS]]: OPN }, []); part(c, ...R2, { [HS]: wall }, [HS]); continue; }
        if (CL.has(c + '')) {   // ㄴ자 칸 — 모서리 반 칸 (두 면 = 방 벽 · 두 면 = 칸막이)
          const { v, h, op } = CL.get(c + ''), k = U / 2, xs = h === 'w' ? [X0, X0 + k] : [X1 - k, X1], xo = h === 'w' ? [X0 + k, X1] : [X0, X1 - k], zs = v === 'n' ? [Z0, Z0 + k] : [Z1 - k, Z1], zo = v === 'n' ? [Z0 + k, Z1] : [Z0, Z1 - k];
          if (op === 1) {   // 남은 자리 = v 반대쪽 가로 띠 + 옆 네모
            part(c, ...xs, ...zs, { [opp[v]]: OPN, [opp[h]]: null }, [opp[h]]);
            part(c, X0, X1, ...zo, { [v]: { w: k, at: (xo[0] + xo[1]) / 2 } }, [v]);
            part(c, ...xo, ...zs, { [h]: OPN, [opp[v]]: OPN }, []);
          } else {          // 남은 자리 = h 반대쪽 세로 띠 + 위아래 네모
            part(c, ...xs, ...zs, { [opp[h]]: OPN, [opp[v]]: null }, [opp[v]]);
            part(c, ...xo, Z0, Z1, { [h]: { w: k, at: (zo[0] + zo[1]) / 2 } }, [h]);
            part(c, ...xs, ...zo, { [v]: OPN, [opp[h]]: OPN }, []);
          }
          (M.tdBox = M.tdBox || []).push([(xs[0] + xs[1]) / 2, (zs[0] + zs[1]) / 2]); continue; }
        part(c, X0, X1, Z0, Z1, {}, []); }
      if (kind === 'start') M.tdStart = [wx(cells[0][0]), wz(cells[0][1])];
    }
    for (const [k, o] of occ) { if (!isCor(o)) continue; const c = cellOf(k), open = [], ow = {};   // 복도 — 칸 폭. 방 쪽은 잠긴 문
      for (const s of NO.get(k) || []) { const sd = s[0]; open.push(sd); if (s[1] === '!') ow[sd] = U; }
      add(c[0], c[1], 'labc', open, ow, LK.get(k) || [], 'cor'); M.tdFloor.push([wx(c[0]), wz(c[1]), 'cor']);
      if (o.t === 'c' && c[1] % 2 === 0) { const up = Kc([c[0], c[1] + 1]); if (adj.get(k) && adj.get(k).has(up) && !(adj.get(up) && adj.get(up).has(k))) M.tdArrows.push([wx(c[0]), wz(c[1]), 0, -1]); } }   // 진행 방향 화살표 (위로만 가는 세로 복도)
    const xs = b.map((q) => q.x), zs = b.map((q) => q.z);
    M.mm = { x0: Math.min(...xs) - U, z0: Math.min(...zs) - U, x1: Math.max(...xs) + U, z1: Math.max(...zs) + U };
    return M;
  }
