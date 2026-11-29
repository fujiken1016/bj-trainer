// index.html の decide() から 6D・S17・DAS・サレンダーなし/あり のチャートを書き出す
const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const a=html.indexOf('/* ============ RULES ============ */'), b=html.indexOf('const actionToLetter');
const m={exports:{}}; new Function('module',html.slice(a,b)+';\nmodule.exports={rules,decide};')(m);
const {rules,decide}=m.exports; const sur=process.argv[3]||'none';
Object.assign(rules,{decks:6,soft17:'S17',das:false,surrender:sur,dbl:'any',hole:'peek',variant:'classic'});
const L={hit:'H',stand:'S',double:'D',split:'P',surrender:'R'};
const out={hard:{},soft:{},pair:{}};
for(let d=2;d<=11;d++){
  for(let t=5;t<=17;t++)(out.hard[t]=out.hard[t]||{})[d]=L[decide({isPair:false,pairVal:0,soft:false,total:t,initial:true,fromSplit:false},d)];
  for(let t=13;t<=20;t++)(out.soft[t]=out.soft[t]||{})[d]=L[decide({isPair:false,pairVal:0,soft:true,total:t,initial:true,fromSplit:false},d)];
  for(const p of [2,3,4,6,7,8,9,11])(out.pair[p]=out.pair[p]||{})[d]=L[decide({isPair:true,pairVal:p,soft:p===11,total:p===11?12:2*p,initial:true,fromSplit:false},d)];
}
console.log(JSON.stringify(out));
