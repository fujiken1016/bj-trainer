# J891: 厳密計算（無限デッキ）の最善手と、本アプリの表（6デッキ）の比較。S17/H17 × サレンダーなし/レイト。
import json
X=json.load(open('out/j891_exact.json'))
UPN={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
def best(c,sur):
    ks=[k for k in c if (sur or k!='R')]
    return max(ks,key=lambda k:c[k]),sorted((c[k] for k in ks),reverse=True)
def run(show=False):
    out={}
    for sur in (False,True):
        for rule,r in (('S17','inf_S17'),('H17','inf_H17')):
            chart=json.load(open(f"out/j891_chart_{rule}_{'late' if sur else 'none'}.json"))
            agree=0; tot=0; mism=[]
            for key,c in X[r].items():
                sec,v,u=key.split(':'); a=chart[sec][v][str(UPN[u])]
                b,evs=best(c,sur); tot+=1
                if a==b: agree+=1
                else: mism.append((key,a,b,round(c[a]-c[b],4)))
            out[rule,sur]=(agree,tot,mism)
            print(rule,'late' if sur else 'none',agree,'/',tot)
            for m in mism: print('   ',m)
run()
