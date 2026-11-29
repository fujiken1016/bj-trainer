# J829: 無限デッキ・ピーク後の「ヒット/スタンド/サレンダー」を厳密に解く（S17 と H17）。ev_table.py と同じ作り。
# 使い方（articles/ で）: python3 j829/surrender.py > out/surrender.json
import json
from functools import lru_cache
D=json.load(open('out/dealer_exact.json'))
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
    res={}
    for u in UP:
        @lru_cache(None)
        def cont(hard,ace,u=u):
            tot=hard+10 if ace and hard+10<=21 else hard
            if hard>21: return -1.0
            s=stand_ev(tot,u)
            if tot==21: return s
            h=sum(P[v]*cont(hard+(1 if v==11 else v),ace or v==11) for v in range(2,12))
            return max(s,h)
        for t in range(12,18):
            s=stand_ev(t,u)
            h=sum(P[v]*cont(t+(1 if v==11 else v),v==11) for v in range(2,12))
            res.setdefault(t,{})[u]={'S':s,'H':h}
    return res
# 初手2枚（ペアを除く・ハード）の確率
def hands(t):
    pr=0.0
    for a in range(2,11):
        b=t-a
        if 2<=b<=10 and a<b: pr+=2*P[a]*P[b]
    return pr
pBJ={'A':4/13,'10':1/13}
out={}
for rule in ('inf_S17','inf_H17'):
    r=solve(rule); gain=0.0; cells={}
    for t in range(12,18):
        for u in UP:
            c=r[t][u]; best=max(c['S'],c['H'])
            sur = -0.5>best
            cells[f'{t}v{u}']={'S':c['S'],'H':c['H'],'best':best,'sur':sur,'gap':-0.5-best}
            if sur: gain+=P[UP[u]]*(1-pBJ.get(u,0))*hands(t)*(-0.5-best)
    out[rule]={'cells':cells,'gain':gain}
print(json.dumps(out))
