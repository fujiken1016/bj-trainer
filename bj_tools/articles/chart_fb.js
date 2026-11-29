const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const a=html.indexOf('/* ============ RULES ============ */'), b=html.indexOf('const actionToLetter');
const m={exports:{}}; new Function('module',html.slice(a,b)+';\nmodule.exports={rules,decide};')(m);
const {rules,decide}=m.exports;
const L={hit:'H',stand:'S',double:'D',split:'P',surrender:'R'};
function chart(variant){
  Object.assign(rules,{decks:6,soft17:'H17',das:true,surrender:'none',dbl:'any',hole:'peek',variant});
  const out={};
  for(let d=2;d<=11;d++){
    for(let t=5;t<=17;t++)out[`h${t}_${d}`]=L[decide({isPair:false,pairVal:0,soft:false,total:t,initial:true,fromSplit:false},d)];
    for(let t=13;t<=20;t++)out[`s${t}_${d}`]=L[decide({isPair:false,pairVal:0,soft:true,total:t,initial:true,fromSplit:false},d)];
    for(const p of [2,3,4,5,6,7,8,9,10,11])out[`p${p}_${d}`]=L[decide({isPair:true,pairVal:p,soft:p===11,total:p===11?12:2*p,initial:true,fromSplit:false},d)];
  }
  return out;
}
console.log(JSON.stringify({classic:chart('classic'),freebet:chart('freebet')}));
