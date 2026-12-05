#!/usr/bin/env python3
"""paths.py — 專案路徑單一入口（Gec_ai 四類分層標準，2026-09-08）

規則：本專案所有程式碼只准從這裡拿目錄，不准自己拼 `/app/x.json`、`os.path.join(BASE, "x.json")`。
    from paths import LOGS_DIR, DATA_DIR, STATE_DIR, OUTPUT_DIR, logs, data, state, output
    json.dump(obj, open(output("market_temperature.json"), "w"))

四類：
    logs/    執行日誌（.log）
    data/    外部輸入與快取（API 抓回、手動維護的輸入、回填歷史）
    state/   程式自己寫又讀回的執行狀態（anchor／cooldown／cache 指標）
    output/  給下游用的產物（下游專案一律讀這裡，不靠 cron cp 複本）

可用環境變數覆蓋（容器或測試時）：<PROJECT>_LOGS_DIR／_DATA_DIR／_STATE_DIR／_OUTPUT_DIR，或通用 LOGS_DIR／DATA_DIR／STATE_DIR／OUTPUT_DIR。
唯讀掛載下 makedirs 失敗不炸（只影響「目錄不存在」的寫入者，讀取者不受影響）。
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.basename(BASE_DIR).upper().replace("-", "_")


def _dir(kind: str) -> str:
    env_specific = os.environ.get(f"{PROJECT}_{kind.upper()}_DIR")
    env_generic = os.environ.get(f"{kind.upper()}_DIR")
    p = env_specific or env_generic or os.path.join(BASE_DIR, kind)
    try:
        os.makedirs(p, exist_ok=True)
    except OSError:
        pass
    return p


LOGS_DIR = _dir("logs")
DATA_DIR = _dir("data")
STATE_DIR = _dir("state")
OUTPUT_DIR = _dir("output")


def logs(*parts: str) -> str:
    return os.path.join(LOGS_DIR, *parts)


def data(*parts: str) -> str:
    return os.path.join(DATA_DIR, *parts)


def state(*parts: str) -> str:
    return os.path.join(STATE_DIR, *parts)


def output(*parts: str) -> str:
    return os.path.join(OUTPUT_DIR, *parts)


if __name__ == "__main__":
    for k, v in (("LOGS_DIR", LOGS_DIR), ("DATA_DIR", DATA_DIR), ("STATE_DIR", STATE_DIR), ("OUTPUT_DIR", OUTPUT_DIR)):
        print(f"{k:11s} {v}")
