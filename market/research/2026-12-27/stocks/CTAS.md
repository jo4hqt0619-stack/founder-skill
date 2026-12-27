# CTAS Cintas 2026-12-27（research、見立て 数週間〜数か月）
判定: **中立〜やや強気（確度 中〜低）**。業績は本物だが、PER 約41倍（予想）で織り込み済みに近く、次の明確なカタリストは「UniFirst 訴訟の進展」と「3月下旬の 3Q 決算（日付未発表）」。

- 価格の出典: Tiingo end-of-day（market/prices/CTAS.json、screener-indicators.md）、最新 2026-12-24 終値（短縮取引）、取得 2026-12-27 13:29 ET（screener.md）。新規の Tiingo リクエストはしていない。
- ニュース・数字は WebSearch の検索要約（2026-12-27 13:4x〜13:5x ET）。**一次資料（8-K 99.1、sec.gov）と finviz 転載は WebFetch で名前解決できず未読**（ネットワーク許可外）。数字は複数の要約で一致したものだけを使う。

## 一言で: なぜ今この銘柄か
12/17 の 2Q FY27 決算で売上・EPS とも予想超え、通期見通しを2四半期続けて引き上げ（1Q でも引き上げ、finimize 見出し）。株価は 52週高値 232.92 の −2.0% で trend up、SMH 相関 0.03 と AI 設備投資と無関係な「安定成長株」の枠。ただし市場が見直すきっかけは、業績よりも **UniFirst 買収の行方（訴訟・期限 1/10）** になりやすい（見立て）。

