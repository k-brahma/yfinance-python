"""複数シンボルの取得可否と直近推移をまとめて確認するサンプル。

日経平均、TOPIX、主要日本株、Apple を対象に、直近 30 日程度の価格履歴を
順番に取得して成功したシンボルを採用する。各銘柄の終値チャートと、
複数銘柄の正規化比較チャートを `results/` 配下へ保存する。
"""

import os
import time
from datetime import datetime, timedelta

import japanize_matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

# 結果保存用ディレクトリの作成
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

print("日本語表示対応を有効化しました")

# データ取得対象のティッカー
tickers_list = [
    # 日経平均
    {"name": "日経平均", "symbols": ["^N225"]},
    # TOPIX
    {"name": "TOPIX", "symbols": ["1475.T"]},
    # 個別銘柄
    {"name": "トヨタ", "symbols": ["7203.T", "TM"]},
    {"name": "ソニーG", "symbols": ["6758.T", "SONY"]},
    {"name": "ソフトバンクG", "symbols": ["9984.T", "SFTBY"]},
    # テスト用に米国株を追加
    {"name": "アップル", "symbols": ["AAPL"]},
]

# 過去の日付範囲を設定（現在から過去30日間）
end_date = datetime.now() - timedelta(days=1)  # 昨日までのデータを取得
start_date = end_date - timedelta(days=30)

print("=" * 60)
print(f"Yahoo Finance データ取得テスト")
print(f"対象期間: {start_date.strftime('%Y-%m-%d')} ～ {end_date.strftime('%Y-%m-%d')}")
print("=" * 60)

# データフレームを格納するディクショナリ
success_data = {}

# すべてのティッカーグループに対してデータ取得を試行
for ticker_group in tickers_list:
    name = ticker_group["name"]
    symbols = ticker_group["symbols"]

    print(f"\n{name} のデータを取得中...")
    success = False

    # 各シンボルを順番に試す
    for symbol in symbols:
        if success:
            break

        print(f"  シンボル {symbol} で試行中...")

        try:
            # yfinance 1.2系では内部セッション管理に任せる
            ticker = yf.Ticker(symbol)
            data = ticker.history(
                start=start_date.strftime("%Y-%m-%d"),
                end=end_date.strftime("%Y-%m-%d"),
                interval="1d",
                auto_adjust=False,
            )

            # リクエスト制限回避のため少し待機
            time.sleep(1)

            if data.empty:
                print(f"  シンボル {symbol}: データが空です")
                continue

            # 最新の株価情報を表示
            latest = data.iloc[-1]
            print(f"  シンボル {symbol}: 成功 - {len(data)}行のデータを取得")
            print(f"  最新日付: {data.index[-1].strftime('%Y-%m-%d')}")
            print(f"  終値: {latest['Close']:.2f}")

            # 成功したデータを保存
            success_data[name] = {"symbol": symbol, "data": data}
            success = True

            # 簡単なチャートを描画
            plt.figure(figsize=(10, 5))
            plt.plot(data.index, data["Close"])
            plt.title(f"{name} ({symbol}) - 終値")
            plt.grid(True)
            plt.xlabel("日付")
            plt.ylabel("価格")
            plt.tight_layout()

            # チャートを保存
            save_path = os.path.join(
                RESULTS_DIR, f"{name}_{symbol.replace('^', 'index_').replace('.', '_')}.png"
            )
            plt.savefig(save_path)
            print(f"  チャート保存: {save_path}")
            plt.close()

        except Exception as e:
            print(f"  シンボル {symbol}: エラー発生: {str(e)}")

    if not success:
        print(
            f"  結果: {name} のデータ取得に失敗しました。すべてのシンボルを試しましたが成功しませんでした。"
        )

    print("-" * 50)

# 取得に成功したデータで比較チャートを作成
if len(success_data) > 1:
    print("\n複数銘柄の比較チャートを作成中...")

    plt.figure(figsize=(12, 6))

    for name, info in success_data.items():
        data = info["data"]
        symbol = info["symbol"]

        # 最初の日を100として正規化
        normalized = data["Close"] / data["Close"].iloc[0] * 100
        plt.plot(data.index, normalized, label=f"{name} ({symbol})")

    plt.title("銘柄比較チャート（初日を100として正規化）")
    plt.xlabel("日付")
    plt.ylabel("正規化価格 (初日=100)")
    plt.legend()
    plt.grid(True)

    # 比較チャートを保存
    save_path = os.path.join(RESULTS_DIR, "comparison_chart.png")
    plt.savefig(save_path)
    print(f"比較チャート保存: {save_path}")
    plt.show()

print("\n処理が完了しました。")

# 成功した銘柄数を表示
print(f"取得成功: {len(success_data)}/{len(tickers_list)} 銘柄")

# 取得結果の要約
if success_data:
    print("\n取得成功銘柄:")
    for name, info in success_data.items():
        print(f"- {name} ({info['symbol']}): {len(info['data'])}行のデータ")
