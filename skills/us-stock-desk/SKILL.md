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
  "<ティッカー>を詳しく見て", "US market today", "daily stock brief". --pulse は
  23時間取引の間ずっと毎時回す軽い巡回（定期実行向け）。
argument-hint: "[空欄=デイリー全体] | <TICKER ...>=個別株の深掘り | --quick | --pulse"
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
- `--pulse`: **毎時の巡回**（下の「pulse モード」）。市場が閉まっていれば何もしない。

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
- 価格CSVの取り方: ユーザーがデータAPIのキーを環境に保存していれば、その日足
  CSVを `market/prices/<TICKER>.csv` に保存する。なければ、ユーザーが置いたCSVを使う。
  どちらもなければ indicators.py は使わず、信頼できる相場ページの数値を出典つきで使い、
  計算が要る指標は「未取得」とする。ボット確認やログインのあるサイトは回避しない。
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

## pulse モード（23時間取引の間、毎時）

2026年12月6日から Nasdaq と NYSE Arca は米国株を1日23時間・週5日取引する
（日曜 21:00 ET 〜 金曜 20:00 ET、月〜木の 20:00〜21:00 ET は休止）。pulse は
その間ずっと毎時回す前提の**軽い**巡回で、10人全員は動かさない。

1. **今どのセッションか:** `python3 ${CLAUDE_SKILL_DIR}/session.py --json` を実行する。
   `open` が false（休止・週末・祝日）なら、「休場中、次は <next_session> が
   <next_change_et> ET から」と1行返して終わる。ファイルも書かない。
2. **読む:** `market/watchlist.md`（アラートのしきい値が書いてあればそれを使う）と、
   いちばん新しい `market/<日付>/daily-report.md` の候補表と撤退ライン。定期実行では
   先に下の「レポートの保存」の手順1で `market-reports` ブランチから取ってくる。
3. **自分で調べる（サブエージェントなし）:** 前日終値比で
   - SPY, QQQ, IWM（または指数先物）、VIX、米10年債利回り、ドル指数、WTI
   - ウォッチリストと直近レポートの候補銘柄の現在値
   - この1時間の市場全体のニュースと、それら銘柄のニュース・決算発表
   夜間・時間外の値は出来高が薄いので、値と一緒にセッション名を書く。取れない値は「未取得」。
4. **アラート判定（しきい値の既定値。watchlist.md の指定が優先）:**
   - 指数（SPY/QQQ）が前日終値比 ±1%、VIX が ±10%、10年債が ±10bp
   - ウォッチリスト・候補銘柄が ±3%、または直近レポートの撤退ライン・検討ゾーンに到達
   - それら銘柄の重大ニュース（決算、ガイダンス、格付け変更、当局、M&A）
5. **エスカレーション:**
   - 個別銘柄のアラート: その銘柄だけ `us-equity-analyst`（材料の確認）、
     `us-technical-analyst`、`us-risk-manager` を1つのメッセージで起動する
     （Step 0 のブリーフを `market/<trading_date>/brief.md` に先に書く）。
   - 指数 ±2% または VIX +20%: `--quick` と同じ4人を動かす。
   - それ以外は自分のまとめだけ。
6. **書く:** `market/<trading_date>/pulse/<HHMM>ET.md`

```markdown
# pulse <trading_date> <HH:MM> ET（<session>）
ALERT: <件数> / または「アラートなし」
## 水準（値 / 前日終値比 / 出典・時刻）
## アラートと理由
## この1時間のニュース
## エスカレーションした場合の結論（買い場 / 条件つき / 待ち / 撤退ライン接近）
```

`minutes_into_session` が60未満（そのセッション最初の pulse）なら、直前の
セッションの振り返り（例: 通常取引が終わった直後なら当日の引け、夜間取引の
明けなら夜間の動き）を3〜5行で先頭に足す。

ユーザーへの返事: アラートがあれば1行目にティッカーと理由、なければ
「アラートなし（<session>）」の1行だけ。定期実行の通知がうるさくならないように。

## レポートの保存（定期実行、`market-reports` ブランチ）

定期実行のセッションは使い捨てなので、`market/` は `market-reports` ブランチに
置く。ウォッチリストもそこに置く（ユーザーはこのブランチの
`market/watchlist.md` を編集する）。

1. **取ってくる（デイリーも pulse も最初に）:**
   `git fetch origin market-reports && git checkout FETCH_HEAD -- market`
   これで作業ツリーに `market/watchlist.md` と過去のレポートが入る。
2. **保存する（デイリーだけ。pulse は push しない）:** Step 5 のあと、
   ```bash
   D=<trading_date>
   git fetch origin market-reports
   git worktree add --detach /tmp/market-reports FETCH_HEAD
   mkdir -p /tmp/market-reports/market && cp -r market/$D /tmp/market-reports/market/
   cd /tmp/market-reports && git add market/$D
   git commit -m "daily report $D" && git push origin HEAD:market-reports
   ```
   保存するのは `market/<trading_date>/` だけ（価格CSVや他のファイルは入れない）。
   push が拒否されたら、手順1からやり直して1回だけ再試行する。それでも駄目なら
   返事にそう書く。このブランチ以外には push しない。

### 定期実行の組み方

- pulse: 23時間の間、毎時。cron は ET（`CRON_TZ=America/New_York`）で3本に分ける
  （日曜 21〜23時 / 月〜木 0〜19時と21〜23時 / 金曜 0〜19時）。session.py が
  祝日と休止を判定するので、多めに起動しても空振りで終わる。
- デイリー全体（10人）: 平日の寄り前に1回（例 08:40 ET）。pulse はその
  レポートの候補と撤退ラインを見張る。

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
market/<日付>/pulse/<HHMM>ET.md     毎時の巡回（--pulse）
```