## 事業と業績（数字は出典つき）
- 事業: ユニフォームのレンタルと施設サービス（主力）、救急・安全用品（First Aid & Safety）、防火（Fire Protection）、ユニフォーム直販。
- **2Q FY27（11/30 締め、12/17 寄り前発表）**（会社リリースの要約: [Quiver](https://www.quiverquant.com/news/Cintas+Revenue+Rises+9.5%25+to+%243.07+Billion+in+Fiscal+Second+Quarter)、[grafa](https://grafa.com/en/news/united-states/cintas-q2-fiscal-2027-revenue-growth-9-5-percent)、[Benzinga](https://www.benzinga.com/node/64266146)、[Kalkine](https://kalkine.com/news/earnings/how-did-cintas-nasdaqctas-lift-its-outlook-after-a-95-sales-jump-and-usd-141-eps)）
  - 売上 30.66億ドル（前年 28.0億、+9.5%）、**既存事業成長率（organic）9.3%**。予想 30.28億ドル（Benzinga）。
  - 粗利率 51.2%（+80bp）。営業利益 7.152億ドル（+9.1%、UniFirst 関連の一時費用 2,410万ドル込み）→ 営業利益率 約23.3%（python: 715.2/3,066）。
  - GAAP 希薄化 EPS 1.36（+12.4%）、調整 EPS 1.41（+16.5%）、予想 1.37。
  - 株主還元: 配当 2.072億ドル（12/15 支払い）、自社株買い 4.982億ドル（四半期〜12/16）。
  - セグメント別 organic（MarketBeat 系の要約、**会社資料で未確認**、別記事は「会社は全社でしか開示していない」と食い違う）: First Aid & Safety +15.9%、ユニフォームレンタル +8.5%、直販 +7.6%、防火 +6.7%。
- **FY27 見通し（UniFirst を除く）**: 売上 121.5〜122.7 → **122.4〜123.0億ドル**、調整 EPS 5.45〜5.54 → **5.55〜5.61**（同上）。
- FCF・負債・現金: **未取得**（8-K 未読）。直近4四半期の推移も未取得。
- 株価反応: 12/16 終値 217.59 → 12/17 終値 225.39（**+3.6%**、出来高 306万株）、12/18 224.49（SQ 日で 562万株）、12/24 228.32（Tiingo EOD、python）。

## バリュエーション（同業比較の表）
| 銘柄 | 株価 | 時価総額 | PER 実績 | PER 予想 | EV/EBITDA | 出典 |
|---|---:|---:|---:|---:|---:|---|
| CTAS | 228.32（12/24 終値、Tiingo） | **約907億ドル（推定）** | 約45倍（11/25 時点） | **約40.9倍**（228.32 ÷ 会社見通し中央値 5.58、python） | 約24.9倍（日付不明） | 時価総額: [Motley Fool](https://www.fool.com/quote/nasdaq/ctas/) 11/25 終値 227.65 で 903.9億ドル → 株数 約3.97億 × 228.32（python。自社株買い分は未反映）。PER 実績: Fool 45.06・[Fidelity](https://digital.fidelity.com/prgw/digital/research/quote/dashboard/summary?symbol=CTAS) 44.5。EV/EBITDA: [vcpscanner](https://vcpscanner.com/compare/unf-vs-ctas-vs-armk-vs-abm)（日付不明） |
| UNF | 未取得 | 未取得（買収額 約55億ドル） | 未取得 | 23〜37倍（出典で食い違い） | 約12.0倍（12/8、実績） | [Macrotrends](https://www.macrotrends.net/stocks/charts/UNF/unifirst/ev-ebitda)、[finimize](https://finimize.com/content/unf-asset-snapshot)、vcpscanner |
| ARMK | 未取得 | 未取得 | 未取得 | 約20.3倍（日付不明） | 約13.4倍（日付不明） | vcpscanner |

PSR: 時価総額 約907億 ÷ FY27 売上見通し中央値 122.7億 ≈ **7.4倍**（推定、時価総額が推定値のため確度 中）。**同業の約2倍の倍率**で、上がる理由は「割安」ではなく「成長と利益率の持続」に限られる。

## 強気シナリオ / 弱気シナリオ（見立て）
- **強気（確度 中）**: 3Q（3月下旬）でも organic 8% 前後と見通し再引き上げ → 52週高値 232.92 を抜けて高値更新。訴訟は「買収断念」でも、統合費用と規制の重しが消えるので株価には必ずしも悪材料ではない（見立て、確度 低）。
- **弱気（確度 中）**: PPE 大口販売が下期に剥落し、First Aid の伸びが鈍化 → 「成長の質」に疑問。10年債 5% 超（brief/macro）で高 PER 株の倍率が縮む。訴訟が長引き、期限延長（5/10・9/10）のたびに不透明感、一時費用が続く。WELL との相関 0.55（screener.md）で金利に同じ向きで弱い。

## カタリストと日付
| 日付 | 内容 | 確度 |
|---|---|---|
| **2027-01-10** | UniFirst 合併契約の期限（条件付きで 5/10、9/10 に延長可） | 検索要約（[ifyouspent 解説](https://news.ifyouspent.com/en/news/cintas-unifirst-ftc-second-request-explained-december-2026)、[ctol](https://ctol.digital/news/cintas-unifirst-merger-antitrust-challenge-regulatory-risk-deal-economics/)）。一次資料未確認、中 |
| 未定 | FTC 訴訟（マサチューセッツ連邦地裁 1:26-cv-15330）の日程命令・審理日 | **未取得**（公判日・仮差止め審理の日程は見つからず） |
| **3月下旬（推定）** | 3Q FY27 決算（2/28 締め）。前年は 2026-03-25（水）寄り前（[Business Wire](https://www.businesswire.com/news/home/20260325679006/en/)） | 会社発表なし・推定 |
| 1/26〜27 | FOMC（金利感応度の確認） | brief/他メモ |

## 一番大きなリスク
**バリュエーション × 金利。** 予想 PER 約41倍は、organic 9% 台が続く前提。PPE 一時要因の剥落で下期の伸びが落ちれば、業績が良くても倍率が縮む。加えて UniFirst 訴訟は長期化しうる（FTC は行政審判でなく連邦地裁で恒久差止めを請求、[Cooley 12/10](https://www.cooley.com/news/insight/2026/2026-12-10-cintas-unifirst-merger-challenge-antitrust-lessons-for-merging-companies)）。

## スクリーナーからの確認依頼への答え
1. **12/17 決算と FY27 見通し**: 上記のとおり確認（売上 30.66億 +9.5%、organic 9.3%、調整 EPS 1.41、見通し EPS 5.55〜5.61・売上 122.4〜123.0億に引き上げ）。決算後のアナリスト: UBS 目標 235→262（Buy）、Wells Fargo 250→255（Overweight）、RBC 243 据え置き（Sector Perform、CY28 EPS 6.56 の約37倍）（[Benzinga](https://www.benzinga.com/node/64304752)、[Benzinga](https://www.benzinga.com/node/64310566)、日付は 12/18 とみられる）。平均目標株価は**未取得**。
2. **一時要因を除いた成長率**: 会社は「大口 PPE 販売は一度きりで下期は続かない」と説明（同上要約）。**寄与額と除外後の organic 率は未取得**。参考として、PPE を含まないユニフォームレンタルの organic +8.5%（未確認の要約）が「芯の成長率」の目安（見立て）。
3. **UniFirst 買収の状況**: 12/2〜3 に FTC と7州・DC が差止めを提訴（D. Mass. 1:26-cv-15330）、同日カナダ競争局も阻止へ。FTC は Cintas 39%・UniFirst 12%・Aramark 14% のシェアを指摘（[FTC](https://www.ftc.gov/node/339755)、[Boston Globe 12/4](https://www.bostonglobe.com/2026/12/04/business/cintas-unifirst-merger-ftc-antitrust-lawsuit/)、[news10 の訴状 PDF](https://www.news10.com/wp-content/uploads/sites/64/2026/12/federal-trade-commission-et-al-v-cintas-corporation-and-unifirst-corporation-complaint-2026.pdf)）。会社は当初 2026年内の完了を見込んでいた。**判決・和解・断念は 12/27 時点で見つからず。公判日は未取得**。2Q の関連一時費用 2,410万ドル。違約金の有無・額は未取得。
4. **次の決算日**: **会社発表なし（未取得）**。前年の例から **3月下旬（推定、2027-03-25 前後の水曜寄り前）**。
5. **時価総額**: 直接の 12/24 値は**未取得**。11/25 時点 903.9億ドル（Motley Fool）から株数を逆算し、12/24 終値で **約907億ドル（推定）**。

## 判断材料（条件）
- テクニカル（Tiingo 12/24）: SMA20 222.88・SMA50 222.06・SMA200 194.72 の上（SMA50 比 +2.8%、SMA200 比 +17.3%）、RSI 59、ATR14 4.55。過熱なし、勢いは弱い（20日 +0.3%）。
- **検討の条件**: 終値で 52週高値 232.92 を出来高 1.0倍以上で抜ける（12/28 以降、短縮週明けの出来高で判断）。
- **撤退の目安**: 終値で **217** 割れ（決算前日 12/16 終値 217.59 と決算日安値 217.88 の下＝決算の上げを全部失う形）。228.32 から −11.3 ドル、2株で −22.6 ドル（口座の1% 30.9 ドル以内、python）。2株 = 口座の 14.8%（上限側）、1株 7.4%。
- 訴訟で「買収断念」の報道が出た場合は、方向が読みにくいので初日の反応を見てから（見立て、確度 低）。
