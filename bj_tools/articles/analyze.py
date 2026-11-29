# sim.js の出力（classic_*.json）からカウンティングの数字を作る。使い方: python3 analyze.py out/classic_11.json out/classic_12.json
import json, math, sys
ds=[json.load(open(f)) for f in sys.argv[1:]]
R=sum(d['rounds'] for d in ds)
def comb(ds):
    tab={}
    for d in ds:
        for b in d['buckets']:
            t=tab.setdefault(b['tc'],[0,0.0,0.0])
            n=b['n']; mu=b['mean']; var=b['se']**2*n
            t[0]+=n; t[1]+=n*mu; t[2]+=n*(var+mu*mu)
    return {k:(v[0],v[1]/v[0],v[2]/v[0]) for k,v in tab.items()}   # n, mean, E[x^2]
def stats(ds,S):
    tab=comb(ds); R=sum(d['rounds'] for d in ds)
    ev=0;e2=0;eb=0;fav=0
    for tc,(n,mu,m2) in tab.items():
        f=n/R; bet=1 if tc<=1 else min(S,2*tc-1)
        ev+=f*bet*mu; e2+=f*bet*bet*m2; eb+=f*bet
    sd=math.sqrt(e2-ev*ev)
    return ev,sd,eb
def Phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
out={'rounds':R}
tab=comb(ds)
out['flat']={'edge':sum(n*mu for n,mu,_ in tab.values())/R}
out['dist']={'tc_le_-1':sum(n for tc,(n,_,_) in tab.items() if tc<=-1)/R,'tc_0':tab[0][0]/R,'tc_ge_1':sum(n for tc,(n,_,_) in tab.items() if tc>=1)/R,
 'tc_ge_2':sum(n for tc,(n,_,_) in tab.items() if tc>=2)/R,'tc_ge_3':sum(n for tc,(n,_,_) in tab.items() if tc>=3)/R,'tc_ge_4':sum(n for tc,(n,_,_) in tab.items() if tc>=4)/R}
out['neg']={'edge_tc_le_0':sum(n*mu for tc,(n,mu,_) in tab.items() if tc<=0)/sum(n for tc,(n,mu,_) in tab.items() if tc<=0),'edge_tc_ge_2':sum(n*mu for tc,(n,mu,_) in tab.items() if tc>=2)/sum(n for tc,(n,mu,_) in tab.items() if tc>=2)}
out['spread']={}
for S in (1,2,4,5,8,10,12):
    ev,sd,eb=stats(ds,S)
    perbet=ev/eb
    row={'ev_per_round':ev,'avg_bet':eb,'edge_per_bet':perbet,'sd_per_round':sd}
    for n in (100,1000,10000,100000):
        row['p_ahead_%d'%n]=Phi(ev*math.sqrt(n)/sd)
    row['n_for_95']=(1.645*sd/ev)**2 if ev>0 else None
    out['spread'][S]=row
print(json.dumps(out,indent=1))
