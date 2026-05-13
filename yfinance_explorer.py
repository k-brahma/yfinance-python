"""yfinance の各種 API を対話的に試すための探索用スクリプト。

Apple (`AAPL`) を対象に、企業情報、ニュース、保有者情報、業績、
配当、オプション、価格履歴などを順番に取得して標準出力へ表示する。
ネットワーク呼び出し回数が多く、主用途は API の挙動確認である。
"""

import time

import yfinance as yf

# ティッカーシンボル
ticker_symbol = "AAPL"

# Tickerオブジェクトを作成
ticker = yf.Ticker(ticker_symbol)

print("ティッカー情報:")
try:
    print(ticker.info)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"ティッカー情報の取得中にエラーが発生しました: {e}")
    print("少し待ってから再度実行するか、リクエスト頻度を減らしてください。")
    exit()

print("\nニュース:")
try:
    print(ticker.news)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"ニュースの取得中にエラーが発生しました: {e}")

print("\n株主:")
try:
    print(ticker.major_holders)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"株主情報の取得中にエラーが発生しました: {e}")

print("\nインサイダー取引:")
try:
    print(ticker.insider_transactions)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"インサイダー取引情報の取得中にエラーが発生しました: {e}")

print("\n業績:")
try:
    income_stmt = ticker.income_stmt
    if income_stmt is None or income_stmt.empty:
        print("業績データが取得できませんでした。")
    else:
        rows = [row for row in ["Total Revenue", "Operating Income", "Net Income"] if row in income_stmt.index]
        print(income_stmt.loc[rows] if rows else income_stmt)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"業績情報の取得中にエラーが発生しました: {e}")

print("\n四半期業績:")
try:
    quarterly_income_stmt = ticker.quarterly_income_stmt
    if quarterly_income_stmt is None or quarterly_income_stmt.empty:
        print("四半期業績データが取得できませんでした。")
    else:
        rows = [
            row
            for row in ["Total Revenue", "Operating Income", "Net Income"]
            if row in quarterly_income_stmt.index
        ]
        print(quarterly_income_stmt.loc[rows] if rows else quarterly_income_stmt)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"四半期業績情報の取得中にエラーが発生しました: {e}")

print("\nバランスシート:")
try:
    print(ticker.balance_sheet)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"バランスシート情報の取得中にエラーが発生しました: {e}")

print("\n四半期バランスシート:")
try:
    print(ticker.quarterly_balance_sheet)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"四半期バランスシート情報の取得中にエラーが発生しました: {e}")

print("\nキャッシュフロー:")
try:
    print(ticker.cashflow)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"キャッシュフロー情報の取得中にエラーが発生しました: {e}")

print("\n四半期キャッシュフロー:")
try:
    print(ticker.quarterly_cashflow)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"四半期キャッシュフロー情報の取得中にエラーが発生しました: {e}")

print("\n推奨:")
try:
    print(ticker.recommendations)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"推奨情報の取得中にエラーが発生しました: {e}")

print("\nカレンダー:")
try:
    print(ticker.calendar)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"カレンダー情報の取得中にエラーが発生しました: {e}")

# 株価データをダウンロードする
print("\n過去1年間のAAPLの株価データ:")
try:
    data = yf.download(ticker_symbol, period="1y", auto_adjust=False)
    print(data)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"過去1年間の株価データのダウンロード中にエラーが発生しました: {e}")

print("\n2024年のAAPLの株価データ:")
try:
    data_specific_date = yf.download(
        ticker_symbol,
        start="2024-01-01",
        end="2024-12-31",
        auto_adjust=False,
    )
    print(data_specific_date)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"2024年の株価データのダウンロード中にエラーが発生しました: {e}")

tickers = ["AAPL", "MSFT", "GOOG"]
print("\n過去1年間のAAPL, MSFT, GOOGの株価データ:")
try:
    data_multiple = yf.download(tickers, period="1y", auto_adjust=False)
    print(data_multiple)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"複数ティッカーの株価データのダウンロード中にエラーが発生しました: {e}")

print("\n過去1年間のAAPLの調整済み終値:")
try:
    data_adj_close = yf.download(ticker_symbol, period="1y", auto_adjust=False)["Adj Close"]
    print(data_adj_close)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"調整済み終値の取得中にエラーが発生しました: {e}")

# 配当と株式分割の情報を取得する
print("\n配当:")
try:
    print(ticker.dividends)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"配当情報の取得中にエラーが発生しました: {e}")

print("\n株式分割:")
try:
    print(ticker.splits)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"株式分割情報の取得中にエラーが発生しました: {e}")

# オプションデータを取得する
print("\nオプション:")
available_options = ()
try:
    available_options = ticker.options
    print(available_options)
    time.sleep(1)  # 1秒待つ
except Exception as e:
    print(f"オプション情報の取得中にエラーが発生しました: {e}")

if available_options:
    selected_expiration = available_options[0]
    try:
        option_chain = ticker.option_chain(selected_expiration)
        print(f"\n{selected_expiration} 満期日のオプション:")
        print(option_chain)
        time.sleep(1)  # 1秒待つ
    except Exception as e:
        print(f"特定の満期日のオプション情報の取得中にエラーが発生しました: {e}")
else:
    print("満期日が取得できなかったため、特定満期日のオプション取得をスキップします。")

print("\n完了")
