#!/bin/bash
# J862: articles/ で実行。cell_jobs.txt の各行＝「出力名 ゲームデッキ 表デッキ 種類 値 上札 行動A 行動B ラウンド/組合せ seed」。6並列
cd "$(dirname "$0")/.."
cat j862/cell_jobs.txt | xargs -P 6 -L 1 bash -c 'node j862/sim_cell.js ../../index.html $1 $2 $3 $4 $5 $6 $7 $8 $9 > out/$0.json && echo done $0'
