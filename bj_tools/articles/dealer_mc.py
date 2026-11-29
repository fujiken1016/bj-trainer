# 独立検算: ディーラーだけを6デッキシューから引いて 200万回回し、厳密計算と突合する（H17・S17）
import random, json, sys
def play(h17, n, seed):
    random.seed(seed)
    shoe=[v for v in list(range(2,10))*24+[10]*96+[11]*24]
    res={}
    stats={}
    for _ in range(n):
        d=[random.choice(shoe)]; # アップカード
        # シューは巨大なので、都度の除去は無視できない→ 6D 除去を考慮して正しくサンプル
        pass
    return None
# 除去を正しく扱うため、毎回シャッフルしたシューの先頭から配る（フルシャッフル）
def play2(h17,n,seed):
    random.seed(seed)
    base=[v for v in range(2,10) for _ in range(24)]+[10]*96+[11]*24
    cnt={}  # up -> counters
    for _ in range(n):
        # 先頭 12 枚だけ必要なので random.sample で十分（非復元）
        draw=random.sample(base,14)
        up,hole=draw[0],draw[1]
        if up+hole==21: continue   # ピークでBJ除外（条件付き）
        t=up+hole; aces=(up==11)+(hole==11)
        while t>21 and aces: t-=10;aces-=1
        i=2
        while t<17 or (h17 and t==17 and aces):
            c=draw[i]; i+=1; t+=c; aces+=(c==11)
            while t>21 and aces: t-=10;aces-=1
        k='A' if up==11 else str(up)
        s=cnt.setdefault(k,[0,0,0]); s[0]+=1
        if t>21: s[1]+=1
        if t==22: s[2]+=1
        # t==22 は「22ちょうど」: aces降格後の合計が22
    return cnt
ex=json.load(open('out/dealer_exact.json'))
for name,h17 in (('6D_S17',False),('6D_H17',True)):
    c=play2(h17,8000000,105 if h17 else 104)
    print(name)
    mx=0
    for u in ['2','3','4','5','6','7','8','9','10','A']:
        n,b,x=c[u]; e=ex[name][u]; eb=e.get('b',0)+e.get('22',0); e22=e.get('22',0)
        mx=max(mx,abs(b/n-eb),abs(x/n-e22))
        print(u,'MC bust %.2f exact %.2f | MC22 %.2f exact %.2f'%(100*b/n,100*eb,100*x/n,100*e22))
    print('max abs diff pt: %.3f'%(100*mx))
