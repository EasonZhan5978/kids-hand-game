# kids_hand_game（小手動動腦）

給 3～8 歲小孩的網頁遊戲：題目唸出來，用鏡頭隔空捏卡片（或滑鼠／觸控）放到對的格子；每個關卡對照教育部課綱。
線上版：https://kids-hand-game.skybulejx.workers.dev/（Cloudflare Workers）。2026-12-05 EasonZhan「要 請換上去」→ 已發佈新版；發佈法 `bash deploy/deploy.sh`（先把線上版留底到 archive/、wrangler deploy、抓線上比對；這台已用 wrangler login 登入他的 Cloudflare）。

- 2026-12-05 建這個資料夾：原本只有線上版和搶救備份（`/bulk/recovered/kids-hand-game/index_live_20261112.html`），EasonZhan「上網找相關學習的資料，讓小手動動腦知識豐富一點」＋「九九乘法表蠻重要的」。
- 課綱對照與這次加了什麼：`docs/curriculum_map.md`
- GitHub：https://github.com/EasonZhan5978/kids-hand-game （公開倉庫：2026-12-05 EasonZhan「放上github倉庫吧」先建私人，同日「可以公開，沒有關係」改公開）；每天 23:40 pc_jobs snapshot 自動存本機版本（只提交不推），推上 GitHub 要手動 `git push`

授權：MIT（LICENSE，2026-12-05 EasonZhan「依您的建議」）。

## 預計目錄樹
```
kids_hand_game/
├── LICENSE                 MIT 授權
├── src/index.html          開發中的版本（單一檔案，含題庫、題型、關卡）
├── archive/                線上版留底（index_live_20261112.html＝12/05 改之前；index_live_<時間>.html＝每次發佈前自動留底）
├── deploy/                 發佈到 Cloudflare：worker.js（回網頁＋鏡頭權限標頭）、wrangler.toml、deploy.sh（index.html 是發佈時複製的）
├── references/curriculum/  官方課綱原檔（國教院數學、國語文）與抽出的文字
├── docs/curriculum_map.md  每個關卡對應的課綱條文、出處、這次加的題庫
├── tests/smoke.py          用主機 Chrome 無頭模式把每個關卡實際玩完（每關預設 8 個 seed）
└── logs/ output/ data/ state/ scripts/   new_project.sh 骨架（目前沒用到）
```

## 測試
`/workspace/EasonOS/tools/browser_lab/.venv_py314/bin/python -I tests/smoke.py src/index.html`：全部回合都走到「完成」且頁面沒有錯誤才回 0。
