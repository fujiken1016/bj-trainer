# 独立検算: 6デッキH17でディーラーが「ちょうど22」「バースト(22以上)」「ブラックジャック」になる割合（全ラウンド分母・ピークなし換算）
import random
def run(n,seed):
    random.seed(seed)
    base=[v for v in range(2,10) for _ in range(24)]+[10]*96+[11]*24
    c22=cb=cbj=0
    for _ in range(n):
        draw=random.sample(base,14)
        up,hole=draw[0],draw[1]
        if up+hole==21: cbj+=1; continue
        t=up+hole; aces=(up==11)+(hole==11)
        while t>21 and aces: t-=10;aces-=1
        i=2
        while t<17 or (t==17 and aces):
            c=draw[i];i+=1;t+=c;aces+=(c==11)
            while t>21 and aces: t-=10;aces-=1
        if t>21: cb+=1
        if t==22: c22+=1
    return c22/n,cb/n,cbj/n
r=run(8000000,77)
print('P(22)=%.4f P(bust incl 22)=%.4f P(BJ)=%.4f  P(22|bust)=%.3f'%(r[0],r[1],r[2],r[0]/r[1]))
