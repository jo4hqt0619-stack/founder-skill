# AVGO Broadcom 2026-12-24
判定: **やや強気（確度 中〜低）**。業績の裏づけはあるが、目先は対中チップ法案の署名リスク待ち。

- 作成: 個別株アナリスト、2026-12-24 09:10〜09:15 ET ごろ。
- 株価・指標: Tiingo end-of-day（12/23 終値）、取得 2026-12-24 09:09:51〜09:09:52 ET（screener.md）。`market/prices/AVGO.json` と `screener-indicators.md` を使った。距離や比率は手元の python で計算。Tiingo への新規リクエストはしていない。
- 会社の数字: すべて WebSearch の検索要約から取った（取得 09:10〜09:12 ET、記事本文は未確認）。**www.sec.gov は名前解決できず（ネットワーク許可外）、8-K・10-K の本文は開けていない**。一次資料の URL は下に示す。数字は検索要約の値。

## 一言で: なぜ今この銘柄か
- 20日で +33% 上げた理由は、会社固有の材料で説明できる（事実）。12/9 引け後に発表した FY26 4Q 決算が予想を上回り、AI 売上見通しも上げた。12/9 終値 316.37 → 12/11 終値 350.80（+10.9%、出来高 5,967万株）（Tiingo）。その後 12/17 に +7.9%（389.05）。この日は半導体全体が上げた日で、Trefis は「会社固有の材料なし」としている。
- ただし今の上げは**高値の更新ではなく戻り**（事実）。52週高値は 6/2 終値 481.57（Tiingo）。11/25 安値 278.00 から +43.8%、高値からは −18.8%（screener-indicators.md）。
- 市場が見直すきっかけ（見立て）: (1) 1Q 見通し 387億ドル（AI 260億ドル）の達成確認（3月上旬の決算）、(2) 対中法案の不確実性が消えること。

