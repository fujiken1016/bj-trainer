J787（2026-11-29）BJ 解説記事3本の数字の出どころ。再現手順:
  node sim.js ../../index.html <classic|freebet> <rounds> <seed> [resplitAces 0|1] [pen]   … 本アプリの decide() でシミュレーション（STRAT=mimic|nobust|stand15、CH17=1、CSUR=none）
  python3 dealer_exact.py > out/dealer_exact.json     … ディーラー最終結果の厳密計算（6D/無限・S17/H17・ピーク後）
  python3 dealer_mc.py / dealer_overall_mc.py          … 別方式（乱数）での検算
  python3 ev_table.py ; node chart.js ../../index.html late > out/chart_late.json ; node chart_fb.js ../../index.html > out/chart_fb.json
  python3 analyze.py out/classic_11.json out/classic_12.json > out/analysis.json
  python3 build_all.py   … ../../articles/*.html を out/*.json から書き出す
out/ の *.json が記事に載せた数字の実測値（2シード×8,000万ラウンド ほか）。
