# J869(J862): 無限デッキ・ピーク後のスプリットを厳密に解く（S17 と H17・DAS・最大4手まで再スプリット・Aは1枚ずつで再スプリットなし）
# 使い方（articles/ で）: python3 j862/split.py > out/j862_split.json
import json
from functools import lru_cache
DE=json.load(open('out/dealer_exact.json'))
UP={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
P=[0]*12
for v in range(2,10): P[v]=1/13
P[10]=4/13; P[11]=1/13
def solve(rule,das=True):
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
        def nosplit(hard,ace):
            # 最初の2枚（ペアを分けない）：スタンド・ヒット・ダブル（DAS 含め、スプリット後の手もダブル可）の最善
            tot=hard+10 if ace and hard+10<=21 else hard
            s=stand_ev(tot,u); h=0.0; d=0.0
            for v in range(2,12):
                nh=hard+(1 if v==11 else v); na=ace or v==11
                h+=P[v]*cont(nh,na)
                nt=nh+10 if na and nh+10<=21 else nh
                d+=P[v]*(2*stand_ev(nt,u) if nh<=21 else -2.0)
            return {'S':s,'H':h,'D':d,'best':max(s,h,d)}
        def bestpost(hard,ace):
            r=nosplit(hard,ace); return r['best'] if das else max(r['S'],r['H'])
        # 4手までの上限を、手の数で数える：V(n,sl)＝これから引く手が n 個・あと増やせる手が sl 個のときの、残りの期待値の合計
        def make_V(p):
            def val(v):  # 分けた後の1手（元の札 p ＋ 引いた1枚 v）の価値（再分割しない場合）
                if p==11:
                    h=1+(1 if v==11 else v); tot=h+10 if h+10<=21 else h
                    return stand_ev(tot,u)
                if p==10 and v==11: return stand_ev(21,u)
                return bestpost(p+(1 if v==11 else v),v==11)
            @lru_cache(None)
            def V(n,sl):
                if n==0: return 0.0
                e=0.0
                for v in range(2,12):
                    if v==p and sl>0 and p!=11:
                        keep=bestpost(2*p,False)+V(n-1,sl)
                        res=V(n+1,sl-1)
                        e+=P[v]*(res if p in (5,10) else max(keep,res))  # 5,5・10,10 は『分けると決めたら再分割も続ける』（WoO・乱数と同じ定義）
                    else:
                        e+=P[v]*(val(v)+V(n-1,sl))
                return e
            return V
        for p in (2,3,4,5,6,7,8,9,10,11):
            V=make_V(p)
            ev_split=V(2,2) if p!=11 else V(2,0)
            ns=nosplit(2*p,False) if p!=11 else nosplit(2,True)
            # nosplit(2,True) は A,A＝ハード2/ソフト12。hard=2,ace=True
            out.setdefault(str(p),{})[u]={'split':ev_split,'S':ns['S'],'H':ns['H'],'D':ns['D'],'ns':ns['best'],'gap':ev_split-ns['best'],'doSplit':ev_split>ns['best']}
    return out
res={}
BJ={'A':4/13,'10':1/13}
for rule,das in (('inf_S17',True),('inf_H17',True),('inf_S17',False)):
    T=solve(rule,das); freq=0.0; gain=0.0; gain_by={}
    for p,row in T.items():
        for u,c in row.items():
            w=P[int(p)]**2*P[UP[u]]*(1-BJ.get(u,0))
            if c['doSplit']:
                freq+=w; gain+=w*(c['gap']); gain_by[p]=gain_by.get(p,0)+w*c['gap']
    # ディーラーBJ分を除く確率は dealer_exact 側で条件付き済み。重みは無条件（ピーク後に割って BJ 補正）
    res[rule+('' if das else '_noDAS')]={'cells':T,'gain':gain,'freq':freq,'gain_by':gain_by}
print(json.dumps(res))
