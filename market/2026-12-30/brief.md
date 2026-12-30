# ブリーフ 2026-12-30
- 対象の取引日: 2026-12-30（水）寄り前（作成 09:10 ET ごろ。通常取引は 09:30 ET から）。**今日 14:00 ET に FOMC 議事要旨（12月会合分）**。12/31（木）通常取引、1/1（金）休場、次は 1/4（月）。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: **market/candidates.md**（2026-12-29 daily 更新。順位 GE・CTAS・WELL・FTNT・META・AVGO。同時保有は4銘柄まで、META・AVGO から1つ、FTNT は1株、WELL と CTAS は合計4株まで、CTAS 2株は損切り 220.92 のときだけ、AVGO は 1/10 まで新規なし、WELL は議事要旨の後・10年債終値 5.10% 以下のときだけ／12/29 か 12/30 の終値が 5.10% 超で議事要旨後も超えたままなら外す）。必ず読むこと。
- 既存の成績表: market/track-record.md
- 前回のデイリー: market/2026-12-29/（daily-report.md、risk.md、technicals.md、stocks/ など）。前回からの変化を中心に短く書く。
- ウォッチ: JBL（終値 SMA200 回復で再評価）、GOOGL（終値 301.68 超えで再評価）、CHWY。
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-30/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、**最新は 2026-12-29 終値**。取得 2026-12-30 09:05〜09:06 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM GE CTAS WELL FTNT META AVGO JBL GOOGL CHWY XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/2026-12-30/indicators-all.md
  12/29 の値（Tiingo EOD、終値と前日比、カッコ内は高値・安値）: SPY 736.27（−0.31%）、QQQ 674.72（−0.58%）、SMH 444.03（−1.70%）、XLE +1.30%、
  GE 354.47（−1.33%、安値 352.51）、CTAS 231.82（+1.01%、高値 231.99）、WELL 263.08（−0.84%、安値 262.77）、**FTNT 208.01（+2.57%、高値 209.69。52週高値 204.50 を終値で上抜け）**、META 722.07（−0.97%、安値 719.61）、**AVGO 397.98（−1.52%、高値 405.65 で入る位置 404.73 を日中に超えたが、終値は確認水準 407.52 の下）**、JBL 296.02、GOOGL 285.55（−1.59%）、CHWY 26.01。
  **撤退ラインに届いた候補はない。入る位置に届いた候補もない**（GE の安値 352.51 はゾーン上限 351.00 の上、WELL の安値 262.77 はゾーン上限 258.03 の上）。
  寄り前・夜間取引の値は日足に入っていない。使うなら出典と時刻、セッション名を付ける。取れなければ「未取得」。
  **Tiingo の残り枠**: 1時間50回、1回の実行で最大40銘柄。今回すでに 27回使った（09:06 ET 時点）。**新しく取ってよいのはスクリーナーだけで、最大10銘柄まで**。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-30" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json ... --out market/2026-12-30/<自分のファイル名>-indicators.md`（indicators.md はテクニカル担当専用）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3078 --risk-pct 1 --max-position-pct 20 --out market/2026-12-30/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,078 ドル（USD/JPY 162.46、Tiingo fx top mid、2026-12-30 14:06:00 UTC = 09:06 ET）
  - 1回の損失上限: 口座の1% ≈ 30.8 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
