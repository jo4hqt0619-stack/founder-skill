# マクロ 2026-12-30（水・寄り前）
判定: **向かい風**（確度: 中）。前回 12/29 と同じ。10年債は 5% の上で高止まりし（12/29 引け 約 5.06%）、7年債入札が弱く、ドル高も続いている。ただし 12/29 の引けは 5.10% より下で、日中の高値 5.105% からは戻した。今日 14:00 ET の議事要旨が次の分かれ目。
- 取得の制約: WebFetch は home.treasury.gov・premarketdaily.com・www.narrowit.com・www.tokenpost.com の名前解決ができなかった（ネットワークの許可外）。そのため下の数字はすべて **WebSearch の検索結果の要約**で、一次資料は**未確認**。検索は 2026-12-30 09:00〜09:08 ET ごろ。Tiingo への新規リクエストはしていない（ETF は market/2026-12-30/indicators-all.md、最新は 12/29 終値）。

## 最優先: 10年債と WELL の条件（5.10%）
| 項目 | 値 | 時刻 | 出典 |
|---|---|---|---|
| **12/29 終値（市場の引け）** | **5.064%**（前日 5.036% から +2.8bp）。日中の高値 5.105%、安値 5.024% | 引けの時刻は出典に書かれていない（Investing.com の日次の終値） | https://www.investing.com/rates-bonds/u.s.-10-year-bond-yield-historical-data （検索要約）。5.06%（+3bp）は https://www.fool.com/coverage/stock-market-today/2026/12/29/stock-market-today-dec-29-nasdaq-slides-as-micron-leads-tech-sell-off-and-treasury-yields-rise/ 、https://globicus.com/daily-markets-2026-12-29/ 。5.064% は https://thebayareabrief.com/articles/10-year-treasury-yield-tops-5-06-percent-fed-minutes-wall-street-dec-29-2026 （CNBC の引用） |
| 12/29 米財務省 CMT（公式の値） | **5.07%** | 約 15:30 ET 時点の値（財務省の決まり） | https://azat.tv/en/us-stocks-slip-treasury-yields-top-5-percent-2026/ が財務省の値として引用（検索要約）。財務省のサイトは取得できず、**一次資料は未確認** |
| 12/29 日中の高値 | 5.105%（12/4 以来の高さ） | 時刻は未取得 | Reuters の引用（検索要約。narrowit.com、Investing.com） |
| **今朝 12/30** | **5.06〜5.08%**。5.076%（+1.2bp）、5.0785%、5.06% と出典で少しずつ違う | **時刻は未取得**（寄り前の記事。どれも 09:08 ET より前の公開） | https://finscans.com/news/2026/12/30/us-stock-futures-steady-as-10-year-yield-tops-507-ahead-of 、https://thelinkpaper.ca/us-10-year-treasury-yield-tops-5-07-as-investors-await-fed-minutes-for-clues-on-january-rate-hike/ 、https://morningbeat.net/article/finance/4879722/treasury-yields-edge-higher-ahead-of-fed-minutes-as-traders-weigh-a-january-hike （検索要約） |

- 事実: **12/29 の終値はどの出典でも 5.10% 以下**（5.064%／CMT 5.07%）。日中だけ 5.105% と 5.10% を超えた。→ 外す条件のうち「12/29 終値が 5.10% 超」は**満たしていない**（一次資料が未確認なので確度は中）。
- 事実: 今朝の値は 5.10% まで **あと約 2〜4bp**。
- 見立て（確度: 中）: 残る判定は「**12/30 の終値**が 5.10% 超か、議事要旨（14:00 ET）の後も超えたままか」。余裕は 3bp 前後しかなく、議事要旨がタカ派に読めれば 1日で届く幅。終値は 12/30 の引け後（または 12/31 朝）に確認が要る。

