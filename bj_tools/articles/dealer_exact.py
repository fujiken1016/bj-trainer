# ディーラーの最終結果の確率を厳密計算（組合せ再帰）。ディーラーのアップカード1枚だけを除去した 6 デッキ、
# または無限デッキ。ホールカード確認（ピーク）後＝ディーラーがブラックジャックでないと分かった条件付き。
# 使い方: python3 dealer_exact.py  → JSON を標準出力
import json
from functools import lru_cache
def solve(decks, h17, infinite):
    @lru_cache(maxsize=None)
    def dist(hard, ace, cnt):
        tot = hard + 10 if (ace and hard + 10 <= 21) else hard
        soft = ace and hard + 10 <= 21
        if hard > 21: return (('b', 1.0),) if hard > 22 else ((22, 1.0),)
        if tot > 21: return (('b', 1.0),) if tot > 22 else ((22, 1.0),)
        if tot > 17 or (tot == 17 and not (h17 and soft)): return ((tot, 1.0),)
        out = {}
        n = sum(cnt)
        for v in range(1, 11):          # v=1 はエース
            c = cnt[v-1]
            if c == 0: continue
            p = c / n
            nc = list(cnt)
            if not infinite: nc[v-1] -= 1
            for k, pr in dist(hard + v, ace or v == 1, tuple(nc)): out[k] = out.get(k, 0) + p * pr
        return tuple(out.items())
    def shoe():
        c = [4 * decks] * 9 + [16 * decks]   # A,2..9,10
        return c
    res = {}
    for up in range(1, 11):               # 1=A, 10=十
        s = shoe()
        if not infinite: s[up-1] -= 1
        # ホールカード: ピークで BJ（A+10）を除外
        total = {}
        n = sum(s)
        for hole in range(1, 11):
            c = s[hole-1]
            if c == 0: continue
            if (up == 1 and hole == 10) or (up == 10 and hole == 1): continue  # ディーラーBJ除外
            p = c / n
            s2 = list(s)
            if not infinite: s2[hole-1] -= 1
            for k, pr in dist(up + hole, up == 1 or hole == 1, tuple(s2)): total[k] = total.get(k, 0) + p * pr
        z = sum(total.values())
        res['A' if up == 1 else str(up)] = {str(k): v / z for k, v in total.items()}
    return res
out = {}
for name, (d, h, inf) in {'6D_S17': (6, False, False), '6D_H17': (6, True, False), 'inf_S17': (6, False, True), 'inf_H17': (6, True, True)}.items():
    out[name] = solve(d, h, inf)
print(json.dumps(out))
