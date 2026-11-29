// J869(J862): 「この1マスだけ、表が違う」の損得を測る。同じシャッフルで 行動A と 行動B を打ち比べる（対にした比較）。最初の2枚とディーラー上札を固定した条件つきの、賭け金1あたりの期待値の差。
// 使い方: node j862/sim_cell.js ../../index.html <ゲームのデッキ数 1|2|6> <表のデッキ数 1|2|6> <種類 h|s|p> <合計または札> <up> <行動A H|S|D|P> <行動B> <ラウンド数/組合せ> <seed>   環境変数: CH17=1, DAS=0
// 種類 h＝ハード合計（ペアを除く全ての2枚の組合せを確率の重みで平均）／s＝ソフト合計（A＋x）／p＝ペア（札の数字）。ディーラーBJ（ピーク）は条件から外し、その確率も重みに入れる。
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8');
const a=html.indexOf('/* ============ RULES ============ */'), b=html.indexOf('const actionToLetter');
const m={exports:{}}; new Function('module',html.slice(a,b)+';\nmodule.exports={rules,decide,tableCode};')(m);
const {rules,decide}=m.exports;
const GD=+process.argv[3], TD=+process.argv[4], KIND=process.argv[5], VAL=+process.argv[6], UP=+process.argv[7], ACTA=process.argv[8], ACTB=process.argv[9], N=+process.argv[10], SEED=(+process.argv[11])>>>0;
let P1=0,P2=0;
Object.assign(rules,{decks:TD,soft17:process.env.CH17==='1'?'H17':'S17',das:process.env.DAS!=='0',surrender:'none',dbl:'any',hole:'peek',variant:'classic'});
const H17=process.env.CH17==='1';
let s0=(SEED*2654435761)>>>0||1,s1=(SEED^0x9e3779b9)>>>0||2,s2=123456789,s3=362436069;
function rnd(){let t=s0^(s0<<11);s0=s1;s1=s2;s2=s3;s3=(s3^(s3>>>19))^(t^(t>>>8));return (s3>>>0)/4294967296;}
for(let i=0;i<50;i++)rnd();
const cnt=new Int32Array(12); let left=0; const seq=[];
function gen(){let r=Math.floor(rnd()*left);for(let v=2;v<=11;v++){if(r<cnt[v]){cnt[v]--;left--;seq.push(v);return;}r-=cnt[v];}throw 1;}
let ptr=0; const draw=()=>{while(seq.length<=ptr)gen();return seq[ptr++];};
function ev(cards){let t=0,aces=0;for(const c of cards){t+=c;if(c===11)aces++;}while(t>21&&aces>0){t-=10;aces--;}return[t,aces>0];}
const L={H:'hit',S:'stand',D:'double',P:'split'};
function play(first,hole){
  ptr=1; // seq[0]=ホールカード
  const up=UP; let result=0;
  let hands=[{c:[P1,P2],paid:1,done:false,fromSplit:false,aceSplit:false}]; let i=0, firstDone=false;
  while(i<hands.length){
    const h=hands[i];
    while(!h.done){
      const [t]=ev(h.c); if(t>=21){h.done=true;break;}
      if(h.aceSplit&&h.c.length>=2){h.done=true;break;}
      const nh=hands.length;
      const [tt,soft]=ev(h.c); const isPair=h.c.length===2&&nh<4&&h.c[0]===h.c[1];
      const info={isPair,pairVal:isPair?h.c[0]:0,soft,total:tt,initial:h.c.length===2,fromSplit:h.fromSplit};
      let act;
      if(!firstDone){act=L[first];firstDone=true;} else act=decide(info,up);
      if(act==='stand'){h.done=true;break;}
      if(act==='hit'){h.c.push(draw());continue;}
      if(act==='double'){h.paid+=1;h.c.push(draw());h.done=true;break;}
      if(act==='split'){const c0=h.c[0];const aceS=(c0===11);h.c=[c0,draw()];h.fromSplit=true;h.aceSplit=aceS;
        hands.splice(i+1,0,{c:[c0,draw()],paid:1,done:false,fromSplit:true,aceSplit:aceS});continue;}
      throw new Error('act '+act);
    }
    i++;
  }
  const d=[up,hole]; const live=hands.some(h=>ev(h.c)[0]<=21);
  if(live){while(true){const [dt,ds]=ev(d);if(dt<17||(H17&&dt===17&&ds)){d.push(draw());continue;}break;}}
  const dt=ev(d)[0];
  for(const h of hands){const t=ev(h.c)[0];let sc;if(t>21)sc=-1;else if(dt>21)sc=1;else sc=t>dt?1:(t<dt?-1:0);result+=sc*h.paid;}
  return result;
}
const CNT0=v=>(v===10?16:4)*GD;
const comps=[];
if(KIND==='h'){for(let a=2;a<=10;a++)for(let b=a+1;b<=10;b++)if(a+b===VAL)comps.push([a,b]);}
else if(KIND==='s'){comps.push([11,VAL-11]);}
else comps.push([VAL,VAL]);
const T0=52*GD; let W=0,Md=0,Mv=0,MA=0,MB=0; const rows=[];
for(const [a_,b_] of comps){
  P1=a_;P2=b_;
  const pc=(a_===b_?1:2)*(CNT0(a_)/T0)*((CNT0(b_)-(a_===b_?1:0))/(T0-1));
  const cu=CNT0(UP)-(UP===a_?1:0)-(UP===b_?1:0);
  const pu=cu/(T0-2);
  let n=0,sd=0,sdd=0,sA=0,sB=0;
  for(let r=0;r<N;r++){
    for(let v=2;v<=11;v++)cnt[v]=4*GD; cnt[10]=16*GD; left=52*GD; seq.length=0;
    cnt[P1]--;cnt[P2]--;cnt[UP]--;left-=3; ptr=0;
    const hole=draw();
    if((UP===10||UP===11)&&UP+hole===21)continue;
    const x=play(ACTA,hole), y=play(ACTB,hole);
    n++; sA+=x; sB+=y; const dd=x-y; sd+=dd; sdd+=dd*dd;
  }
  const mu=sd/n, v=Math.max(0,sdd/n-mu*mu)/n;
  const w=pc*pu*(n/N); W+=w; Md+=w*mu; Mv+=w*w*v; MA+=w*sA/n; MB+=w*sB/n;
  rows.push({comp:[a_,b_],w:pc*pu*(n/N),diff:mu,se:Math.sqrt(v),evA:sA/n,evB:sB/n});
}
console.log(JSON.stringify({game:GD,table:TD,kind:KIND,val:VAL,up:UP,A:ACTA,B:ACTB,N,W,diff:Md/W,se:Math.sqrt(Mv)/W,evA:MA/W,evB:MB/W,rows}));