## FRBと金利
- 事実（前回と同じ）: 12月 FOMC（12/8〜9）で全会一致の 25bp 利上げ、4.00〜4.25%。
- 利上げ織り込み: 1月（1/26〜27）は約 84〜85%、3月は約 62%（時刻・取得元の明示なし。CME FedWatch の引用）。出典: thelinkpaper.ca、finscans.com（検索要約）。Futu は「1月が 90% に近い」と書く（https://news.futunn.com/en/post/1008590874/ 、検索要約）。
- 2年債 約 4.87%（今朝、時刻不明）、12/29 は 4.85%。30年債 5.46%（12/29）→ 約 5.47%（今朝）。2年10年は約 +20bp で、前回と同じ「長いほど高い」形（azat.tv、thelinkpaper.ca、検索要約）。
- **7年債入札（12/29、440億ドル）の結果: 弱い**（事実、検索要約）
  - 最高落札利回り 4.985%（前回 4.708%）。発行前取引 4.970% より約 1.5bp 高い「テール」で、2023年12月以来の大きさ。
  - 応札倍率 2.296（前回 2.430、過去6回平均 約 2.47）。2021年12月以来の低さ。
  - 海外などの間接入札 約 50.5%（2021年2月以来の低さ）、ディーラーの引き取り 約 15.5%（2023年12月以来の多さ）。
  - 出典: https://cryptobriefing.com/treasury-7-year-note-auction-weak-demand/ 、https://longbridge.com/en/news/310007578 、https://thefactum.ai/articles/fcaf5edb-4154-4a56-a4a7-710be77e3064 。入札時刻は**未取得**（通常 13:00 ET）。
  - 見立て（確度: 中）: 2年・5年に続き年末の入札が弱く、長期金利の上昇が「期間プレミアム（国債の買い手不足）」だという見方を強める。今週の入札はこれで終わり。
- **今日 14:00 ET の議事要旨の見どころ**（見立て、確度: 中。2026年12月の議事要旨を予想する記事は見つからなかった）:
  1. **1月利上げの地ならし**があるか。「多くの参加者が追加利上げが適切」なら、1月 85% → 90%超、3月まで織り込み、2年債が上がる。グロース株・小型株に逆風。
  2. **10年債 5% 超への見方**。「長期金利の上昇が引き締めを肩代わり」と書かれれば利上げ回数が減る理由になり、10年債は下がりやすい（WELL・XLRE に追い風）。逆に「インフレ期待の上昇」と読まれれば長期債に逆風。
  3. **国債の需要・QT**への言及（7年債入札の弱さと重なる）。
  4. Warsh 議長のもとで議事要旨が短く・中身が薄いなら、反応は小さく、指標（1/8 雇用統計、1/13 CPI）待ちになる。
  5. 原油・地政学（キューバ、ホルムズ海峡）を物価リスクとして挙げているか。

## ドル・コモディティ
| 項目 | 値 | 時刻 | 出典 |
|---|---|---|---|
| ドル（DXY） | 12/29 は 106.69 で「今年最高の終値」（21か月高値）。今朝は 106.36〜107.00 と出典で割れる | 今朝の値の時刻は未取得 | https://fxstreet.com/news/gold-price-sinks-below-3-600-as-us-dollar-hits-fresh-2026-high-202612291809 、https://www.actionforex.com/action-insight/market-overview/665373-dollar-index-breaks-out-ahead-of-fomc-minutes-march-rate-hike-bets-hold-the-key-to-107/ 、https://investinglive.com/news/morning-kickstart-us-dollar-mostly-higher-as-markets-await-the-fed-minutes/ （検索要約） |
| WTI（2月限） | **12/29 清算値 78.93 ドル（−0.96、−1.2%）**。日中は一時 81 ドル台 | 清算値（通常 14:30 ET） | https://www.cnbc.com/2026/12/29/oil-price-today-wti-brent-hormuz.html 、https://thecircuitry.to/article/brent-settles-at-8937-and-wti-at-7893-as-hormuz-attacks-fail-to-lift-oil-my983o9t （検索要約）。今朝の値は**未取得** |
| Brent | 12/29 清算値 89.37 ドル（−0.78、−0.87%） | 同上 | 同上 |
| 金（現物） | 12/29 は −1.4% で1か月ぶりの安値、3,600 ドル割れ。今朝 約 3,551〜3,553 ドル（+0.3%） | 今朝の時刻は未取得 | fxstreet（上）、https://tradingeconomics.com/commodity/gold 、https://kalkine.com/news/energy/why-oil-is-climbing-again-before-the-open-while-gold-steadies-near-3600-dollars （検索要約） |

