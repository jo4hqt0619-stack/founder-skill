# ブリーフ 2026-12-28
- 対象の取引日: 2026-12-28（月）寄り前（作成 09:10 ET ごろ。通常取引は 09:30 ET から）。12/24（木）短縮取引、12/25（金）休場のあとの最初の通常取引日。夜間取引は 12/27（日）21:00 ET から開いている。年末の週（1/1 休場）。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: **market/candidates.md**（2026-12-27 research で作り直し。GE・META・WELL・FTNT・CTAS・AVGO の6銘柄。同時保有は4銘柄まで、AI 設備投資の META・AVGO からは1つ、FTNT は1株、WELL と CTAS は合計4株まで）。必ず読むこと。
- 既存の成績表: market/track-record.md
- 直近のレポート: market/research/2026-12-27/（research-report.md、risk.md、technicals.md、stocks/ など）。前回 research からの変化を中心に書く。
- ウォッチ（前回外した・見送り）: JBL（SMA200 308.10 回復で再評価）、GOOGL（終値 301.68 超えで再評価）、CHWY。
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-28/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、**最新は 2026-12-24 終値のまま**（12/25 休場、12/26・27 は週末）。取得 2026-12-28 09:05 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM GE META WELL FTNT CTAS AVGO JBL GOOGL CHWY XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/2026-12-28/indicators-all.md
  **寄り前・夜間取引の値**は日足に入っていない。使うなら出典と時刻、セッション名（夜間 / プレ）を付ける。取れなければ「未取得」。
  **Tiingo の残り枠**: 1時間50回、1回の実行で最大40銘柄。今回すでに 27回使った（09:05 ET 時点）。**新しく取ってよいのはスクリーナーだけで、最大10銘柄まで**。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-28" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json ... --out market/2026-12-28/<自分のファイル名>-indicators.md`（indicators.md はテクニカル担当専用）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3074 --risk-pct 1 --max-position-pct 20 --out market/2026-12-28/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,074 ドル（USD/JPY 162.65、Tiingo fx top mid、2026-12-28 14:05:46 UTC = 09:05 ET）
  - 1回の損失上限: 口座の1% ≈ 30.7 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認。前回 research は「同時4銘柄まで」）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
