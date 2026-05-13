"""1 銘柄だけを対象にした最小の yfinance サンプル。

トヨタ自動車の直近 3 か月の終値を取得し、末尾数行を標準出力へ表示したうえで、
折れ線グラフを `results/simple_sample_toyota.png` に保存して表示する。
demo160 の入口として読めるよう、処理は数十行の最小構成にしている。
"""

from datetime import datetime, timedelta
from pathlib import Path

import japanize_matplotlib
import matplotlib.pyplot as plt
import yfinance as yf

RESULTS_DIR = Path(__file__).with_name("results")
RESULTS_DIR.mkdir(exist_ok=True)

ticker = "7203.T"
ticker_name = "トヨタ自動車"
end_date = datetime.now().date()
start_date = end_date - timedelta(days=90)

stock_data = yf.download(
    ticker,
    start=start_date.isoformat(),
    end=end_date.isoformat(),
    progress=False,
    auto_adjust=False,
)
close_prices = stock_data["Close"]
if hasattr(close_prices, "columns"):
    close_prices = close_prices.iloc[:, 0]
close_prices = close_prices.dropna()

if close_prices.empty:
    raise SystemExit(f"{ticker_name}({ticker}) の終値データを取得できませんでした。")

print(f"{ticker_name}({ticker}) の終値データ:")
print(close_prices.tail())

plt.figure(figsize=(10, 4))
plt.plot(close_prices.index, close_prices.values, marker="o")
plt.title(f"{ticker_name}の直近3か月の終値")
plt.xlabel("日付")
plt.ylabel("株価（円）")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

save_path = RESULTS_DIR / "simple_sample_toyota.png"
plt.savefig(save_path, dpi=150)
print(f"\nチャート保存: {save_path}")
plt.show()