- 新しい材料（事実、検索要約）: 12/28 にホルムズ海峡でタンカー2隻が攻撃された。しかし中東の原油の流れは保たれ、原油は 12/29 に下げた。米戦略石油備蓄は 2億5,570万バレルで1982年以来の低さ（CNBC ほか）。
- 見立て（確度: 中）: 地政学（キューバ・ホルムズ）でも原油は 80 ドル前後から上に行かず、物価面の追加リスクは今のところ小さい。ドル高と実質金利の上昇で金は下がっている。ドル高は海外売上の多い大型テック株に小さな逆風。

## 株への効き方
- 12/29 の引け（検索要約）: S&P 500 7,393.40（−0.34%）、Nasdaq 総合 24,936.33（−0.61%）、Dow 50,455.94（−0.05%）。Micron −4.54% で半導体が下げた。Tiingo では SPY 736.27（−0.31%）、QQQ 674.72（−0.58%）、IWM 266.58（−0.2%）で向きは一致（indicators-all.md）。
- 今朝の先物: S&P 500 先物 −0.04% 前後でほぼ横ばい、Nasdaq100 先物は小幅高という記事もある（時刻は未取得。marketdowntoday.com、finscans.com、検索要約）。
- **グロース株**: 10年債 5.06〜5.08% と 1月利上げ 85% は割高株の重し。QQQ は SMA200（687.49）の下、XLK・SMH は downtrend。META・AVGO・FTNT に金利は逆風（確度: 中）。
- **バリュー株**: 金融株（XLF mixed）は長短金利差の拡大で小さな追い風だが反応は鈍い。XLE は +1.3%（12/29）で uptrend だが、原油自体は下げた。REIT（XLRE・WELL）はどちらも 52週高値の近くで強いが、**10年債 5.10% が近く、議事要旨の結果に一番敏感**（確度: 中）。
- **小型株**: IWM は downtrend（266.58、SMA200 278.82 の下）。利上げと長期金利の両方が重い（確度: 中）。
- **こうなれば見直す（条件）**:
  1. 議事要旨後に 10年債が 5.0% 近くまで下がって引ける → 「中立」へ。WELL の条件も満たしやすい。
  2. 10年債が **12/30 の終値で 5.10% 超** → 向かい風を強める。WELL は外す条件に入る（候補リストの条件どおり）。
  3. FedWatch で 3月利上げが 70% を超える、または DXY が 107 を上抜けて定着 → グロース株・小型株にさらに逆風。

## 今後の予定（日付 ET / 指標 / なぜ重要か）
| 日付 ET | 指標 | なぜ重要か | 出典・確度 |
|---|---|---|---|
| **12/30（水）14:00** | **FOMC 議事要旨（12月会合分）** | 1月・3月の利上げの見通しと 10年債 5.10% | ブリーフ、Newsquawk（前回メモ）、確度 高 |
| 12/30（水）引け | 10年債の終値 | WELL の外す条件 | - |
| 12/30（水）夜〜12/31 | 中国 12月 PMI | 世界景気・素材 | 日時は未確認 |
| 12/31（木）08:30 | 新規失業保険申請 | 労働市場（17州のシステム障害で信頼性に注意） | 前回メモ。今回は再確認できず |
| 12/28〜31 の週 | Chicago PMI、中古住宅販売仮契約 | 住宅と景気 | **2026年の日付は未取得** |
| 1/1（金） | 休場 | - | ブリーフ |
| 1/4〜1/5 | 12月 ISM 製造業・サービス業 | 景気と価格 | 日付は**未確定** |
| 1/5（火）10:00 | 11月 JOLTS | 労働需給 | 前回メモ |
| **1/8（金）08:30** | **12月 雇用統計** | 1月 FOMC 前で最大の材料 | 前回メモ、確度 中〜高 |
| **1/13（水）08:30** | **12月 CPI** | 1月利上げの最終判断材料 | 同上 |
| **1/26〜1/27** | **FOMC** | 1月利上げは約 85% 織り込み済み | 同上 |
