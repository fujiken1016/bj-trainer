# J891: S17 と H17 で違う6マス（レイトサレンダーあり）の期待値（無限デッキ・厳密）と、H17 の卓で S17 の表を使う損。使い方（articles/）: python3 j891/summary.py > out/j891_summary.json
import json
X=json.load(open('out/j891_exact.json'))
P=[0]*12
for v in range(2,10): P[v]=1/13
P[10]=4/13; P[11]=1/13
UPN={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'A':11}
BJ={'A':4/13,'10':1/13}
chart={(r,s):json.load(open(f'out/j891_chart_{r}_{s}.json')) for r in ('S17','H17') for s in ('none','late')}
def handw(t):
    return sum(2*P[a]*P[t-a] for a in range(2,11) if 2<=t-a<=10 and a<t-a)
def weight(key):
    sec,v,u=key.split(':'); v=int(v)
    if sec=='hard': w=handw(v)
    elif sec=='soft': w=2*P[11]*P[v-11]
    else: w=P[v]*P[v]
    return w*P[UPN[u]]*(1-BJ.get(u,0))
def act(r,s,key):
    sec,v,u=key.split(':'); return chart[(r,s)][sec][v][str(UPN[u])]
out={'cells':{},'loss':{}}
# 違うマス
for s in ('none','late'):
    diffs=[k for k in X['inf_H17'] if act('S17',s,k)!=act('H17',s,k)]
    out['cells'][s]=[]
    for k in diffs:
        a_s=act('S17',s,k); a_h=act('H17',s,k)
        e=lambda r,a: X[r][k][a]
        out['cells'][s].append({'key':k,'S17_action':a_s,'H17_action':a_h,'w':weight(k),
          'H_rule':{'S17act':e('inf_H17',a_s),'H17act':e('inf_H17',a_h)},
          'S_rule':{'S17act':e('inf_S17',a_s),'H17act':e('inf_S17',a_h)}})
    # H17 卓で S17 の表を使う損／S17 卓で H17 の表を使う損（賭け金1あたり・1ラウンド）
    lossH=sum(c['w']*(c['H_rule']['H17act']-c['H_rule']['S17act']) for c in out['cells'][s])
    lossS=sum(c['w']*(c['S_rule']['S17act']-c['S_rule']['H17act']) for c in out['cells'][s])
    freq=sum(c['w'] for c in out['cells'][s])
    out['loss'][s]={'H17_table_use_S17':lossH,'S17_table_use_H17':lossS,'freq':freq}
print(json.dumps(out,indent=1))
