# ブリーフ 2026-12-27（research）
- 日付: 2026-12-27（日）13:25 ET 作成。市場は週末で閉まっている。直近の取引日は **2026-12-24（木、13:00 ET の短縮取引）**。12/25（金）は休場。次は 12/27（日）21:00 ET から夜間取引、**12/28（月）09:30 ET から通常取引**（session.py と暦で確認。12/26 は土曜）。
- モード: **research（週次の銘柄発掘）**。見立ての期間は **数週間〜数か月**。
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: **market/candidates.md**（2026-12-24 daily 更新。META・GE・JBL・AVGO の4銘柄）。必ず読むこと。
- 既存の成績表: **market/track-record.md**（META・JBL は 12/23 追加、GE・AVGO は 12/24 追加）。
- 過去のデイリー: market/2026-12-23/、market/2026-12-24/（daily-report.md、risk.md、stocks/ など）。前回の見立てとの違いを確かめるのに使う。
- 前回見送り・除外: ORCL（見送り）、GOOGL（SMA50 回復待ち）、XOM・MP（除外）、MU（見送り）。
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探して候補リストを作り直す（最大10銘柄）。
- 出力フォルダ: **market/research/2026-12-27/**（個別株は stocks/<TICKER>.md）
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、最新は **2026-12-24 終値**、取得 2026-12-27 13:24 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM META GE JBL AVGO GOOGL ORCL XOM MP XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/research/2026-12-27/indicators-all.md
  **Tiingo の残り枠**: 無料プランは1時間50回、1回の実行で最大40銘柄。今回すでに 26回使った（13:24 ET 時点）。**新しく取ってよいのはスクリーナーだけで、最大12銘柄まで**（ロングリストの絞り込みは日足を取る前に行う）。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-27" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json ... --out market/research/2026-12-27/<自分のファイル名>-indicators.md`（indicators.md はテクニカル担当専用。出典は「Tiingo end-of-day、取得時刻 <ET>」）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3089 --risk-pct 1 --max-position-pct 20 --out market/research/2026-12-27/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,089 ドル（USD/JPY 161.88、Tiingo fx top mid、quoteTimestamp 2026-12-25 08:17:56 UTC。週末で更新なし）
  - 1回の損失上限: 口座の1% ≈ 30.9 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認。前回は「同時3銘柄まで」）
  - スタイル: スイング（数日〜数週間）。research の見立ては数週間〜数か月
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
