#!/bin/bash
# J862: articles/ で実行（bash j862/run_all.sh）。jobs.txt の各行＝「出力名 ラウンド数 シード 環境変数…」を8並列で回す
cd "$(dirname "$0")/.."
cat j862/jobs.txt | xargs -P 8 -L 1 bash -c 'out=$0; N=$1; SEED=$2; shift 2; env "$@" node j862/sim_j862.js ../../index.html classic $N $SEED 0 4.5 > out/$out.json && echo done $out'
