# 無限デッキ・S17・ピーク後の期待値（プレイヤー1手・スプリットなし）を厳密に再帰で解く。
# ヒット/スタンド/ダブル（最初の2枚のみ）の3択で、最善の動きと期待値差を出す。
import json, sys
from functools import lru_cache
dex=json.load(open('out/dealer_exact.json'))['inf_S17']
UP={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
P=[0]*12
for v in range(2,10): P[v]=1/13
P[10]=4/13; P[11]=1/13
def stand_ev(total,up):
    r=dex[up]; w=0.0
    # 条件付き（ディーラーBJなし）分布。プレイヤーの勝ち:ディーラーbust or 合計が小さい
    pb=r.get('b',0)+r.get('22',0)
    if total>21: return -1.0
    e=pb
    for t in range(17,22):
        p=r.get(str(t),0)
        if total>t: e+=p
        elif total<t: e-=p
    return e
def best(up):
    @lru_cache(None)
    def cont(hard,ace):  # 3枚目以降: ヒットかスタンド
        tot=hard+10 if ace and hard+10<=21 else hard
        if hard>21: return -1.0
        s=stand_ev(tot,up)
        if tot==21: return s
        h=0.0
        for v in range(2,12):
            h+=P[v]*cont(hard+(1 if v==11 else v),ace or v==11)
        return max(s,h)
    def initial(hard,ace):
        tot=hard+10 if ace and hard+10<=21 else hard
        s=stand_ev(tot,up)
        h=0.0; d=0.0
        for v in range(2,12):
            nh=hard+(1 if v==11 else v); na=ace or v==11
            h+=P[v]*cont(nh,na)
            nt=nh+10 if na and nh+10<=21 else nh
            d+=P[v]*(2*stand_ev(nt,up) if nh<=21 else -2.0)
        return {'S':s,'H':h,'D':d}
    return initial
out={'hard':{},'soft':{}}
for u,uv in UP.items():
    ini=best(u)
    for t in range(5,18):
        out['hard'].setdefault(str(t),{})[u]=ini(t,False)
    for t in range(13,21):   # A,2 .. A,9 : hard=t-10, ace
        out['soft'].setdefault(str(t),{})[u]=ini(t-10,True)
json.dump(out,open('out/ev_table.json','w'))
def show(k,t,u):
    r=out[k][str(t)][u]; return ' '.join('%s%+.3f'%(a,r[a]) for a in 'SHD')
for t,u in [(12,'2'),(12,'3'),(12,'4'),(13,'2'),(16,'10'),(16,'6'),(11,'6'),(11,'10'),(10,'10'),(9,'3'),(9,'4'),(17,'10'),(15,'10'),(8,'6')]:
    print('hard',t,'vs',u,show('hard',t,u))
for t,u in [(18,'9'),(18,'2'),(17,'6'),(19,'6'),(19,'5')]:
    print('soft',t,'vs',u,show('soft',t,u))
