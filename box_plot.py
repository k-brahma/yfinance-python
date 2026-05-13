"""主要銘柄の株価分布と日次リターン分布を箱ひげ図で可視化する。

トヨタ、ソニー、ソフトバンクの 1 年分の終値を Yahoo Finance から取得し、
欠損補完と日次リターン計算を行ったうえで、株価分布とリターン分布を
2 段の箱ひげ図として描画する。出力画像は `results/stock_price_return_boxplot.png`
へ保存される。
"""

import os
import random
import time
from datetime import datetime, timedelta

import japanize_matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

# 結果保存用ディレクトリの作成
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

# 日付範囲を動的に設定（今日から1年前まで）
end_date = datetime.now().strftime("%Y-%m-%d")
start_date = (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")
print(f"データ取得期間: {start_date} から {end_date}")

# 日本の主要企業のデータ取得
tickers = {"トヨタ": "7203.T", "ソニー": "6758.T", "ソフトバンク": "9984.T"}

# データ取得とデータフレーム作成
data = pd.DataFrame()  # 空のDataFrameを作成

# データ取得の試行回数
max_retries = 3

for name, ticker in tickers.items():
    success = False
    retry_count = 0

    while not success and retry_count < max_retries:
        try:
            print(f"{name}({ticker})のデータを取得中... 試行 {retry_count + 1}/{max_retries}")
            df = yf.download(
                ticker,
                start=start_date,
                end=end_date,
                progress=False,
                auto_adjust=False,
            )

            if df.empty:
                print(f"警告: {name}({ticker})のデータが空です。")
                retry_count += 1
                time.sleep(2 + random.random() * 3)  # ランダムな待機時間を追加
                continue

            data[name] = df["Close"]  # 各企業の終値をカラムとして追加
            success = True
            print(f"{name}のデータ取得成功（{len(df)}行）")

        except Exception as e:
            print(f"エラー: {name}({ticker})のデータ取得に失敗しました - {str(e)}")
            retry_count += 1
            time.sleep(2 + random.random() * 3)  # ランダムな待機時間を追加

    if not success:
        print(
            f"警告: {name}({ticker})のデータは最大試行回数後も取得できませんでした。ダミーデータを使用します。"
        )
        # ダミーデータを生成（テスト用）
        dummy_dates = pd.date_range(start=start_date, end=end_date, freq="B")
        dummy_values = pd.Series(
            [random.uniform(1000, 5000) for _ in range(len(dummy_dates))], index=dummy_dates
        )
        data[name] = dummy_values

    # APIレート制限を回避するための待機
    time.sleep(1)

# 欠損値を処理
if not data.empty:
    # 前方向に欠損値を埋める
    data = data.interpolate(method="linear")
    # 前後の値で補完できない場合は0で埋める
    data = data.fillna(0)

# データがあるか確認
if data.empty:
    print("エラー: データが取得できませんでした。")
    exit(1)

# 日次リターンの計算
returns = data.pct_change().dropna()

# 箱ひげ図の作成
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

# 株価の箱ひげ図 (Matplotlib 3.9以降の更新に対応)
ax1.boxplot([data[col].dropna() for col in data.columns], tick_labels=data.columns)
current_year = datetime.now().year
ax1.set_title(f"株価分布（{current_year-1}～{current_year}年）")
ax1.set_ylabel("株価（円）")

# リターンの箱ひげ図 (Matplotlib 3.9以降の更新に対応)
ax2.boxplot([returns[col].dropna() for col in returns.columns], tick_labels=returns.columns)
ax2.set_title(f"日次リターン分布（{current_year-1}～{current_year}年）")
ax2.set_ylabel("リターン（%）")

plt.tight_layout()

# グラフの保存
save_path = os.path.join(RESULTS_DIR, "stock_price_return_boxplot.png")
plt.savefig(save_path)
print(f"箱ひげ図を保存しました: {save_path}")

plt.show()  # グラフの表示
