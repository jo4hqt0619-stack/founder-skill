# ブリーフ 2026-12-24
- 対象の取引日: 2026-12-24（木）寄り前（作成 09:10 ET ごろ）。**短縮取引で通常取引は 13:00 ET に終了**。12/25 は休場、次の通常取引は 12/28（月）09:30 ET（12/26 は土曜。夜間取引は 12/27（日）21:00 ET から）。※当初「12/26（金）」と誤記し、各メモに伝わった（デスクの訂正）。年末の薄商い。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: market/candidates.md（2026-12-23 作成。META・JBL の2銘柄）。必ず読むこと。
- 既存の成績表: market/track-record.md（META・JBL、追加日 2026-12-23、追加時の株価は 12/22 終値）
- 前回のデイリー: market/2026-12-23/（daily-report.md、risk.md など。前回の見立てとの違いを確かめるのに使う）
- 前回データ待ちだった銘柄: GOOGL・XOM・ORCL・MP（今回は日足あり。再判定する）
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-24/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、最新は 2026-12-23 終値、取得 2026-12-24 09:05〜09:06 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM META JBL GOOGL XOM ORCL MP XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/2026-12-24/indicators-all.md
  **Tiingo の残り枠**: 無料プランは1時間50回。今回すでに 24回使った（09:06 ET 時点）。新しく取ってよいのは **スクリーナーだけ、新規候補の最大8銘柄まで**。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-24" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。
  ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json market/prices/<B>.json ... --out market/2026-12-24/<自分のファイル名>-indicators.md`
  （indicators.md は テクニカル担当専用。出典は「Tiingo end-of-day、取得時刻 <ET>」と書く）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3087 --risk-pct 1 --max-position-pct 20 --out market/2026-12-24/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,087 ドル（USD/JPY 161.95、Tiingo fx top mid、2026-12-24 14:06:08 UTC = 09:06 ET）
  - 1回の損失上限: 口座の1% = 5,000 円 ≈ 30.9 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認（前回からの持ち越し）
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
