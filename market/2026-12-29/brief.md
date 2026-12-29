# ブリーフ 2026-12-29
- 対象の取引日: 2026-12-29（火）寄り前（作成 09:10 ET ごろ。通常取引は 09:30 ET から）。年末の週（12/30 14:00 ET FOMC 議事要旨、12/31 通常、1/1（金）休場、次は 1/4（月））。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: **market/candidates.md**（2026-12-28 daily 更新。順位 GE・CTAS・WELL・META・FTNT・AVGO。同時保有は4銘柄まで、META・AVGO から1つ、FTNT は1株、WELL と CTAS は合計4株まで、CTAS 2株は損切り 220.92 のときだけ、AVGO は 1/10 まで新規なし）。必ず読むこと。
- 既存の成績表: market/track-record.md
- 前回のデイリー: market/2026-12-28/（daily-report.md、risk.md、technicals.md、stocks/ など）。前回からの変化を中心に短く書く。
- ウォッチ: JBL（終値 308.10 回復で再評価）、GOOGL（終値 301.68 超えで再評価）、CHWY（終値 28.31 超え＋空売り残高）。
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-29/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、**最新は 2026-12-28 終値**。取得 2026-12-29 09:05 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM GE CTAS WELL META FTNT AVGO JBL GOOGL CHWY XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/2026-12-29/indicators-all.md
  12/28 の値（Tiingo EOD、終値と前日比）: SPY 738.58（−0.22%）、QQQ 678.67（−0.32%）、SMH 451.88（+0.72%）、GE 359.23（−0.12%、配当落ち 0.47 の日。前日比は調整後で計算）、CTAS 229.50（+0.52%）、WELL 265.30（−0.57%）、META 729.11（−1.06%）、FTNT 202.79（+0.32%）、AVGO 404.12（+1.44%、高値 404.65）、JBL 297.90、GOOGL 290.16、CHWY 26.18。**候補6銘柄はどれも入る位置・撤退ラインに届いていない**（12/28 の高値・安値で確認）。
  寄り前・夜間取引の値は日足に入っていない。使うなら出典と時刻、セッション名を付ける。取れなければ「未取得」。
  **Tiingo の残り枠**: 1時間50回、1回の実行で最大40銘柄。今回すでに 27回使った（09:05 ET 時点）。**新しく取ってよいのはスクリーナーだけで、最大10銘柄まで**。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-29" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json ... --out market/2026-12-29/<自分のファイル名>-indicators.md`（indicators.md はテクニカル担当専用）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3073 --risk-pct 1 --max-position-pct 20 --out market/2026-12-29/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,073 ドル（USD/JPY 162.73、Tiingo fx top mid、2026-12-29 14:05:53 UTC = 09:05 ET）
  - 1回の損失上限: 口座の1% ≈ 30.7 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
