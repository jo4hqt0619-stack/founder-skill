---
name: us-stock-desk
description: >-
  米国株デスク。毎日の米国株の動向を10人のアナリスト・エージェントで見る。
  市場全体チーム（チーフストラテジスト、マクロエコノミスト、経済ニュース、
  セクターローテーション、センチメント・需給）と個別株チーム（決算、銘柄
  スクリーナー、個別株アナリスト、テクニカル＝買い場判定、リスクマネージャー）に
  分かれ、経済ニュース・株価・決算から値上がりしそうな銘柄と、今が買い場かを
  1本のデイリーレポートにまとめる。Use when the user says "今日の米国株",
  "米国株デイリー", "地合いは？", "今は買い場？", "値上がりしそうな米国株",
  "<ティッカー>を詳しく見て", "US market today", "daily stock brief".
argument-hint: "[空欄=デイリー全体] | <TICKER ...>=個別株の深掘り | --quick"
---

# us-stock-desk

毎朝（または引け後に）米国株を見るデスク。10人のエージェントが役割を分けて
調べ、チーフストラテジストが1本にまとめる。

ユーザーが `/us-stock-desk` の後に打った内容: `$ARGUMENTS`

- 空欄: **デイリー全体**（10人全員、下の Step 0〜5）。
- ティッカー（例: `NVDA TSLA`）: **個別株モード**。Step 0 のあと、銘柄ごとに
  us-equity-analyst と us-technical-analyst、続けて us-risk-manager、最後に
  us-chief-strategist（候補表とウォッチリスト節だけ）を動かす。
- `--quick`: マクロ・ニュース・セクターの3人とチーフだけ。5分で地合いを見る。

## メンバー（agents/ フォルダ、合計10人）

| チーム | エージェント | 役割 | 書くファイル |
| --- | --- | --- | --- |
| 市場全体 | `us-chief-strategist` | 総責任者。全メモを統合し地合いと買い場を判定 | `daily-report.md` |
| 市場全体 | `us-macro-economist` | FRB・金利・ドル・経済指標 | `macro.md` |
| 市場全体 | `us-news-analyst` | 経済・企業ニュース、格上げ・格下げ | `news.md` |
| 市場全体 | `us-sector-analyst` | 指数・11セクター・資金の流れ・ブレッドス | `sectors.md` |
| 市場全体 | `us-sentiment-analyst` | VIX・恐怖強欲・需給・インサイダー | `sentiment.md` |
| 個別株 | `us-earnings-analyst` | 決算結果と予定 | `earnings.md` |
| 個別株 | `us-stock-screener` | 値上がり候補を5〜10銘柄に絞る | `screener.md` |
| 個別株 | `us-equity-analyst` | 1銘柄を深掘り（候補ごとに1人ずつ） | `stocks/<TICKER>.md` |
| 個別株 | `us-technical-analyst` | チャートで買い場・撤退ラインを判定 | `technicals.md` |
| 個別株 | `us-risk-manager` | 反対意見、イベント・過熱・偏りのチェック | `risk.md` |

ファイルはすべてユーザーのプロジェクトの `market/<YYYY-MM-DD>/` に置く。

エージェントの呼び方: プラグインとして入れた場合は Agent ツールの
`subagent_type` にエージェント名（名前空間つきなら `founder-skill:us-macro-economist`
のように表示されている名前）を渡す。そのエージェントが見つからない場合は
`general-purpose` で起動し、プロンプトの先頭に `agents/<名前>.md` の本文
（このスキルの2つ上のフォルダ、`${CLAUDE_SKILL_DIR}/../../agents/`）を貼る。

## Step 0: 日付とブリーフ

1. 今日の日付と、米国市場が開いている日か（週末・米国の祝日）を確かめる。
   休場なら直近の取引日を対象にし、そう書く。プレ（寄り前）かアフター（引け後）
   かも書く。
2. `market/watchlist.md` があれば読む（ユーザーの保有株・気になる銘柄）。なければ
   作らず、レポートで「ウォッチリストを作ると毎回見ます」と1行案内する。
3. `market/<日付>/brief.md` を書く。**サブエージェントは会話を見られない**ので、
   これだけで仕事ができるようにする:

