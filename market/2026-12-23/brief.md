# ブリーフ 2026-12-23
- 対象の取引日: 2026-12-23（水）寄り前（作成 08:40 ET ごろ。通常取引は 09:30 ET から）。12/24 は短縮取引・12/25 休場の年末週。
- モード: デイリー全体（定期実行）
- 作業ディレクトリ: /home/user/founder-skill（相対パスはここから）
- ウォッチリスト: なし（market/watchlist.md 未作成）
- 既存の候補リスト: なし（market/candidates.md はまだ無い。今回が初回の候補リスト作成）
- 既存の成績表: なし（market/track-record.md はまだ無い）
- ユーザーからの注文: なし。保有株とは関係なく、デスク自身が「これから上がりそうな株」を探す。
- 出力フォルダ: market/2026-12-23/
- indicators.py: /home/user/founder-skill/skills/us-stock-desk/indicators.py
- 価格データの取り方（Tiingo。トークンは環境に保存済みで、通信時に自動で付く）:
  `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=2025-11-23" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。返ってきたのがエラー（`{"detail": ...}` のようなオブジェクト）なら「未取得」とし、エラー文を書く。
  Tiingo が使えなければ、信頼できる相場ページの数値を出典つきで使い、計算が要る指標は「未取得」。ボット確認やログインのあるサイトは回避しない。
  最新の日足は 2026-12-22 終値（Tiingo end-of-day）。寄り前の値は別途出典つきで。
- 使い方: `python3 /home/user/founder-skill/skills/us-stock-desk/indicators.py market/prices/*.json --out market/2026-12-23/indicators.md`
  （出典は「Tiingo end-of-day、取得時刻 <ET>」と書く）
- plan.py: /home/user/founder-skill/skills/us-stock-desk/plan.py
  `python3 /home/user/founder-skill/skills/us-stock-desk/plan.py market/prices/<候補>.json ... --account 3090 --risk-pct 1 --max-position-pct 20 --out market/2026-12-23/plan.md`
- 取引の設定（market/settings.md より）:
  - 口座: 500,000 円 = 約 3,090 ドル（USD/JPY 161.82、Tiingo fx top mid、2026-12-23 13:37:45 UTC = 08:37 ET）
  - 1回の損失上限: 口座の1% = 5,000 円 ≈ 30.9 ドル
  - 1銘柄の上限: 口座の10〜20%（plan.py には 20 を渡す。10% 超の銘柄は「上限側」と書く）
  - 同時保有の上限: 未指定（合計の損失上限が口座の5%を超えないようリスク担当が確認）
  - スタイル: スイング（数日〜数週間）
  - 決算をまたぐか: 気にしない（またいでよい。ただし決算日は表に書く）
- 共通ルール: 数字には必ず出典と時刻。取れなければ「未取得」。記憶の古い株価を使わない。投資助言ではなく判断材料として書く。
