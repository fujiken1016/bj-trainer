# 記事ページの共通部品（J787）。数字は out/*.json から読む。
import json, os, html as H
HERE=os.path.dirname(os.path.abspath(__file__))
def J(n): return json.load(open(os.path.join(HERE,'out',n)))
SITE='https://bj.shoubu-lab.com'
DATE='2026-11-29'
GA="""<!-- GA4 host-guard J347: 本番ホスト以外(localhost/pages.dev/プレビュー)では計測を送らない -->
<script>(function(){var w=window;w.dataLayer=w.dataLayer||[];w.gtag=function(){w.dataLayer.push(arguments);};if(!/(^|\\.)shoubu-lab\\.com$/.test(location.hostname))return;gtag('js',new Date());gtag('config','G-2VF02QTTNV');var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-2VF02QTTNV';document.head.appendChild(s);})();</script>
<!-- 外部（収益先）離脱クリック計測。正本＝~/Desktop/claude/tools/oc_shared.js -->
<script src="/oc.js" defer></script><script src="/ja-phrase.js" defer charset="utf-8"></script>"""
SLT_CSS=open(os.path.join(HERE,'..','..','privacy.html'),encoding='utf-8').read().split('<style>',1)[1].split('</style>',1)[0]
NAV="""<!-- SL-TOOLS-NAV v1 -->
<nav class="sl-tools" aria-label="勝負ラボのツール">
  <p class="sl-tools__lead">勝負ラボのツール</p>
  <ul class="sl-tools__list">
  <li><a href="https://shoubu-lab.com/" data-sl="gto"><span class="sl-tools__t">GTO Coach</span><span class="sl-tools__d">ポーカーの正解手を全ストリートで練習</span></a></li>
  <li><a href="https://rule.shoubu-lab.com/" data-sl="rules"><span class="sl-tools__t">ポーカー ルール入門</span><span class="sl-tools__d">役・進行・用語をゼロから対人デビューまで</span></a></li>
  <li><span class="sl-tools__cur" aria-current="page"><span class="sl-tools__t">ブラックジャック</span><span class="sl-tools__d">ベーシックストラテジー＆カウンティング（いまここ）</span></span></li>
  <li><a href="https://shoubu-lab.com/betting/" data-sl="betting"><span class="sl-tools__t">ベッティングシステム</span><span class="sl-tools__d">マーチンゲール法ほか5法の破綻を実測</span></a></li>
  <li><a href="https://shoubu-lab.com/edge/" data-sl="edge"><span class="sl-tools__t">還元率ランキング</span><span class="sl-tools__d">控除率・期待値・ケリー基準の計算機</span></a></li>
  <li><a href="https://shoubu-lab.com/koei/" data-sl="koei"><span class="sl-tools__t">公営競技の資金管理</span><span class="sl-tools__d">競馬・競艇で同じ手法を検証する</span></a></li>
  <li><a href="https://shoubu-lab.com/hall/" data-sl="hall"><span class="sl-tools__t">ホールデータラボ</span><span class="sl-tools__d">城南8店の実測値と、外れた検証記録</span></a></li>
  </ul>
</nav>
<script>
/* SL-TOOLS-NAV v1: ツール間の回遊をGA4に送る */
document.addEventListener('click',function(e){
  var a=e.target&&e.target.closest?e.target.closest('.sl-tools a[data-sl]'):null;
  if(!a||typeof window.gtag!=='function')return;
  window.gtag('event','tool_nav_click',{tool:a.getAttribute('data-sl'),from_host:location.hostname,link_url:a.href});
},true);
</script>"""
NOTICE="""<div class="notice"><b>このページについて</b>：確率の計算を確かめる学習用の解説です。<b>現金・賭け金・賞金・ポイント等は一切扱わず、換金・出金の仕組みもありません。</b>表の数値はすべて計算上のもので、勝つことを保証しません。日本国内で法律の認めていない賭博は犯罪です。当サイトは、賭けを勧めるページではなく、オンラインカジノ等の紹介・誘導も行いません。ギャンブルは依存のリスクを伴います。お困りの場合は、お住まいの都道府県・政令指定都市の精神保健福祉センターなど、公的な相談窓口をご利用ください。</div>"""
def esc(s): return H.escape(s,quote=True)
def pct(x,d=2,sign=False):
    s=f'{x*100:+.{d}f}%' if sign else f'{x*100:.{d}f}%'
    return s.replace('-','−')
def num(x,d=3,sign=True):
    s=f'{x:+.{d}f}' if sign else f'{x:.{d}f}'
    return s.replace('-','−')
def kpi(items):
    return '<div class="kpi">'+''.join(f'<div class="k"><span class="n">{n}</span><span class="l">{l}</span></div>' for n,l in items)+'</div>'
def table(caption,head,rows,note=None,hl=None,rowhead=True,text=False,suffix='（自前の実測・2026年11月29日時点）'):
    h='<figure class="tf"><figcaption class="tcap">'+caption+suffix+'</figcaption><div class="tablebox"><table class="dt"><thead><tr>'+''.join(f'<th scope="col">{c}</th>' for c in head)+'</tr></thead><tbody>'
    for r in rows:
        h+='<tr>'
        for i,c in enumerate(r):
            cls=' class="hl"' if hl is not None and i==hl else ''
            if i==0 and rowhead: h+=f'<th scope="row">{c}</th>'
            elif text: h+=f'<td class="l">{c}</td>'
            else: h+=f'<td{cls}>{c}</td>'
        h+='</tr>'
    h+='</tbody></table></div>'
    if note: h+=f'<p class="tnote">{note}</p>'
    return h+'</figure>'
