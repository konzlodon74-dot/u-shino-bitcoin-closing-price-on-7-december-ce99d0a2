# One exact BTC/USDT daily close call for 7 December 2026 (Binance).
import os

LINE = "$97,438 — reclaiming the $96.8k weekly support after two higher closes, with spot ETF inflows absorbing weekend spot selling into thin Sunday order books."

assert 1 <= len(LINE) <= 240
assert "\n" not in LINE and "\r" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
