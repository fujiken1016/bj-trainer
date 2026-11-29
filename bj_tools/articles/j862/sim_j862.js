// J869(J862): スプリット記事用。STRAT=nosplit（スプリットを全部やめて同じ合計のヒット/スタンド/ダブルに）・split10（10,10を常に分ける）・no8（8,8を分けない）・STRT=表のデッキ数(1|2|6)。ペア別の収支 pairUp を出力。
// J861: ダブルダウン・デッキ数の記事用（sim_sur_shoe.js を改造）。環境変数 SHOE=物理デッキ数, FRESH=1 で毎ラウンド新しく混ぜる, STRAT=nodouble でダブルを使わない, CH17=1, CSUR=none|late
// J787 記事用の自前シミュレータ。戦略は index.html の decide()（WoO表と全セル一致検証済み）をそのまま使う。
// 使い方: node sim.js <index.html> <mode: classic|freebet> <rounds> <seed> [resplitAces=0|1] [pen=4.5]
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8');
const a=html.indexOf('/* ============ RULES ============ */'), b=html.indexOf('const actionToLetter');
const src=html.slice(a,b)+';\nmodule.exports={rules,decide,tableCode};';
const m={exports:{}}; new Function('module',src.replace('module.exports={rules,decide};','module.exports={rules,decide,tableCode};'))(m);
const {rules,decide,tableCode}=m.exports;
const MODE=process.argv[3], N=+process.argv[4], SEED=(+process.argv[5])>>>0;
const RESPLIT_ACES=(process.argv[6]||'0')==='1', PEN=+(process.argv[7]||4.5);
const FB=MODE==='freebet';
const C_H17=process.env.CH17==='1', C_SUR=process.env.CSUR||'late';
const SHOEN=+(process.env.SHOE||6), FRESH=process.env.FRESH==='1';
const STRDECKS=process.env.STRT?+process.env.STRT:(SHOEN<=1?1:(SHOEN===2?2:6));
Object.assign(rules,FB?{decks:6,soft17:'H17',das:true,surrender:'none',dbl:'any',hole:'peek',variant:'freebet'}
                      :{decks:STRDECKS,soft17:C_H17?'H17':'S17',das:process.env.DAS!=='0',surrender:C_SUR,dbl:'any',hole:'peek',variant:'classic'});
const DEALER_H17=FB||C_H17;
const STRAT=process.env.STRAT||'basic';
const decideB=decide;
let lastCode='';
const decideX=(info,up)=>{
  if(STRAT==='mimic'){return info.total<17||(false)?'hit':'stand';}                 // ディーラーの真似：17未満ヒット・17以上スタンド（ソフト17もスタンド）
  if(STRAT==='nobust'){return (info.soft?info.total<=17:info.total<=11)?'hit':'stand';} // バーストしない：ハード12以上はヒットしない
  if(STRAT==='stand15'){return (info.total<15)?'hit':'stand';}                       // 15以上は止める
  if(STRAT==='nodouble'){const a=decideB(info,up); if(a==='double'){const c=tableCode(info,up); return c==='Ds'?'stand':'hit';} return a;}
  if(STRAT==='nosplit'){return decideB(info.isPair?Object.assign({},info,{isPair:false}):info,up);}
  if(STRAT==='split10'){if(info.isPair&&info.pairVal===10)return 'split'; return decideB(info,up);}
  if(STRAT==='no8'){if(info.isPair&&info.pairVal===8)return decideB(Object.assign({},info,{isPair:false}),up); return decideB(info,up);}
  return decideB(info,up);
};
// xorshift128+ 風の高速RNG
let s0=(SEED*2654435761)>>>0||1,s1=(SEED^0x9e3779b9)>>>0||2,s2=123456789,s3=362436069;
function rnd(){let t=s0^(s0<<11);s0=s1;s1=s2;s2=s3;s3=(s3^(s3>>>19))^(t^(t>>>8));return (s3>>>0)/4294967296;}
for(let i=0;i<50;i++)rnd();
const DECKS=SHOEN; const cnt=new Int32Array(12); let left=0; let rc=0;
function shuffle(){for(let v=2;v<=11;v++)cnt[v]=4*DECKS;cnt[10]=16*DECKS;left=52*DECKS;rc=0;}
const TAG=[0,0,1,1,1,1,1,0,0,0,-1,-1];
function draw(){let r=Math.floor(rnd()*left);for(let v=2;v<=11;v++){if(r<cnt[v]){cnt[v]--;left--;rc+=TAG[v];return v;}r-=cnt[v];}throw 1;}
function ev(cards){let t=0,aces=0;for(const c of cards){t+=c;if(c===11)aces++;}while(t>21&&aces>0){t-=10;aces--;}return[t,aces>0];}
function desc(cards,fromSplit,canSplit){const [t,soft]=ev(cards);const initial=cards.length===2;
  const isPair=initial&&canSplit&&cards[0]===cards[1];
  return{isPair,pairVal:isPair?cards[0]:0,soft,total:t,initial,fromSplit};}