## 事業と業績（数字は出典つき、検索要約経由）
| 項目 | 値 | 出典 |
|---|---|---|
| FY26 4Q（11/1 終了、12/9 発表）売上 | 約354億ドル、前年比 +97%（予想 約349億ドル） | [stockanalysis](https://stockanalysis.com/news/avgo-q4-fy2026-earnings-beat/)、[Pulse2](https://pulse2.com/broadcom-reports-35-4-billion-in-q4-revenue-as-ai-semiconductor-sales-surge-245/)、一次資料 [8-K Ex.99](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)（未開封） |
| うち AI 半導体 | 223億ドル、+245%。半導体の比率は 75%（前年 61%） | 同上 |
| うちインフラソフト（VMware など） | 89.08億ドル、+28%。部門の粗利率 94%、営業利益率 83% | [SDxCentral](https://www.sdxcentral.com/news/broadcom-posts-record-q4-revenue-driven-by-booming-ai-chip-and-software-demand/)、[会社リリース](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) |
| 4Q EPS | 非GAAP 3.91 ドル（GAAP 3.22 ドルとする報道もあり） | 同上（食い違いは未解消） |
| 4Q FCF | 133億ドル（売上の 38%）。FY26 通期は 452.81億ドル（+68%） | 会社リリース（検索要約） |
| FY26 通期売上 | 1,065億ドル（+67%） | stockanalysis |
| 1Q FY27 見通し | 売上 約387億ドル（AI 260億ドル）。粗利率 約71%（AI とメモリの比率が上がり低下）、調整後営業利益率 約66% | stockanalysis、SDxCentral |
| FY27 の AI 売上見通し | 1,250億ドル（以前は 1,150億ドル） | stockanalysis |
| 還元・負債 | 配当を 11% 増やし四半期 0.72 ドル（Tiingo でも 12/21 に配当落ち 0.72）。1年間で 200億ドルの自社株買い枠。FY26 に負債を 83億ドル返済 | 会社リリース、Yahoo（検索要約） |
| 負債残高・調整後 EBITDA・直近4四半期それぞれの粗利率 | **未取得** | — |
| 顧客集中 | 直販先の1社（販売代理店）が売上の 49%（FY25 は 32%） | [10-K FY26](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000094/avgo-20261101.htm)（検索要約、未開封） |

直近4四半期それぞれの売上成長率は**未取得**。取れたのは 4Q と通期だけ。

## バリュエーション（同業比較）
| | 株価（12/23 終値、Tiingo） | PER 実績 | PER 予想 | PSR | EV/EBITDA |
|---|---|---|---|---|---|
| AVGO | 399.65 | 未取得 | 未取得（参考: 4Q の非GAAP EPS 3.91 の4倍で割ると 約25.6倍。python で計算した見立て用の目安で、正式な指標ではない） | 未取得 | 未取得 |
| NVDA | 140.81 | 未取得 | 未取得 | 未取得 | 未取得 |
| MRVL | 未取得 | 未取得 | 未取得 | 未取得 | 未取得 |

- 12月時点の倍率は見つからなかった。手に入ったのは古いもの（TIKR、2026/4/23 時点）だけ: AVGO の予想 PER 約31倍、NVDA 約24倍。「AVGO は NVDA より割高」（[TIKR](https://www.tikr.com/blog/broadcom-vs-nvidia-are-investors-still-overpaying-for-ai-growth)）。今日の値としては使えない。
- 平均目標株価: 出典ごとに食い違う。MarketBeat 系は 436 ドル弱（決算直後）、aktiencheck（12/21 ごろ）は 502〜519 ドル（幅 350〜700）（[aktiencheck](https://aktiencheck.de/en/artikel/broadcom-aktie-prognose-2027)、検索要約）。個別では JPMorgan 580→600（Overweight）、BMO 575（Outperform）。BofA は上げと下げで報道が割れていて**未確定**。Bernstein と Citi が 2027 年の半導体トップピックに挙げた（[JournalArta](https://journalarta.com/en/2026/12/16/broadcom-rises-as-bernstein-names-it-top-semiconductor-pick/)、[Stocktwits](https://stocktwits.com/news/equity/markets/broadcom-could-benefit-from-google-asking-for-more-not-less-citi-says-naming-avgo-stock-its-top-2027-chip-pick/cN5NT5DR9xf)）。

## 強気シナリオ / 弱気シナリオ（見立て）
- **強気（確度 中）**: カスタム AI チップ（XPU）とネットワーク機器の受注は複数年の契約で、粘着性が高い。会社は Anthropic・OpenAI・Meta・Google など6社と複数 GW 規模の契約がある（[Investing.com 分析](https://ng.investing.com/analysis/broadcoms-openai-bet-big-revenue-optionality-bigger-balancesheet-questions-211266)、二次情報）。1Q 見通しの 387億ドルどおりなら、伸びは続く。ソフト部門は利益率 83% の安定した稼ぎ頭。SMH が downtrend の中でも 20/50/200日線の上にいるのは、相対的な強さを示す。
- **弱気（確度 中）**: (1) 法案が署名されれば、12/22 型の売りが再来しうる（12/22 は Tiingo 終値で 399.79→388.94、−2.7%）。(2) 顧客の集中。Google は学習用 TPU 8t の開発で MediaTek を起用した（[TradingView/MarketBeat](https://www.tradingview.com/news/marketbeat:f21e62431094b:0-broadcom-s-ai-chip-business-is-booming-but-alphabet-s-strategy-highlights-2-key-risks/)）。12/4 には OpenAI の売上未達報道で −7.8%（Tiingo 344.08→317.18）。(3) AI の比率が上がって粗利率が下がる（71% 見通し）。(4) 2027 年は供給の制約。(5) 10年債 5.03%（macro.md）は高 PER 株の重し。

## カタリストと日付
| 日付 | 内容 | 確度 |
|---|---|---|
| 12/24〜年末 | 対中チップ法案 S.6088（下院 331-0、上院は全会一致で可決）に大統領が署名するか拒否権を使うか。持ち時間は受領から10日（日曜除く）（news.md） | 日付は中、結果は不明 |
| 2027/1/26〜27 | FOMC（macro.md、利上げ確率 約85%） | 高 |
| **2027年3月上旬（推定）** | 1Q FY27 決算。**会社はまだ日付を発表していない**。前年の 1Q は 2026/3/4 で、会社は1か月ほど前に日付を告知する（[Benzinga 履歴](https://es.benzinga.com/quote/AVGO/earnings-forecasts)、検索要約）。1Q は 2027/1/31 に終わる | 推定（中） |

## 一番大きなリスク
**対中法案の署名をきっかけにした半導体の一斉売り**（見立て、確度 中）。AVGO は SMH との相関が 0.79（screener.md）で、会社固有の業績より半導体全体の気分で動く局面にある。ブロードコム固有の影響額は、記事ベースでは「判断材料が足りない」とされている（[24/7 Wall St. 12/22](https://247wallst.com/investing/2026/12/22/the-next-big-wave-of-ai-chips-says-morningstars-dave-sekera-about-broadcom-the-stock-just-fell-4-as-china-chip-curbs-hit-semiconductors/)）。

## スクリーナーからの確認依頼への答え
1. **20日 +33% の理由**: 次の3つが重なった（事実、二次情報）。(a) 11/20〜11/25 の急落からの戻り。11/20 は −12.2%（346.65→304.41、出来高 6,011万株、Tiingo）で、急落の理由は**未取得**。(b) 12/9 の決算の上振れと AI 見通しの引き上げ（12/10〜11 に +10.9%）。(c) 12/17 の半導体全体の上げ（+7.9%）。12/18 の出来高 1億37万株（Tiingo）は突出しているが、理由は**未取得**（12/18 は四半期末の先物・オプションの清算日（SQ）にあたるので、その需給の見立て、確度 低）。
2. **次の決算日**: **未発表**。推定は 2027年3月上旬（前年は 3/4）。スイングの保有期間（数日〜数週間）ならまたがない見込み。
3. **対中チップ法案の影響**:
   - 事実: FY26 の中国（香港含む）向け売上は 144.70億ドルで、全体 1,065.31億ドルの 13.6%（10-K の地域別売上を検索要約で取得し、python で計算）。FY25 は 111.55億ドル（約17.5%）。会社は「台湾・シンガポール・中国に出荷した製品の大半は、米欧の最終顧客の機器に入る」としていて、最終需要としての中国の比率はこれより小さい。法案は 3A090・4A090 の区分と性能基準を超えるチップが対象で、データセンター向けには位置確認を求める（[IBTimes](https://www.ibtimes.com/chip-stocks-fall-china-ai-chip-restrictions-3811196) ほか）。
   - 見立て（確度 中〜低）: 業績への直接の打撃は NVDA より小さい。AVGO の AI 売上の柱は米国ハイパースケーラー向けのカスタムチップだから。ただし株価は相関 0.79 で SMH と一緒に売られる。加えて、中国の報復（休戦延長は法案を対象外としている、news.md）や、北京の国有データセンター向けスイッチ審査（[TIKR](https://www.tikr.com/blog/china-went-from-32-to-17-of-broadcoms-sales-since-2023-heres-what-beijings-switch-review-actually-puts-at-risk)、Reuters は確認できず）が二次リスクになる。
   - 下値の目安（Tiingo の指標から計算）: 12/22 安値 378.66（終値から −5.25%）、SMA200 367.74（−7.98%）、2ATR 下の 361.25（ATR14 19.20）、SMA20 345.50（−13.55%）。
4. **1株の損失上限との関係**（brief の 1回 30.9 ドル）: 1株 399.65 ドルなら、損切りを **368.75 ドルより上**に置かないと上限を超える。SMA200（367.74）割れを撤退点にすると 31.91 ドルで、上限をわずかに超える。12/22 安値 378.66 割れなら 20.99 ドル。

**条件（見立て）**: 「法案が署名されても SMA200 367.74 の上を終値で保てれば」、または「拒否権・放置で 20日高値 403.00 を出来高を伴って上抜けたら」検討の対象。**撤退の目安は 12/22 安値 378.66 割れ。遅くとも 369 ドル（SMA200 の少し上で、1株の損失上限 30.9 ドルに収まる水準）割れ**。

※ 補足: 24/7 Wall St. は 12/22 の株価を 383.26 ドルとしているが、Tiingo 終値の 388.94 と合わない。日中の値と見られるので、この数字は使わない。判断材料であり、売買の推奨ではない。
