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
  23時間取引の間ずっと回す軽い巡回（通常取引は毎時、時間外は3時間おき）（定期実行向け）。--research は週1回の
  本格的な銘柄発掘で、これから上がりそうな株の候補リスト（market/candidates.md）と
  その成績表（market/track-record.md）を作る。
argument-hint: "[空欄=デイリー全体] | --research | <TICKER ...> | --quick | --pulse"
---

# us-stock-desk

毎朝（または引け後に）米国株を見るデスク。10人のエージェントが役割を分けて
調べ、チーフストラテジストが1本にまとめる。

ユーザーが `/us-stock-desk` の後に打った内容: `$ARGUMENTS`

- 空欄: **デイリー全体**（10人全員、下の Step 0〜5）。候補リストの更新も行う。
- `--research`: **週次の銘柄発掘**（下の「research モード」）。保有株に関係なく、
  デスクが自分で「これから上がりそうな株」を探し、候補リストを作り直す。
- ティッカー（例: `NVDA TSLA`）: **個別株モード**。Step 0 のあと、銘柄ごとに
  us-equity-analyst と us-technical-analyst、続けて us-risk-manager、最後に
  us-chief-strategist（候補表とウォッチリスト節だけ）を動かす。
- `--quick`: マクロ・ニュース・セクターの3人とチーフだけ。5分で地合いを見る。
- `--pulse`: **定期の巡回**（下の「pulse モード」）。市場が閉まっていれば何もしない。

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
   `market/settings.md`（口座の金額・1回の損失上限・1銘柄の上限・決算をまたぐか）が
   あれば読み、ブリーフに写す。なければ株数を出さない。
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
- 価格データの取り方（Tiingo。トークンは環境に保存済みで、通信時に自動で付く）:
  `curl -sS "https://api.tiingo.com/tiingo/daily/<ticker小文字>/prices?startDate=<1年と1か月前 YYYY-MM-DD>" -o market/prices/<TICKER>.json`
  ヘッダーやトークンは自分で付けない。**無料プランは1時間に50回まで**なので、1回の
  実行で取るのは最大40銘柄。順番は SPY・QQQ・IWM → 候補リスト → スクリーナーの上位
  → セクターETF。同じ日に取った `market/prices/<TICKER>.json` があれば取り直さない。
  スクリーナーは日足を取る前に候補を8銘柄以内に絞る。返ってきたのがエラー（`{"detail": ...}` のような
  オブジェクト）なら「未取得」とし、エラー文を書く。Tiingo が使えなければ、ユーザーが
  置いたCSVか、信頼できる相場ページの数値を出典つきで使い、計算が要る指標は「未取得」。
  ボット確認やログインのあるサイトは回避しない。
- 使い方: `python3 <indicators.py> market/prices/*.json --out market/<日付>/indicators.md`
  （出典は「Tiingo end-of-day、取得時刻 <ET>」と書く）
- plan.py: <このスキルの plan.py の絶対パス>
  `python3 <plan.py> market/prices/*.json --account <口座> --risk-pct <%> --max-position-pct <%> --out market/<日付>/plan.md`
  （settings.md がなければ --account 以下を付けない）
- 取引の設定: <settings.md の中身。なければ「未設定（株数は出さない）」>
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
- `us-technical-analyst` を1人（候補全部とSPY・QQQ、`technicals.md` と `plan.md`）。
  plan.py の機械的なプランを出発点に、支持線・抵抗線を見て直すところだけ直す。

## Step 4: リスクチェック

`us-risk-manager` を起動する。全メモを読んで `risk.md` を書く。

## Step 5: デイリーレポート

`us-chief-strategist` を起動し、`daily-report.md` を書かせる。書き上がったら
自分で読み、次を確かめてから返す:

- 数字に出典と時刻があるか。出典のない株価・指標が混じっていたら「未取得」に直す。
- 「今は買い場か」の答えがあり、リスクマネージャーの反対意見が残っているか。
- 冒頭の「今日のトレードプラン」に、銘柄ごとの入る位置・損切り・目標・R:R・
  入らない条件が数字で揃っているか。決算をまたぐプランに印があるか。
- 免責の一文があるか。

**候補リストの更新（デイリー）:** チーフのレポートのあと、自分で
`market/candidates.md` を更新する。撤退ラインに達した銘柄・見直し条件が起きた銘柄は
外して理由を書き、成績表の状態を変える。スクリーナーと個別株アナリストが
強く推し、リスクマネージャーが「見送り」にしていない新しい銘柄は加えてよい
（最大10銘柄を超えるなら、確度の低いものと入れ替える）。加えた銘柄は成績表にも
行を足す。デイリーのスクリーナーには、既存の候補リストも必ず渡す。

