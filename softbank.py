"""ソフトバンクグループの四半期株価履歴を生成するエントリポイント。

`history.common` の共通処理を使い、2015 年から 2024 年までの四半期末終値を
取得して、CSV とグラフ画像を `results/` 配下へ保存する。
"""

from history.common import run_history_script


def main():
    return run_history_script(
        ticker="9984.T",
        ticker_name="ソフトバンクグループ",
        start_date="2015-01-01",
        end_date="2024-12-31",
    )


if __name__ == "__main__":
    raise SystemExit(main())
