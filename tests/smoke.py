"""小手動動腦冒煙測試：每個關卡跑多個 seed，每題把正確卡片放進格子，確認新題型出得來、答案放得進、能走到「全部完成」。
用法：EasonOS/tools/browser_lab/.venv_py314/bin/python -I tests/smoke.py src/index.html"""
import sys, json, pathlib, os
from playwright.sync_api import sync_playwright
page_path = pathlib.Path(sys.argv[1]).resolve()
bad, seen = [], {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/google/chrome/chrome', args=['--headless=new'])   # 用主機已裝的 Chrome，不另外下載 playwright 瀏覽器
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    pg.add_init_script("window.__HG_TEST = true; window.speechSynthesis && (speechSynthesis.speak = () => {});")
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(page_path.as_uri()); pg.wait_for_function('window.__HG && window.__HG.ready')
    ids = pg.evaluate('__HG.levels().map(l => l.id)')
    if os.environ.get('LEVELS'): ids = [i for i in ids if i in os.environ['LEVELS'].split(',')]   # 只跑指定關卡，例 LEVELS=g1,g2
    shot_dir = pathlib.Path(__file__).resolve().parent.parent / 'output' / 'smoke_shots'; shot_dir.mkdir(parents=True, exist_ok=True)
    shot_keys = {'時鐘': 'clock', '部和': 'radical', '×': 'times'}   # 新題型第一次出現時截一張圖，給人看畫面對不對
    for lid in ids:
        print('關卡', lid, flush=True)
        for seed in range(1, int(sys.argv[2]) + 1 if len(sys.argv) > 2 else 9):   # seed 數可給第二個參數，預設 8
            pg.evaluate(f'__HG.start("{lid}", {seed})')
            for _ in range(12):
                st = pg.evaluate('__HG.state()')
                if st['phase'] != 'play': break
                seen.setdefault(lid, set()).add(st['prompt'].split('：')[0][:8])
                for kw, nm in shot_keys.items():
                    f = shot_dir / f'{lid}_{nm}.png'
                    if kw in st['prompt'] and not f.exists(): pg.wait_for_timeout(400); pg.screenshot(path=str(f))
                # 每個格子：把它接受的卡片，依容量放進去（用滑鼠拖）
                for sl in st['slots']:
                    for cid in sl['accepts'][: sl['cap']]:
                        c = next(x for x in pg.evaluate('__HG.state()')['cards'] if x['id'] == cid)
                        s2 = next(x for x in pg.evaluate('__HG.state()')['slots'] if x['id'] == sl['id'])
                        W, H = 1280, 900
                        pg.mouse.move((c['x'] + c['w'] / 2) * W, (c['y'] + c['h'] / 2) * H); pg.mouse.down()
                        pg.mouse.move((s2['x'] + s2['w'] / 2) * W, (s2['y'] + s2['h'] / 2) * H, steps=4); pg.mouse.up()
                        pg.wait_for_timeout(30)
                pg.wait_for_timeout(1300)
            st = pg.evaluate('__HG.state()')
            if st['phase'] not in ('done', 'rest'):
                bad.append((lid, seed, st['phase'], st['q_index'], st['prompt'], [s['label'] for s in st['slots']]))
    b.close()
print('頁面錯誤', errs[:5])
for k, v in seen.items():
    print(k, len(v), '種題目開頭；新題型：', {nm: any(kw in x for x in v) for kw, nm in shot_keys.items()})
    print('  ', sorted(v, key=lambda x: (x[0].isdigit(), x))[:15])   # 中文題目排前面，數字算式排後面，避免新題型被截掉看不到
print('沒走到完成的回合', len(bad)); [print(x) for x in bad[:10]]
sys.exit(1 if bad or errs else 0)
