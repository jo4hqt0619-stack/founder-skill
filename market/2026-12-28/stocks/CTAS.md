# CTAS Cintas 2026-12-28（月）寄り前、デイリー
判定: **中立〜やや強気（確度 中〜低）**（前回 research と同じ。1/10 の不確実さが減った分だけ「やや強気」寄り）

- 土台: market/research/2026-12-27/stocks/CTAS.md（業績・バリュエーション・同業比較はそちら。今日は変化だけ書く）。
- 価格の出典: Tiingo end-of-day、**最新 2026-12-24 終値 228.32**（短縮取引）、取得 2026-12-28 09:05 ET（brief.md、indicators-all.md）。**前回 research と同じデータ**。Tiingo への新規リクエストはしていない。
- 作成: 2026-12-28 09:12 ET ごろ。WebSearch 3回（09:0x〜09:1x ET）。WebFetch は sec.gov・uniform.news とも名前解決できず未読（ネットワーク許可外）。

## 一言で: なぜ今この銘柄か
業績（2Q FY27 売上 +9.5%、organic 9.3%、通期見通し引き上げ）は前回確認済みで変化なし。今日の新しさは **UniFirst 買収の「1/10 期限切れ」リスクが小さくなったこと**と、今朝の半導体主導の先物安から最も遠い候補であること（SMH 相関 0.02、screener-indicators.md）。市場が見直すきっかけは、引き続き「52週高値の上抜け」か「訴訟の決着」（見立て）。

