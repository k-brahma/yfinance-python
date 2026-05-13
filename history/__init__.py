"""四半期株価履歴スクリプト向けの共通 API を公開するパッケージ。

各銘柄ごとの薄いエントリポイントから共通ダウンロード処理を呼び出すため、
`RESULTS_DIR`、四半期集計関数、実行ラッパーを再公開している。
"""

from .common import RESULTS_DIR, fetch_and_plot_stock_data, run_history_script

__all__ = ["RESULTS_DIR", "fetch_and_plot_stock_data", "run_history_script"]
