# 使い方: python3 build_all.py  → ../../articles/*.html を書き出す（数字は out/*.json から）
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build_common import *
import build_a1, build_a2, build_a3, build_a4, build_a5, build_a6, build_a7, build_a8, build_a9, build_a10
OUT=os.path.join(HERE,'..','..','articles')
def index():
    a=build_a1; 
    body=f"""
    <p class="lead">ブラックジャックの戦略を、<b>自前の計算とシミュレーション</b>で確かめる解説記事です。確率の仕組みを知るための学習用で、現金は扱いません。数字は、本アプリの戦略エンジン（Wizard of Odds の戦略表と全マス一致）で回した結果です。</p>
    <ul class="alist">
      <li><a href="/articles/basic-strategy"><span class="t">ベーシックストラテジー表を、ディーラーのバースト率から読む</span><span class="d">6デッキ・S17の表を全部載せ、上札ごとのバースト率と、手ごとの期待値で「なぜその手か」を確認します。</span><span class="k">実測（2026年11月29日時点）：表どおりの平均の損 0.36%／ディーラーの真似 5.67%</span></a></li>
      <li><a href="/articles/free-bet-blackjack"><span class="t">フリーベット・ブラックジャックを、Push 22と無料チップの確率で読む</span><span class="d">ディーラーがちょうど22になる割合と、無料のダブル・スプリットが付く手の頻度を厳密に計算します。</span><span class="k">実測（2026年11月29日時点）：22は7.35%／無料チップは17.0%／平均の損 1.09%</span></a></li>
      <li><a href="/articles/card-counting-limits"><span class="t">カードカウンティングの限界を、Hi-Loの数字で確かめる</span><span class="d">有利になる局面の割合と、ベット幅ごとの平均の優位、勝ち越す確率を、1.6億ラウンドで数えます。</span><span class="k">実測（2026年11月29日時点）：有利な局面 35.9%／1万ラウンド後に勝ち越す確率 61〜65%</span></a></li>
      <li><a href="/articles/insurance-bet"><span class="t">インシュランス（保険）を、10の確率とカウントで読む</span><span class="d">保険が損になる理由を、デッキ数・自分の手・イーブンマネー・Hi-Loのトゥルーカウント別に、厳密計算と乱数で確かめます。</span><span class="k">計算（2026年11月29日時点）：6デッキで保険1あたり−7.4%／プラスになるのはTC+4以上</span></a></li>
      <li><a href="/articles/surrender"><span class="t">サレンダーを、期待値−0.5との比較で読む</span><span class="d">続けたときの期待値が−0.5より悪い手だけを、ヒットとスタンドの厳密計算で洗い出し、1回の得としすぎの損を並べます。</span><span class="k">計算（2026年11月29日時点）：S17は4手・H17は6手／1回の得は最大約4%</span></a></li>
      <li><a href="/articles/double-down"><span class="t">ダブルダウンを、期待値の比較で読む</span><span class="d">ダブルが得になる手と、得の大きさ、しすぎの損、ダブルがある卓との差を、厳密計算と乱数で確かめます。</span><span class="k">計算（2026年11月29日時点）：11 vs 6は約33%得／ダブルがある卓は平均の損が約1.5ポイント小さい</span></a></li>
      <li><a href="/articles/number-of-decks"><span class="t">デッキ数による違いを、平均の収支で読む</span><span class="d">1・2・4・6・8デッキで、表どおりに打ったときの平均の収支と、ブラックジャック・バースト・ダブルの違いを数えます。</span><span class="k">実測（2026年11月29日時点）：1デッキと8デッキで約0.6ポイント差／4デッキ以降はほぼ同じ</span></a></li>
      <li><a href="/articles/split-strategy"><span class="t">スプリットを、期待値の比較で読む</span><span class="d">分ける手と分けない手を、ペア別・上札別の期待値で洗い出し、得の大きさ、間違いの損、DASの有無による違いを確かめます。</span><span class="k">計算（2026年11月30日時点）：A,Aと8,8が得の約62%／10,10を毎回分けると平均の損が約5.9ポイント増える</span></a></li>
      <li><a href="/articles/strategy-by-decks"><span class="t">デッキ数による基本戦略表の違いを読む</span><span class="d">1デッキ・2デッキ・4〜8デッキの表で、判断が違うマスと、そのマスの得、表を取り違えたときの損を乱数で測ります。</span><span class="k">乱数（2026年11月30日時点）：違うのは14マスだけ／取り違えの損は1ラウンドあたり約0.03〜0.04ポイント</span></a></li>
      <li><a href="/articles/s17-vs-h17"><span class="t">S17とH17で、基本戦略が変わるマスを読む</span><span class="d">ディーラーがソフト17で引く卓と引かない卓で、判断が変わるマスと、そのマスの得、表を取り違えたときの損を乱数と厳密計算で測ります。</span><span class="k">乱数（2026年11月30日時点）：変わるのは6マス（サレンダーなしなら3マス）／取り違えの損は1ラウンドあたり約0.01〜0.03ポイント</span></a></li>
    </ul>
    <h2 id="h-policy">この記事群のルール</h2>
    <ul>
    <li>数字は、自前の厳密計算か、シミュレーションの結果です。出どころと誤差を、各記事の「計算方法と、確かめたこと」に書いています。</li>
    <li>勝つことを保証しません。表どおりに打っても、平均の収支はマイナスです。</li>
    <li>実際の金銭を賭ける行為を勧めません。日本国内で法律の認めていない賭博は犯罪です。</li>
    </ul>
    <a class="cta" href="/">練習する<small>BJトレーナー（ストラテジー・実践・カウンティング／無料・仮想チップ）</small></a>
"""
    return page('', 'ブラックジャックの解説記事｜基本戦略・フリーベット・カウンティングを数字で確かめる',
      '本アプリの戦略エンジンと自前のシミュレーションで、ブラックジャックの基本戦略、フリーベット、カードカウンティングを数字で確かめる解説記事の一覧。学習用で、勝つ保証はありません。',
      'ブラックジャックを、数字で確かめる解説記事',body,None,'解説記事','articles/og_articles.jpg',date='2026-11-30')
os.makedirs(OUT,exist_ok=True)
for name,h in (('index.html',index()),('basic-strategy.html',build_a1.build()),('free-bet-blackjack.html',build_a2.build()),('card-counting-limits.html',build_a3.build()),('insurance-bet.html',build_a4.build()),('surrender.html',build_a5.build()),('double-down.html',build_a6.build()),('number-of-decks.html',build_a7.build()),('split-strategy.html',build_a8.build()),('strategy-by-decks.html',build_a9.build()),('s17-vs-h17.html',build_a10.build())):
    open(os.path.join(OUT,name),'w',encoding='utf-8').write(h); print(name,len(h))