```markdown
# ブリーフ <日付>
- 対象の取引日: <日付>（寄り前 / 場中 / 引け後）
- モード: デイリー全体 / 個別株 <TICKER...> / quick
- ウォッチリスト: <ティッカーと、保有か監視か。なければ「なし」>
- ユーザーからの注文: <「半導体を重点的に」など。なければ「なし」>
- 出力フォルダ: market/<日付>/
- indicators.py: <このスキルの indicators.py の絶対パス>
- 価格CSVの取り方: 例 `curl -sL "https://stooq.com/q/d/l/?s=<ticker小文字>.us&i=d" -o market/prices/<TICKER>.csv`
  （取れなければ Yahoo Finance の履歴ダウンロードや、ユーザーが置いたCSVを使う。
  どれも駄目なら「未取得」とし、数字を作らない）
- 使い方: `python3 <indicators.py> market/prices/*.csv --out market/<日付>/indicators.md`
```

`${CLAUDE_SKILL_DIR}` が展開されていなければ、Claude Code が表示したこのスキルの
ベースディレクトリから indicators.py の絶対パスを書く。

## Step 1: 市場全体チーム（並列）

1つのメッセージで4人を同時に起動する: `us-macro-economist`,
`us-news-analyst`, `us-sector-analyst`, `us-sentiment-analyst`。
それぞれに伝えること: `market/<日付>/brief.md を読み、あなたの役割のメモを
market/<日付>/<ファイル名> に書いて。` 同じメッセージで `us-earnings-analyst` も
起動してよい（ブリーフだけで動ける）。

## Step 2: 絞り込み

5人のメモが揃ったら `us-stock-screener` を起動する。出力は `screener.md`。

## Step 3: 個別株チーム（並列）

screener.md の候補（最大8銘柄、ウォッチリスト優先）について、1つのメッセージで:

- 銘柄ごとに `us-equity-analyst` を1人ずつ（「担当は <TICKER>。brief.md と
  screener.md を読み、stocks/<TICKER>.md に書いて」）。
- `us-technical-analyst` を1人（候補全部とSPY・QQQ、`technicals.md`）。

## Step 4: リスクチェック

`us-risk-manager` を起動する。全メモを読んで `risk.md` を書く。

## Step 5: デイリーレポート

`us-chief-strategist` を起動し、`daily-report.md` を書かせる。書き上がったら
自分で読み、次を確かめてから返す:

- 数字に出典と時刻があるか。出典のない株価・指標が混じっていたら「未取得」に直す。
- 「今は買い場か」の答えがあり、リスクマネージャーの反対意見が残っているか。
- 免責の一文があるか。

ユーザーへの返事は短く: 地合いの一言、買い場の判定、値上がり候補のティッカー
（最大5つ）、レポートのパス。

## 毎日自動で回したいとき

ユーザーが望めば、毎営業日の決まった時刻にこのスキルを回すよう案内する
（Claude Code の `/loop` や定期実行。米国の寄り前なら日本時間 22:00 ごろ、
夏時間は 21:00 ごろ）。勝手に定期実行を作らない。

## ルール

- **投資助言ではない。** シミュレーションされたアナリストによる情報整理。
  「買え」ではなく、検討条件・撤退ライン・根拠を書く。最終判断はユーザー。
- **数字は捏造しない。** 株価・指数・指標は取得した出典と時刻つき。取れなければ
  「未取得」。モデルの記憶にある古い株価を今日の値として使わない。
- **テクニカルの数字は indicators.py から。** 計算をモデルの暗算でしない。
- **反対意見を消さない。** 全員一致のレポートは疑う。
- 利用規約がスクレイピングを禁じるサイトからは取らない。公開ページ・公式データを使う。

## Output

```
market/watchlist.md                 ユーザーが書く（任意）
market/prices/<TICKER>.csv          価格データ
market/<日付>/brief.md
market/<日付>/macro.md news.md sectors.md sentiment.md earnings.md
market/<日付>/screener.md technicals.md indicators.md stocks/<TICKER>.md risk.md
market/<日付>/daily-report.md       ← これを読む
```
