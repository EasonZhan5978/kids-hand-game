#!/bin/bash
# 把 src/index.html 發佈到線上（2026-12-05）。用法：bash kids_hand_game/deploy/deploy.sh
# 先備份目前線上版到 archive/index_live_<時間>.html，再複製新版、wrangler deploy、最後抓線上比對。
set -euo pipefail
cd "$(dirname "$0")"
URL=https://kids-hand-game.skybulejx.workers.dev/
TS=$(date +%Y%m%d_%H%M)
curl -sf -m 30 "$URL" -o "../archive/index_live_${TS}.html"   # 留底，出問題用這份換回來
cp ../src/index.html index.html
npx -y wrangler@4 deploy
sleep 5
curl -sf -m 30 "$URL" -o /tmp/kids_live_check.html
cmp -s /tmp/kids_live_check.html index.html && echo "✅ 線上版已是新版" || { echo "❌ 線上內容跟新版不同"; exit 1; }