def bars(cap,rows,figcap=None,suffix='（自前の実測・2026年11月29日時点）'):
    """rows: (label, text, width_pct, cls)"""
    h=f'<figure class="fg"><p class="cap">{cap}{suffix}</p>'
    for lab,txt,w,cls in rows:
        h+=f'<div class="br"><span class="bl">{lab}</span><span class="bt"><i class="{cls}" style="width:{max(0.6,min(100,w)):.2f}%"></i></span><span class="bv">{txt}</span></div>'
    if figcap: h+=f'<figcaption>{figcap}</figcaption>'
    return h+'</figure>'
def chart_table(caption,colhead,rows):
    """rows: (label, [letters]) letters in H S D P R"""
    h='<figure class="tf"><figcaption class="tcap">'+caption+'（本アプリのエンジンの出力・2026年11月29日時点）</figcaption><div class="tablebox fit"><table class="chart"><thead><tr><th scope="col"></th>'+''.join(f'<th scope="col">{c}</th>' for c in colhead)+'</tr></thead><tbody>'
    for lab,ls in rows:
        h+=f'<tr><th scope="row">{lab}</th>'+''.join(f'<td class="c{l}">{l}</td>' for l in ls)+'</tr>'
    return h+'</tbody></table></div></figure>'
LEGEND_S17='<div class="legend"><span><i class="cH" style="background:#2f7d5b;color:#fff">H</i>ヒット（もう1枚引く）</span><span><i style="background:#b1463a;color:#fff">S</i>スタンド（引かない）</span><span><i style="background:#c99a3c;color:#241f10">D</i>ダブルダウン</span><span><i style="background:#6f5aa6;color:#fff">P</i>スプリット</span><span><i style="background:#5f6b6a;color:#fff">R</i>サレンダー</span></div>'
def toc_html(toc):
    return '<nav class="toc" aria-label="目次"><p class="tocT">目次</p><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in toc)+'</ol></nav>'
def faq(items):
    return ''.join(f'<details class="q" open><summary>{q}</summary><p>{a}</p></details>' for q,a in items)
import re as _re
def _tag(html):
    def f(m):
        t=m.group(0)
        if _re.search(r'\d',t) and '実測' not in t and '※' not in t and 'https' not in t and 'class="t"' not in t and '<a href="#' not in t and '出典' not in t:
            return t[:-5]+'<span class="src">（自前計算）</span></li>'
        return t
    return _re.sub(r'<li>(?:(?!<li>).)*?</li>',f,html,flags=_re.S)
def page(slug,title,desc,h1,body,toc,crumb_title,og,depends=None,kind='article',date=None):
    DATE_=date or DATE; JD='2026年11月29日' if not date else _re.sub(r'^(\d+)-0?(\d+)-0?(\d+)$',r'\1年\2月\3日',date)
    body=_tag(body)
    url=f'{SITE}/articles/{slug}' if slug else f'{SITE}/articles/'
    tocH='<nav class="toc" aria-label="目次"><p class="tocT">目次</p><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in toc)+'</ol></nav>' if toc else ''
    ld={"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":DATE_,"dateModified":DATE_,"inLanguage":"ja","image":f"{SITE}/{og}","mainEntityOfPage":url,"author":{"@type":"Organization","name":"勝負ラボ（Shoubu Lab）"},"publisher":{"@type":"Organization","name":"勝負ラボ（Shoubu Lab）"}}
    bc=[{"@type":"ListItem","position":1,"name":"BJトレーナー","item":SITE+"/"},{"@type":"ListItem","position":2,"name":"解説記事","item":SITE+"/articles/"}]
    if slug: bc.append({"@type":"ListItem","position":3,"name":crumb_title,"item":url})
    if not slug: ld={"@context":"https://schema.org","@type":"CollectionPage","name":title,"description":desc,"url":url,"inLanguage":"ja"}
    crumb=f'<span class="sep">/</span><a href="/">BJトレーナー</a><span class="sep">/</span>'+(f'<a href="/articles/">解説記事</a><span class="sep">/</span><span>{crumb_title}</span>' if slug else '<span>解説記事</span>')
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#123a2e">
<meta property="og:type" content="{'article' if slug else 'website'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="勝負ラボ">
<meta property="og:locale" content="ja_JP">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/{og}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":bc},ensure_ascii=False)}</script>
<link rel="stylesheet" href="/legal.css?v=j936">
<link rel="stylesheet" href="/articles/articles.css">
{GA}
<style>
{SLT_CSS}</style>
</head>
<body class="art">
<div class="doc">
  <nav class="crumb">
    <span class="brand">勝負ラボ<small>Shoubu Lab</small></span>
    {crumb}
  </nav>
  <main class="card">
    <h1>{h1}</h1>
    <p class="updated">公開日・最終更新日：{JD}</p>
    {NOTICE}
{body}
  </main>
{NAV.split('<script>',1)[0].rstrip()}
  <footer class="pagefoot">
    <a href="/">BJトレーナー</a>
    <a href="/articles/">解説記事</a>
    <a href="/privacy">プライバシーポリシー</a>
    <a href="/disclaimer">免責事項</a>
    <a href="/operator">運営者情報</a>
    <a href="/contact">お問い合わせ</a>
    <span class="cw">© 2026 勝負ラボ（Shoubu Lab）</span>
  </footer>
<script>{NAV.split('<script>',1)[1]}
</div>
</body>
</html>
"""
