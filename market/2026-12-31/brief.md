# ブリーフ 2026-12-31
- 対象の取引日: 2026-12-31（木）寄り前（作成 09:10 ET ごろ。通常取引は 09:30 ET から、年内最終日）。1/1（金）休場、次の通常取引は 1/4（月）09:30 ET。休場中の材料（S.6088 の 1/1 発効、中国の対抗措置）は 1/4 の寄りで受ける。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: **market/candidates.md**（2026-12-30 daily 更新。順位 GE・CTAS・WELL・FTNT・META・AVGO。ルール: 同時保有は4銘柄まで、FTNT と META か AVGO を一緒に持つなら3銘柄まで、META・AVGO から1つ、FTNT は1株、WELL と CTAS は合計4株まで、CTAS 2株は損切り 220.92 のときだけ、AVGO は「1/10 経過かつ中国の具体策が出て名指しなし」まで新規なし、WELL は議事要旨の後・10年債終値 5.10% 以下のときだけ／12/30 と 12/31 の終値が 5.10% 超なら外す、**SPY が 12/30 の終値で 733.70 を割れば 12/31 は新規なし**）。必ず読むこと。
- 既存の成績表: market/track-record.md
- 前回のデイリー: market/2026-12-30/（daily-report.md、risk.md、technicals.md、stocks/ など）。前回からの変化を中心に短く書く。
- ウォッチ: JBL、GOOGL、CHWY。
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-31/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データ（Tiingo end-of-day、**最新は 2026-12-30 終値**。取得 2026-12-31 09:05 ET）:
  **取得済み**（取り直さない）: SPY QQQ IWM GE CTAS WELL FTNT META AVGO JBL GOOGL CHWY XLK XLC XLY XLF XLV XLI XLE XLB XLU XLP XLRE RSP SMH IGV → market/prices/<TICKER>.json
  全部の指標は計算済み: market/2026-12-31/indicators-all.md
  **12/30 の大きな変化（Tiingo EOD、終値と前日比、カッコ内は高値・安値）**:
  - **SPY 729.61（−0.90%、安値 726.93）で SMA200 734.04 を終値で割った**（出来高 50日平均の 1.0倍）。前回のルール「SPY が 12/30 の終値で 733.70 を割れば 12/31 は新規なし」に当たる。候補全体の共通の見直し条件「SPY が SMA200 を終値で割る」にも当たる。QQQ 669.63（−0.75%）、IWM −1.55%、SMH −1.55%、IGV +0.89%（唯一のプラスに近い）、11セクターすべてマイナス。
  - **GE 351.43（−0.86%、安値 349.42）: 押しのゾーン 349.88〜351.00 に日中で入った**（終値はゾーンの上）。前回の risk.md の条件「ゾーンに届いた日に10年債が 5.10% 超で引け、GE が QQQ 以上に下げたら入らない」（GE −0.86% vs QQQ −0.75%）の判定には 12/30 の10年債終値が要る。
  - **META 705.19（−2.34%、安値 699.20）: 撤退ライン 700.85（終値ベース）を日中だけ割った**。終値はラインの上。
  - **FTNT 214.82（+3.27%、高値 219.00、RSI 78）: 押しを待たずに上へ離れた**（入る位置 204.50〜206.00 の上、失効ライン 228.00 の下）。
  - CTAS 228.95（−1.24%）、WELL 261.72（−0.52%）、AVGO 393.69（−1.08%、安値 390.61）、JBL 293.89、GOOGL 282.05、CHWY 25.67。
  寄り前・夜間取引の値は日足に入っていない。使うなら出典と時刻、セッション名を付ける。取れなければ「未取得」。
  **Tiingo の残り枠**: 1時間50回、1回の実行で最大40銘柄。今回すでに 27回使った（09:05 ET 時点）。**新しく取ってよいのはスクリーナーだけで、最大10銘柄まで**。ほかの担当は Tiingo に新規リクエストしない。
  新しく取るときの形: `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-12-01" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。エラー（`{"detail": ...}`）なら「未取得」とし、エラー文を書く。ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/<A>.json ... --out market/2026-12-31/<自分のファイル名>-indicators.md`（indicators.md はテクニカル担当専用）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3074 --risk-pct 1 --max-position-pct 20 --out market/2026-12-31/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,074 ドル（USD/JPY 162.68、Tiingo fx top mid、2026-12-31 14:05:58 UTC = 09:05 ET）
  - 1回の損失上限: 口座の1% ≈ 30.7 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
  - 端株が使えるかは未確認
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。git の commit/push はしない。