ユーザーへの返事は短く、取引にそのまま使える形にする: 地合いの一言と買い場の判定、
「今日のトレードプラン」の表（最大5銘柄: 入る位置、損切り、目標1/2、R:R、株数、
入らない条件）、今日の予定（指標・決算の時刻を ET と日本時間で）、候補リストの
入れ替え、レポートのパス。

## 候補リストと成績表（デスクが自分で探して追いかける）

デスクの主役はユーザーの保有株ではなく、**デスク自身が見つけた「これから
上がりそうな株」**。ウォッチリストは任意の追加分。

- `market/candidates.md`: いま追いかけている候補（最大10銘柄）。research モードで
  作り直し、デイリーで更新し、pulse が見張る。
- `market/track-record.md`: 過去に候補にした銘柄すべての成績。候補にした日の
  株価（出典つき）と、その後の騰落率を S&P500（SPY）と比べる。外れも消さない。

`market/candidates.md` の書式:

```markdown
# 候補リスト（更新: <日付> <research / daily>）
| 順位 | ティッカー | 会社名 | 上がる理由（一言） | カタリストと日付 | 形（押し目/ブレイク/待ち） | 入る位置 | 損切り | 目標1 / 目標2 | R:R | 次の決算日 | 見立ての期間 | 確度 | 追加日 | 追加時の株価（出典） |
## 銘柄ごとの根拠（3〜5行ずつ。詳しくは research/<日付>/stocks/<TICKER>.md）
## 見直し条件（これが起きたら外す）
## 今回外した銘柄と理由
```

`market/track-record.md` の書式:

```markdown
# 成績表（更新: <日付>）
| ティッカー | 追加日 | 追加時の株価 | 現在値（出典・時刻） | 騰落率 | 同期間の SPY | 差 | 状態: 追跡中/外した/撤退ライン到達 | 外した日と理由 |
## 集計: 追跡した数、SPY に勝った割合、平均の差
```

成績表はデスクの見立てが当たっているかを確かめるためのもの。悪い成績も
そのまま書き、レポートで隠さない。

## research モード（週1回、銘柄発掘）

市場が閉まっている週末に回す前提。デイリーとの違いは、候補の探し方を広げ、
深掘りを多くし、候補リストを作り直すこと。出力フォルダは `market/research/<日付>/`。

1. **Step 0 と同じブリーフ**を `market/research/<日付>/brief.md` に書く。モードは
   research、見立ての期間は「数週間〜数か月」。既存の `market/candidates.md` と
   `market/track-record.md` の場所も書く。
2. **市場全体チーム（並列）:** Step 1 の5人。ただし「この1週間と、今後1〜3か月」
   の視点で書かせる（来週以降の指標・決算・FOMC の予定を必ず入れる）。
3. **発掘（us-stock-screener）:** 次の切り口から**ロングリスト15〜20銘柄**を作り、
   優先順に8銘柄へ絞る。
   - 資金が向かっているセクター・テーマの主力と、その中で出遅れている銘柄
   - 決算で予想を上回り、ガイダンスも上げた銘柄（決算後の上昇が続きやすい）
   - アナリストの予想利益の上方修正、格上げが続いている銘柄
   - 52週高値の近くで出来高を伴って強い銘柄
   - 1〜3か月以内に具体的なカタリスト（製品、承認、決算、指数採用）がある銘柄
   - 既存の候補リストの銘柄（残すか外すかを判断するため）
   時価総額20億ドル未満、出来高の少ない銘柄、ペニー株は除く。
4. **深掘り（並列）:** 8銘柄それぞれに `us-equity-analyst` を1人ずつと、
   `us-technical-analyst` を1人。出力は `market/research/<日付>/stocks/` と
   `technicals.md`。
5. **リスクチェック:** `us-risk-manager`。候補全体の偏り（同じテーマに集中して
   いないか）を特に見る。
6. **候補リストを作り直す:** `us-chief-strategist` に、
   `market/research/<日付>/research-report.md`（なぜこの銘柄たちか、市場の見立て、
   反対意見）と、新しい `market/candidates.md` を書かせる。最大10銘柄。外した銘柄は
   理由つきで「今回外した銘柄」に。
7. **成績表を更新する:** 自分で `market/track-record.md` を更新する。追跡中の全銘柄の
   現在値（出典・時刻）を取り、追加日からの騰落率と同期間の SPY を計算する。
   新しく加えた銘柄は、追加時の株価（出典つき）とともに行を足す。

ユーザーへの返事: 候補の上位5銘柄（ティッカー、上がる理由一言、カタリストの日付、
撤退ライン）、外した銘柄、成績表の集計の1行、レポートのパス。

## pulse モード（23時間取引の間。通常取引は毎時、時間外は3時間おき）

2026年12月6日から Nasdaq と NYSE Arca は米国株を1日23時間・週5日取引する
（日曜 21:00 ET 〜 金曜 20:00 ET、月〜木の 20:00〜21:00 ET は休止）。pulse は
その間ずっと回す**軽い**巡回（通常取引は毎時、時間外は3時間おき）で、10人全員は動かさない。

