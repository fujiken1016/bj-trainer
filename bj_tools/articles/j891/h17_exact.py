# J891: S17 と H17 で、最初の2枚の最善手がどこで変わるかを、無限デッキ・ピーク後・DAS・レイトサレンダーあり／なしで厳密に解く。
# ev_table.py/j829/surrender.py/j862/split.py と同じ作り（ディーラー最終結果は out/dealer_exact.json、ペアの分け方の価値は out/j862_split.json を使う）。
# 使い方（articles/ で）: python3 j891/h17_exact.py > out/j891_exact.json
import json
from functools import lru_cache
D=json.load(open('out/dealer_exact.json')); SP=json.load(open('out/j862_split.json'))
UP={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
P=[0]*12
for v in range(2,10): P[v]=1/13
P[10]=4/13; P[11]=1/13
def solve(rule):
    dex=D[rule]
    def stand_ev(total,up):
        r=dex[up]
        if total>21: return -1.0
        e=r.get('b',0)+r.get('22',0)
        for t in range(17,22):
            p=r.get(str(t),0)
            if total>t: e+=p
            elif total<t: e-=p
        return e
    out={}
    for u in UP:
        @lru_cache(None)
        def cont(hard,ace,u=u):
            tot=hard+10 if ace and hard+10<=21 else hard
            if hard>21: return -1.0
            s=stand_ev(tot,u)
            if tot==21: return s
            h=sum(P[v]*cont(hard+(1 if v==11 else v),ace or v==11) for v in range(2,12))
            return max(s,h)
        def first(hard,ace):
            tot=hard+10 if ace and hard+10<=21 else hard
            s=stand_ev(tot,u); h=0.0; d=0.0
            for v in range(2,12):
                nh=hard+(1 if v==11 else v); na=ace or v==11
                h+=P[v]*cont(nh,na)
                nt=nh+10 if na and nh+10<=21 else nh
                d+=P[v]*(2*stand_ev(nt,u) if nh<=21 else -2.0)
            return {'S':s,'H':h,'D':d,'R':-0.5}
        for t in range(5,18):
            out.setdefault(('hard',t),{})[u]=first(t,False)
        for t in range(13,21):
            out.setdefault(('soft',t),{})[u]=first(t-10,True)
    return out
res={}
for rule in ('inf_S17','inf_H17'):
    T=solve(rule); cells={}
    for (sec,t),row in T.items():
        for u,c in row.items(): cells[f'{sec}:{t}:{u}']=c
    for p,row in SP[rule]['cells'].items():
        if p in ('5','10'): continue
        for u,c in row.items():
            cells[f'pair:{p}:{u}']={'S':c['S'],'H':c['H'],'D':c['D'],'P':c['split'],'R':-0.5}
    res[rule]=cells
print(json.dumps(res))
