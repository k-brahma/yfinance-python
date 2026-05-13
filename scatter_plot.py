"""日経平均と TOPIX の関係を散布図で可視化する。

直近 1 年の日経平均と TOPIX 連動 ETF の終値を取得し、同日データを結合して
散布図、相関係数、回帰直線を描画する。取得失敗時はダミーデータを生成し、
出力画像を `results/nikkei_topix_scatter.png` へ保存する。
"""

import os
import random
import time
from datetime import datetime, timedelta

import japanize_matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

# 結果保存用ディレクトリの作成
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

# 日付範囲を動的に設定（今日から1年前まで）
end_date = datetime.now().strftime("%Y-%m-%d")
start_date = (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")
print(f"データ取得期間: {start_date} から {end_date}")

# データ取得の試行回数
max_retries = 3

# 日経平均データを取得
nikkei_data = None
for attempt in range(max_retries):
    try:
        print(f"日経平均データを取得中... 試行 {attempt + 1}/{max_retries}")
        nikkei_data = yf.download(
            "^N225",
            start=start_date,
            end=end_date,
            progress=False,
            auto_adjust=False,
        )["Close"]
        if not nikkei_data.empty:
            print(f"日経平均データの取得成功（{len(nikkei_data)}行）")
            break
        print("警告: 日経平均データが空です。再試行します。")
    except Exception as e:
        print(f"エラー: 日経平均データの取得に失敗しました - {str(e)}")
    time.sleep(2 + random.random() * 3)  # ランダムな待機時間を追加

# TOPIXデータを取得
topix_data = None
for attempt in range(max_retries):
    try:
        print(f"TOPIXデータを取得中... 試行 {attempt + 1}/{max_retries}")
        topix_data = yf.download(
            "1475.T",
            start=start_date,
            end=end_date,
            progress=False,
            auto_adjust=False,
        )["Close"]
        if not topix_data.empty:
            print(f"TOPIXデータの取得成功（{len(topix_data)}行）")
            break
        print("警告: TOPIXデータが空です。再試行します。")
    except Exception as e:
        print(f"エラー: TOPIXデータの取得に失敗しました - {str(e)}")
    time.sleep(2 + random.random() * 3)  # ランダムな待機時間を追加

# データが取得できなかった場合のダミーデータ生成
if nikkei_data is None or nikkei_data.empty:
    print("警告: 日経平均データを取得できませんでした。ダミーデータを使用します。")
    dates = pd.date_range(start=start_date, end=end_date, freq="B")
    nikkei_data = pd.Series([random.uniform(25000, 35000) for _ in range(len(dates))], index=dates)

if topix_data is None or topix_data.empty:
    print("警告: TOPIXデータを取得できませんでした。ダミーデータを使用します。")
    dates = pd.date_range(start=start_date, end=end_date, freq="B")
    topix_data = pd.Series([random.uniform(1700, 2500) for _ in range(len(dates))], index=dates)

# concat で結合（インデックスが保持される）
df = pd.concat([nikkei_data, topix_data], axis=1)
df.columns = ["日経平均", "TOPIX"]
df = df.dropna()  # 欠損値を除去

# 散布図の作成
plt.figure(figsize=(10, 6))
plt.scatter(df["日経平均"], df["TOPIX"], alpha=0.5)
current_year = datetime.now().year
plt.title(f"日経平均株価とTOPIXの関係（{current_year-1}～{current_year}年）")
plt.xlabel("日経平均")
plt.ylabel("TOPIX")

# 相関係数を計算して表示
correlation = df["日経平均"].corr(df["TOPIX"])
plt.text(0.05, 0.95, f"相関係数: {correlation:.2f}", transform=plt.gca().transAxes)

# 回帰直線を追加
z = np.polyfit(df["日経平均"], df["TOPIX"], 1)
p = np.poly1d(z)
plt.plot(df["日経平均"], p(df["日経平均"]), "r--", alpha=0.8)

# グラフを保存
save_path = os.path.join(RESULTS_DIR, "nikkei_topix_scatter.png")
plt.savefig(save_path)
print(f"散布図を保存しました: {save_path}")

plt.show()
