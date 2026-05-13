"""四半期株価履歴スクリプトで共有する取得・保存・描画処理。

指定ティッカーの終値を Yahoo Finance から取得し、四半期末へリサンプルして
CSV と折れ線グラフを `results/` へ保存する。個別銘柄スクリプトは
このモジュールの `run_history_script()` を呼ぶだけで同じ出力形式を得られる。
"""

from pathlib import Path

import japanize_matplotlib  # 日本語フォント対応
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def fetch_and_plot_stock_data(ticker, ticker_name, start_date, end_date):
    print(f"{ticker_name}({ticker})の四半期データを取得中...")

    try:
        stock_data = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            progress=False,
            auto_adjust=False,
        )
    except Exception as exc:
        print(f"エラー: データ取得中に問題が発生しました - {exc}")
        return None

    if stock_data is None or stock_data.empty:
        print(f"警告: {ticker_name}({ticker})のデータが空です。")
        return None

    close_prices = stock_data[["Close"]]
    quarterly_data = close_prices.resample("QE").last()
    quarterly_data.columns = [ticker_name]

    period_label = f"{start_date[:4]}-{end_date[:4]}"
    print(f"\n{ticker_name}の四半期ごとの株価データ（{period_label}）:")
    print(quarterly_data)

    csv_path = RESULTS_DIR / f"{ticker_name}_quarterly_stock_price.csv"
    quarterly_data.to_csv(csv_path)
    print(f"\nデータをCSVファイルに保存しました: {csv_path}")

    plt.figure(figsize=(12, 6))
    plt.plot(
        quarterly_data.index,
        quarterly_data[ticker_name],
        marker="o",
        linewidth=2,
        markersize=8,
    )
    plt.title(f"{ticker_name}の四半期ごとの株価推移（{period_label}）", fontsize=16)
    plt.xlabel("日付", fontsize=12)
    plt.ylabel("株価（円）", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.ylim(bottom=0)
    plt.ticklabel_format(style="plain", axis="y")
    plt.tight_layout()

    graph_path = RESULTS_DIR / f"{ticker_name}_quarterly_stock_chart.png"
    plt.savefig(graph_path, dpi=300)
    print(f"グラフを保存しました: {graph_path}")
    print("グラフを表示しています...")
    plt.show()

    print("\n統計サマリー:")
    print(quarterly_data.describe())

    return {
        "csv_path": csv_path,
        "graph_path": graph_path,
        "data": quarterly_data,
    }


def run_history_script(ticker, ticker_name, start_date, end_date):
    result = fetch_and_plot_stock_data(
        ticker=ticker,
        ticker_name=ticker_name,
        start_date=start_date,
        end_date=end_date,
    )
    if result is None:
        return 1

    print("\n処理が完了しました。結果は以下のファイルに保存されています:")
    print(f"- CSVデータ: {result['csv_path']}")
    print(f"- グラフ画像: {result['graph_path']}")
    return 0
