# J861: 無限デッキ・ピーク後のダブルダウンを厳密に解く（S17 と H17）。ev_table.py を H17 にも広げ、ダブルの得（Dと「ヒットかスタンドの良いほう」の差）と全体への寄与を出す。
# 使い方（articles/ で）: python3 j861/double.py > out/j861_double.json
import json
from functools import lru_cache
DE=json.load(open('out/dealer_exact.json'))
UP={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
P=[0]*12
for v in range(2,10): P[v]=1/13
P[10]=4/13; P[11]=1/13
pBJ={'A':4/13,'10':1/13}
def solve(rule):
    dex=DE[rule]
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
        def initial(hard,ace,u=u):
            tot=hard+10 if ace and hard+10<=21 else hard
            s=stand_ev(tot,u); h=0.0; d=0.0
            for v in range(2,12):
                nh=hard+(1 if v==11 else v); na=ace or v==11
                h+=P[v]*cont(nh,na)
                nt=nh+10 if na and nh+10<=21 else nh
                d+=P[v]*(2*stand_ev(nt,u) if nh<=21 else -2.0)
            return {'S':s,'H':h,'D':d}
        for t in range(4,18): out.setdefault(f'h{t}',{})[u]=initial(t,False)
        for t in range(13,21): out.setdefault(f's{t}',{})[u]=initial(t-10,True)
    return out
def hand_prob():
    """最初の2枚（ペアを除く）の合計ごとの確率。キー h{合計}（ハード）/ s{合計}（ソフト・A+x）"""
    pr={}
    for a in range(2,11):
        for b in range(a+1,11):
            pr[f'h{a+b}']=pr.get(f'h{a+b}',0)+2*P[a]*P[b]
    for x in range(2,10): pr[f's{11+x}']=2*P[11]*P[x]
    return pr
HP=hand_prob()
res={}
for rule in ('inf_S17','inf_H17'):
    T=solve(rule); cells={}; gain=0.0; gain_by={}; freq=0.0
    for k,row in T.items():
        if k not in HP: continue
        for u,c in row.items():
            hs=max(c['S'],c['H']); w=P[UP[u]]*(1-pBJ.get(u,0))*HP[k]
            dbl=c['D']>hs
            cells[f'{k}v{u}']={'S':c['S'],'H':c['H'],'D':c['D'],'hs':hs,'gap':c['D']-hs,'dbl':dbl,'w':w}
            if dbl:
                gain+=w*(c['D']-hs); freq+=w; gain_by[k]=gain_by.get(k,0)+w*(c['D']-hs)
    res[rule]={'cells':cells,'gain':gain,'freq':freq,'gain_by':gain_by}
print(json.dumps(res))