1. **今どのセッションか:** `python3 ${CLAUDE_SKILL_DIR}/session.py --json` を実行する。
   `open` が false（休止・週末・祝日）なら、「休場中、次は <next_session> が
   <next_change_et> ET から」と1行返して終わる。ファイルも書かない。
2. **読む:** `market/candidates.md`（見張る銘柄の本体。検討ゾーンと撤退ライン）、
   あれば `market/watchlist.md`（アラートのしきい値が書いてあればそれを使う）と、
   いちばん新しい `market/<日付>/daily-report.md`。定期実行では
   先に下の「レポートの保存」の手順1で `market-reports` ブランチから取ってくる。
3. **自分で調べる（サブエージェントなし）:** 前日終値比で
   - SPY, QQQ, IWM（または指数先物）、VIX、米10年債利回り、ドル指数、WTI
   - 候補リスト・ウォッチリストの銘柄の現在値
   - この1時間の市場全体のニュースと、それら銘柄のニュース・決算発表
   夜間・時間外の値は出来高が薄いので、値と一緒にセッション名を書く。取れない値は「未取得」。
4. **アラート判定（しきい値の既定値。watchlist.md の指定が優先）:**
   - 指数（SPY/QQQ）が前日終値比 ±1%、VIX が ±10%、10年債が ±10bp
   - 候補・ウォッチリストの銘柄が ±3%
   - **プランの水準:** 候補リストの「入る位置」に入った（押し目）、ブレイクの価格を
     超えた、損切りを割った、目標1・目標2に届いた。アラートには
     「<TICKER> 押し目ゾーン入り 311.5（ゾーン 311.3〜317.4、損切り 298.0、目標1 347.1）」
     のように、その場で使える数字を全部入れる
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

そのセッションで最初の pulse（`minutes_into_session` が、通常取引中は60未満、
時間外は180未満）なら、直前の
セッションの振り返り（例: 通常取引が終わった直後なら当日の引け、夜間取引の
明けなら夜間の動き）を3〜5行で先頭に足す。

ユーザーへの返事: アラートがあれば1行目にティッカーと理由と水準（入る位置・
損切り・目標）、なければ「アラートなし（<session>）」の1行だけ。定期実行の通知が
うるさくならないように。

## レポートの保存（定期実行、`market-reports` ブランチ）

定期実行のセッションは使い捨てなので、`market/` は `market-reports` ブランチに
置く。ウォッチリストもそこに置く（ユーザーはこのブランチの
`market/watchlist.md` を編集する）。

1. **取ってくる（デイリーも pulse も最初に）:**
   `git fetch origin market-reports && git checkout FETCH_HEAD -- market`
   これで作業ツリーに `market/watchlist.md` と過去のレポートが入る。
2. **保存する（デイリーと research だけ。pulse は push しない）:** 最後に、
   ```bash
   DIR=market/<trading_date>        # research なら market/research/<日付>
   git fetch origin market-reports
   git worktree add --detach /tmp/market-reports FETCH_HEAD
   mkdir -p /tmp/market-reports/$(dirname $DIR)
   cp -r $DIR /tmp/market-reports/$DIR
   cp market/candidates.md market/track-record.md /tmp/market-reports/market/
   cd /tmp/market-reports && git add $DIR market/candidates.md market/track-record.md
   git commit -m "us-stock-desk: $DIR" && git push origin HEAD:market-reports
   ```
   保存するのはその回のフォルダと、候補リスト・成績表だけ（価格CSVや他のファイルは
   入れない。ユーザーの `market/watchlist.md` は上書きしない）。
   push が拒否されたら、手順1からやり直して1回だけ再試行する。それでも駄目なら
   返事にそう書く。このブランチ以外には push しない。

### 定期実行の組み方

- pulse: 通常取引（9:30〜16:00 ET）は毎時、時間外（夜間・プレ・アフター）は3時間おき。
  cron は ET（`CRON_TZ=America/New_York`）の毎時5分で3本に分ける: 日曜 22時 /
  月〜木 0,3,6,9時・10〜16時・19,22時 / 金曜 0,3,6,9時・10〜16時・19時。
  session.py が祝日と休止を判定するので、多めに起動しても空振りで終わる。
- デイリー全体（10人）: 平日の寄り前に1回（例 08:40 ET）。候補リストを更新する。
- research（10人、深掘り8銘柄）: 週1回、日曜の昼（例 13:20 ET、夜間取引が始まる前）。
- pulse は候補リストの検討ゾーンと撤退ラインを見張る。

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
market/<日付>/pulse/<HHMM>ET.md     定期の巡回（--pulse）
market/research/<日付>/             週次の銘柄発掘（--research）
market/candidates.md                デスクが追いかける候補（最大10）
market/track-record.md              候補の成績表（SPY 比）
```
