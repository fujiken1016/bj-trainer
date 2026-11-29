# J861: デッキ数ごとの、ディーラーのバースト率と、プレイヤーのブラックジャック率を厳密に出す（毎回新しく混ぜた1つの靴・プレイヤーの札は無視できる＝交換可能性）。
# 使い方（articles/ で）: python3 j861/dealer_decks.py > out/j861_dealer_decks.json
import json, sys
from functools import lru_cache
sys.setrecursionlimit(10000)
VALS=[2,3,4,5,6,7,8,9,10,11]
def run(n,h17):
    base=tuple([4*n]*8+[16*n,4*n])   # 2..9, 10, A
    @lru_cache(None)
    def dealer(cnt,total,soft):
        """現在の合計・ソフト有無から、ディーラーが最終的にバーストする確率"""
        if total>21:
            if soft: return dealer(cnt,total-10,False)
            return 1.0
        if total>17 or (total==17 and not(h17 and soft)):
            return 0.0
        tot=sum(cnt); p=0.0
        for i,v in enumerate(VALS):
            c=cnt[i]
            if not c: continue
            nc=cnt[:i]+(c-1,)+cnt[i+1:]
            p+=c/tot*dealer(nc,total+v,soft or v==11)
        return p
    N=sum(base); up={}; allb=0.0
    for i,v in enumerate(VALS):
        w=base[i]/N; cnt=base[:i]+(base[i]-1,)+base[i+1:]
        # ホールカードも通常の1枚として引く（ピークなしの無条件。ソフト扱いはAの合計）
        t0=v; s0=(v==11)
        b=dealer(cnt,t0,s0) if True else 0
        up['A' if v==11 else str(v)]={'p':w,'bust':b}
        allb+=w*b
    pbj=2*(4*n*16*n)/(52*n*(52*n-1))
    return {'bust':allb,'up':up,'pbj':pbj}
out={}
for n in (1,2,4,6,8):
    for r,h in (('S17',False),('H17',True)): out[f'{n}_{r}']=run(n,h)
print(json.dumps(out))