const K=24, OFF=10; // TCバケット -10..+13
const bn=new Float64Array(K),bs=new Float64Array(K),bq=new Float64Array(K);
let nFlag=0,sumRs=0,sumRs2=0,flagByCell={};const dblCell={};let dblRounds=0;let tot=0,totq=0,rounds=0,dealer22=0,dealerBust=0, firstHandN=0;
const cat={}; const pairUp={};
const upBust=new Float64Array(12),upN=new Float64Array(12),up22=new Float64Array(12);
const CUT=PEN*52;
shuffle(); const pb={fd:0,fs:0,pairs:0,hard9_11:0,bj:0,n:0};
for(let r=0;r<N;r++){
  if(FRESH||52*DECKS-left>=CUT)shuffle();
  const decksLeft=left/52; let tc=Math.round(rc/decksLeft); const bi=Math.max(-OFF,Math.min(K-OFF-1,tc))+OFF;
  const p=[draw()],d=[draw()]; p.push(draw()); d.push(draw());
  const up=d[0]; let result=0; rounds++; var flagRound=false;
  const pbj=(p[0]+p[1]===21), dbj=(d[0]+d[1]===21); const pk=(p[0]===p[1]&&!pbj)?String(p[0]):null;
  // 統計: 初手の種類
  {const [t0,s_]=ev(p); pb.n++; if(p[0]===p[1]&&p[0]!==10)pb.pairs++; if(!s_&&p[0]!==p[1]&&t0>=9&&t0<=11)pb.hard9_11++; if(!s_&&p[0]===p[1]&&p[0]===5)pb.hard9_11+=0; if(pbj)pb.bj++;}
  if((up===10||up===11)&&dbj){ result=pbj?0:-1; }
  else if(pbj){ result=1.5; }
  else {
    // 手の集合。chips: paid, free
    let hands=[{c:p,fs:false,paid:1,free:0,done:false,sur:false,fromSplit:false,aceSplit:false}];
    let i=0;
    while(i<hands.length){
      const h=hands[i];
      while(!h.done){
        const [t]=ev(h.c); if(t>=21){h.done=true;break;}
        if(h.aceSplit&&h.c.length>=2&&!(RESPLIT_ACES&&h.c[0]===11&&h.c[1]===11&&hands.length<4)){h.done=true;break;}
        const nh=hands.length;
        const info=desc(h.c,h.fromSplit,nh<4);
        let act=decideX(info,up);
        if(act==='split'&&h.aceSplit&&!RESPLIT_ACES)act='stand';
        if(act==='surrender'){h.sur=true;h.done=true;break;}
        if(act==='stand'){h.done=true;break;}
        if(act==='hit'){h.c.push(draw());continue;}
        if(act==='double'){
          const [t0,s0_]=ev(h.c); h.dbl=(s0_?'s':'h')+t0+(info.isPair?'p':''); h.dblUp=up;
          if(FB&&!s0_&&t0>=9&&t0<=11){h.free+=1;}else{h.paid+=1;}
          h.c.push(draw());h.done=true;break;
        }
        if(act==='split'){
          const c0=h.c[0]; const aceS=(c0===11);
          h.c=[c0,draw()]; h.fromSplit=true; h.aceSplit=aceS;
          const nhd={c:[c0,draw()],paid:FB?0:1,free:FB?1:0,done:false,sur:false,fromSplit:true,aceSplit:aceS};
          hands.splice(i+1,0,nhd);
          if(FB&&0){}
          if(aceS)h.done=h.aceSplit; // 1枚のみ（下で処理）
          continue;
        }
      }
      i++;
    }
    // ディーラー
    const live=hands.some(h=>!h.sur&&ev(h.c)[0]<=21);
    let dt=ev(d)[0],ds=ev(d)[1];
    if(live){
      while(true){[dt,ds]=ev(d); if(dt<17||(DEALER_H17&&dt===17&&ds)){d.push(draw());continue;} break;}
    }
    [dt,ds]=ev(d);
    if(up>=2){upN[up]++; if(dt>21)upBust[up]++; if(dt===22)up22[up]++;}
    for(const h of hands){
      const t=ev(h.c)[0];
      if(h.sur){result-=0.5;continue;}
      let s;
      if(t>21)s=-1; else if(dt>21)s=(FB&&dt===22)?0:1; else s=t>dt?1:(t<dt?-1:0);
      if(s===1)result+=h.paid+h.free; else if(s===-1)result-=h.paid;
      if(h.dbl){const k=h.dbl;const c=dblCell[k]||(dblCell[k]={n:0,w:0,l:0,p:0,net:0,byUp:{}});c.n++;if(s===1)c.w++;else if(s===-1)c.l++;else c.p++;c.net+=s*h.paid;dblRounds+=0;}
    }
  }
  // 残りのカードも数える（ディーラーの伏せ札は draw 時に既に計上）
  if(pk&&!((up===10||up===11)&&dbj)){const c=(pairUp[pk]||(pairUp[pk]={}))[up]||(pairUp[pk][up]={n:0,s:0,q:0});c.n++;c.s+=result;c.q+=result*result;}
  if(flagRound){nFlag++;sumRs+=result;sumRs2+=result*result;}
  tot+=result;totq+=result*result; bn[bi]++;bs[bi]+=result;bq[bi]+=result*result;
}
// 注: draw() が rc を更新するのでラウンド終了時点で全カードが計上済み
const mean=tot/rounds, sd=Math.sqrt(totq/rounds-mean*mean);
const out={mode:MODE,rounds,mean,se:sd/Math.sqrt(rounds),sd,resplitAces:RESPLIT_ACES,pen:PEN,
 buckets:[],pairs:pb.pairs/pb.n,hard9_11:pb.hard9_11/pb.n,bj:pb.bj/pb.n,
 dealerBust:[...Array(10)].map((_,k)=>[k+2,upBust[k+2]/upN[k+2],up22[k+2]/upN[k+2],upN[k+2]])};
for(let k=0;k<K;k++){if(bn[k]){const mu=bs[k]/bn[k];out.buckets.push({tc:k-OFF,n:bn[k],freq:bn[k]/rounds,mean:mu,se:Math.sqrt(Math.max(0,bq[k]/bn[k]-mu*mu)/bn[k])});}}
out.dbl={cells:dblCell};out.pairUp=pairUp;out.sur={nFlag,sumRs,sumRs2,gain:(nFlag*(-0.5)-sumRs)/rounds,gainSE:Math.sqrt(Math.max(0,(nFlag*0.25+0-2*(-0.5)*sumRs+sumRs2)/rounds-Math.pow((nFlag*(-0.5)-sumRs)/rounds,2))/rounds),flagByCell};
console.log(JSON.stringify(out));
