#!/bin/bash
# J891: articles/ で実行。同じシャッフルで2つの打ち方を打ち比べる（対にした比較）。jobs.txt と jobs_h17.txt は H17（CH17=1）、jobs_s17.txt は S17。
cd "$(dirname "$0")/.."
for f in jobs.txt jobs_h17.txt; do CH17=1 xargs -P 6 -L 1 bash -c 'node j862/sim_cell.js ../../index.html $1 $2 $3 $4 $5 $6 $7 $8 $9 > out/j891_$0.json && echo done $0' < j891/$f; done
xargs -P 6 -L 1 bash -c 'node j862/sim_cell.js ../../index.html $1 $2 $3 $4 $5 $6 $7 $8 $9 > out/j891_$0.json && echo done $0' < j891/jobs_s17.txt