## 今日の変化（事実、出典つき）
| 項目 | 内容 | 出典 | 確度 |
|---|---|---|---|
| 公判日 | FTC＋7州＋DC の差止め訴訟（D. Mass. 1:26-cv-15330）の**公判は 2027-06-14**。両社は却下・略式判決の申立てをせず本案審理へ | [MLex 12/24](https://www.mlex.com/mlex/mergers-acquisitions/articles/2571134/cintas-unifirst-merger-challenge-set-for-june-14-trial)、[Uniform.News](https://uniform.news/cintas-and-unifirst-will-face-the-ftc-at-trial-on-june-14-and-cintas-is-attacking-the-agencys-national-customer-market)（news.md の検索要約。**本文・裁判所のスケジュール命令は未読**。私の再検索 09:1x ET では公判日の別ソースは見つからず） | 中 |
| 合併期限 | 1/10 の期限は条件により **4か月×2回（5/10、9/10）自動延長可**。公判 6/14 は 9/10 の枠内 | [Cintas 8-K](https://www.sec.gov/Archives/edgar/data/723254/000095010326003567/dp243132_8k.htm)、[UniFirst 10-Q（stocktitan）](https://www.stocktitan.net/sec-filings/UNF/10-q-unifirst-corp-quarterly-earnings-report-4a953b748b24.html)（news.md 経由。8-K は WebFetch で未読） | 中 |
| 延長の発表 | **1/10 の延長が実際に発動・発表されたかは未取得**（09:1x ET の検索で見つからず） | — | — |
| 解約金 | 反トラスト不成立で解約なら **CTAS → UniFirst に 3.5億ドル**、UniFirst 側の解約金 2.133億ドル | news.md（SEC 提出書類の要約） | 中 |
| 審理中の扱い | 訴状は「合意による一時差止め（stipulated TRO）」を求めており、判断まで両社は完了しない | [カリフォルニア州司法長官 掲載の訴状](https://oag.ca.gov/system/files/attachments/press-docs/001-20261202-plaintiffs-complaint-permanent-injunctionredacted-ecf-stamped.pdf)、[Boston Globe 12/4](https://www.bostonglobe.com/2026/12/04/business/cintas-unifirst-merger-ftc-antitrust-lawsuit/) | 中〜高 |
| 寄り前・夜間の値 | **未取得**。検索で出た [Public.com](https://public.com/stocks/ctas/pre-market)（174.18）・[StockMarketWatch](https://stockmarketwatch.com/stock/CTAS/premarket)（211.72）は日付不明で 12/24 終値 228.32 と大きく食い違うため使わない | — | — |
| 地合い | 05:40 EST ナスダック100 先物 −0.92%、S&P −0.46%（TipRanks、screener.md 経由）。CTAS 個別の寄り前は未取得 | screener.md | 中 |

見立て（確度 中）: 3.5億ドルは時価総額 約907億ドル（前回の推定）の約0.4%（python）で、断念でも業績面の打撃は小さい。公判 6/14 → 判決はその後なので、**買収の結論は早くて夏**。それまでは「業績で動く株」に戻り、1/10 前後は「延長」の見出しが出ても値動きは小さい公算（見立て、確度 中〜低）。

## 事業と業績 / バリュエーション
前回から変化なし（2Q FY27 売上 30.66億ドル +9.5%、調整 EPS 1.41、FY27 調整 EPS 見通し 5.55〜5.61、予想 PER 約40.9倍＝228.32 ÷ 5.58、PSR 約7.4倍（推定）。同業 UNF・ARMK の約2倍の倍率）。出典は research/2026-12-27/stocks/CTAS.md。FCF・負債は**未取得**のまま。

## 強気シナリオ / 弱気シナリオ（見立て）
- **強気（確度 中）**: 年明けの出来高回復で 52週高値 232.92 を抜け、終値 233.91 超え（screener のブレイク位置、12/24 終値から +2.45%、python）。半導体からの資金の逃げ先として非ハイテクの安定成長株が選ばれる。
- **弱気（確度 中）**: 10年債の上昇（12/30 FOMC 議事要旨）で高 PER 株の倍率が縮む。WELL と相関 0.56（screener-indicators.md）で金利に同じ向きで弱い。訴訟長期化で一時費用（2Q 2,410万ドル）が続く。

## カタリストと日付
| 日付 | 内容 | 確度 |
|---|---|---|
| 12/30 14:00 ET | FOMC 議事要旨（金利経由） | screener.md |
| 2027-01-10 | 合併期限（自動延長で 5/10 へ移る見込み、発表の有無は未取得） | 中 |
| 3月下旬（推定、2027-03-25 前後の水曜寄り前） | 3Q FY27 決算。会社発表なし（前年 3Q は 2026-03-25、[Business Wire](https://www.businesswire.com/news/home/20260325679006/en/)） | 中〜低 |
| **2027-06-14** | FTC 訴訟の公判開始（MLex） | 中 |
| 2027-09-10 | 合併期限の最終延長日 | 中 |

## 一番大きなリスク
前回と同じく **バリュエーション × 金利**（予想 PER 約41倍）。訴訟は 1/10 の崖が消えた代わりに、**半年以上の長期戦**になった（見立て）。

## スクリーナーからの確認依頼への答え
1. **1/10 の合併期限の延長発表が出たか**: **未取得**（12/28 09:1x ET の検索で見つからず。8-K 本文も未読）。契約上は条件付き自動延長のため、発表なしでも延長される可能性が高い（見立て、確度 中）。
2. **公判 6/14 の一次資料（裁判所のスケジュール命令）**: **未取得**。MLex 12/24・Uniform.News の要約のみ。確認には D. Mass. 1:26-cv-15330 のドケット（PACER / CourtListener）が必要。

## 判断材料（条件）
- テクニカル（Tiingo 12/24、indicators-all.md）: SMA20 222.88・SMA50 222.06・SMA200 194.72 の上、RSI 59、ATR14 4.55、52週高値 −2.0%、20日 +0.3%（勢いは弱い）。
- **検討の条件**: 終値で **233.91 超え＋出来高 1.0倍以上**（screener と同じ。12/24 終値から +2.45%）。今日の寄り前の値は未取得なので寄り付き後に判断。
- **撤退の目安**: plan.py の損切り **220.92**（screener-indicators.md。233.91 で入れば1株 −12.99、2株 −25.98 ドル＝口座の1% 30.7 ドル以内、python）。前回 research の 217（決算の上げを全部失う形）を使うなら、233.91 から1株 −16.91・**2株 −33.82 ドルで1%を超える**（python）ので1株に限る。
- 株数: 1株 7.6%、2株 15.2%（上限側）（入る位置 233.91 ÷ 3,074、python）。WELL と合計4株まで（risk.md）。
- 「買収断念」の見出しが出た場合は方向が読みにくいので初日の反応を見てから（見立て、確度 低）。
