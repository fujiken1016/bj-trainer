# J829: インシュランスの期待値を、見えているカードから厳密に計算（分数）。保険1あたり = 3p-1（2:1払い）。
# 使い方（articles/ で）: python3 j829/ins_exact.py > out/j829_ins_exact.json
import json
from fractions import Fraction as F
def ev(tens,total): p=F(tens,total); return float(3*p-1), float(p)
out={}
# デッキ数別（アップカードAだけ見えている）
for d in (1,2,6,8):
    tot=52*d-1; out[f'deck{d}']=dict(zip(('ev','p'),ev(16*d,tot)))
out['inf']={'ev':float(3*F(4,13)-1),'p':4/13}
# 6デッキ・プレイヤーの2枚が見えているとき
T=311
out['6D_none']=dict(zip(('ev','p'),ev(96,T)))
out['6D_low2']=dict(zip(('ev','p'),ev(96,T-2)))      # 10なし2枚
out['6D_one10']=dict(zip(('ev','p'),ev(95,T-2)))     # 10が1枚
out['6D_two10']=dict(zip(('ev','p'),ev(94,T-2)))     # 10が2枚（20）
# プレイヤーがブラックジャック（A+10）のとき：even money
tens,tot=95,T-2
p=F(tens,tot); dec=F(3,2)*(1-p)           # 断ったときの期待値（賭け金1に対して）
out['even_6D']={'p':float(p),'decline':float(dec),'cost':float(dec-1)}
pi=F(4,13); out['even_inf']={'p':float(pi),'decline':float(F(3,2)*(1-pi)),'cost':float(F(3,2)*(1-pi)-1)}
# 6デッキで「プレイヤーBJ かつ ディーラーA」の確率
pA=F(24,312); pBJ_given=2*F(23,311)*F(96,310)
out['p_BJ_and_A']=float(pA*pBJ_given); out['p_A']=float(pA)
out['even_money_edge_cost']=float(pA*pBJ_given*(dec-1))
# 毎回保険を買う（賭け金の半分）ときの1ラウンドあたりの損
out['always_per_round']=float(pA*F(1,2)*(3*F(96,311)-1))
out['always_per_round_inf']=float(F(1,13)*F(1,2)*(3*F(4,13)-1))
print(json.dumps(out))
