<!-- スクリーナー用 -->
出典: Tiingo end-of-day（https://api.tiingo.com/tiingo/daily/<ticker>/prices）、最新足 2026-12-22 終値。JBL・MU・META は 2026-12-23 08:40 ET に取得、PAYX・ACN・AEHR・STZ・NKE・KBH・LEN は決算担当が 08:39 ET に取得したファイルを再利用。計算は indicators.py（調整後終値ベース）。
未取得（Tiingo が `{"detail":"Error: You have run over your hourly request allocation. Please upgrade at https://api.tiingo.com/pricing to have your limits increased."}` を返した。08:40〜08:41 ET）: GOOGL, NFLX, XOM, CVX, COP, ORCL, MSFT, CRM, MP, AVGO, NVDA, CDNS, GAP, TMUS。

# Technicals

Computed by indicators.py from the CSVs given. Labels are mechanical rules, not advice.

| ticker | date | close | 1d | 5d | 20d | vs 52w high | RSI14 | vol x avg | trend | labels |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| JBL | 2026-12-22 | 298.54 | -4.1% | +25.7% | +23.2% | -30.4% | 64 | 1.0 | mixed | below-200d |
| MU | 2026-12-22 | 773.91 | -3.3% | +4.1% | +9.4% | -38.3% | 51 | 0.7 | down | downtrend |
| META | 2026-12-22 | 732.04 | +1.3% | +11.3% | +22.6% | -6.1% | 68 | 0.8 | up | - |
| PAYX | 2026-12-22 | 109.50 | +1.9% | +2.9% | -2.7% | -13.6% | 44 | 2.2 | mixed | unusual-volume |
| ACN | 2026-12-22 | 223.75 | +2.3% | -1.8% | +0.7% | -20.9% | 44 | 0.7 | mixed | - |
| AEHR | 2026-12-22 | 52.06 | -10.0% | +20.1% | +7.3% | -64.7% | 50 | 0.9 | down | downtrend |
| STZ | 2026-12-22 | 132.92 | -0.0% | -5.6% | -3.6% | -19.4% | 36 | 0.7 | mixed | below-200d |
| NKE | 2026-12-22 | 32.62 | +0.7% | -3.5% | -2.3% | -50.5% | 40 | 1.0 | down | downtrend |
| KBH | 2026-12-22 | 38.70 | +2.7% | -5.3% | -16.5% | -41.9% | 31 | 2.4 | down | downtrend, unusual-volume |
| LEN | 2026-12-22 | 62.76 | -0.2% | -12.2% | -23.3% | -48.5% | 23 | 1.2 | down | oversold, downtrend |

| ticker | SMA20 | SMA50 | SMA200 | ATR14 | 52w low | 52w high | bars |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| JBL | 256.04 | 261.75 | 307.61 | 14.32 | 213.22 | 428.70 | 271 |
| MU | 729.07 | 782.96 | 806.34 | 59.86 | 267.98 | 1254.60 | 271 |
| META | 658.38 | 649.12 | 627.91 | 25.58 | 519.02 | 779.20 | 271 |
| PAYX | 112.84 | 113.13 | 104.61 | 3.34 | 82.65 | 126.68 | 271 |
| ACN | 235.31 | 239.88 | 189.76 | 11.89 | 115.85 | 282.95 | 271 |
| AEHR | 48.59 | 54.44 | 77.92 | 4.91 | 19.90 | 147.40 | 271 |
| STZ | 140.89 | 138.94 | 137.35 | 3.47 | 109.77 | 164.89 | 271 |
| NKE | 34.54 | 36.02 | 40.38 | 1.14 | 31.33 | 65.95 | 271 |
| KBH | 44.51 | 45.89 | 50.54 | 1.80 | 37.38 | 66.59 | 271 |
| LEN | 75.72 | 80.33 | 84.50 | 3.08 | 61.26 | 121.98 | 271 |
