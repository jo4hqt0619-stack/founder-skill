# CTAS Cintas 2026-12-31（木）寄り前、デイリー（年内最終日）
判定: **中立〜やや強気（確度 中〜低）**（前回 12/30 と同じ。12/30 の −1.24% で入る位置から少し遠のいた。今日は SPY のルールで新規なし）

- 土台: market/2026-12-30/stocks/CTAS.md（その前は 12/29・12/28、research/2026-12-27）。業績・バリュエーション・同業比較はそちら。今日は変化だけ。
- 価格の出典: Tiingo end-of-day、market/prices/CTAS.json（取得 2026-12-31 09:05 ET、brief.md）。**Tiingo への新規リクエストはしていない**。計算は python。
- 作成: 2026-12-31 09:1x ET。WebSearch 1回（09:1x ET）。WebFetch は使っていない。

## 一言で: なぜ今この銘柄か
12/30 は SPY −0.90%（SMA200 を終値で割った）・11セクター全部安の日に **−1.24%**（終値 228.95）。前2日（12/28〜29）の薄商いの上げ +1.53% をほぼ吐き出した。下げは全体安の範囲で、会社のニュースはない（news.md）。SPY との相関 0.28（screener.md、60日）の「守りの軸」という役割は変わらない（見立て、確度 中）。見直しのきっかけは引き続き「出来高を伴う 233.91 の終値上抜け」。年内には来ない公算が大きく、確認は 1/4 以降。

## 12/30 の値動き（事実、Tiingo EOD）
| 項目 | 値 | 出典 |
|---|---|---|
| 始値 / 高値 / 安値 / 終値 | 231.12 / 231.325 / 228.37 / **228.95** | market/prices/CTAS.json（12/31 09:05 ET 取得） |
| 前日比 | **−1.24%**（12/29 終値 231.82 から） | 同上、brief.md |
| 引け位置 | 日中レンジの下から 20%（安値近くで引け） | 同上、python |
| 出来高 | 1,214,674（直前 50日平均 約209万の **0.58倍**）。下げの日の方が上げの2日（0.47・0.50倍）よりやや多い | 同上、python |
| 52週高値 | 232.92（indicators-all.md）まで +1.7%。日足の最高値は 11/5 の 233.46（CTAS.json） | indicators-all.md、CTAS.json |
| SMA20 / SMA50 / SMA200 | 223.47 / 223.11 / 195.29（すべての上。SMA20 の +2.5%） | indicators-all.md、python |
| RSI14 / ATR14 | 58 / 4.39 | indicators-all.md |
| 入る位置 233.91 まで | **+2.17%**（前回 +0.90%） | screener.md、python |
| 撤退 220.92 まで | −3.51%（1.83 ATR） | screener.md、python |
| 予想 PER | 約41.0倍（228.95 ÷ FY27 調整 EPS 見通し中央 5.58、前回メモの値、python） | 前回メモ |
| 12/31 寄り前の値 | **未取得** | — |

見立て（確度 中〜低）: 寄りで高く始まり安値近くで引けた形は、議事要旨（12/30 14:00 ET、タカ派。macro.md）後の全体安に付き合った動き。出来高は少し増えたが 1.0倍には遠く、「売りが出た」とまでは言えない。

## 「年内完了」と「公判 2027-06-14」の食い違い（確認依頼への答え）
| 記述 | 出典と日付 | 書かれた時点の状況 |
|---|---|---|
| 「FTC の調査が先に終わらなければ 12/11 まで完了しない」「**年内に完了見込み**」 | [ASI Central](https://members.asicentral.com/news/industry-news/october-2026/cintas-moves-closer-to-unifirst-deal-after-regulatory-review/)（URL のパスが october-2026＝**2026年10月**の記事。本文は会員ページで未読、earnings.md と検索要約による）。同じ時期の [MLex（時期合意）](https://www.mlex.com/mlex/articles/2534850/cintas-unifirst-agree-not-to-close-before-dec-11-unless-us-ftc-closes-merger-probe-sooner)。12/31 09:1x ET の私の検索要約では、時期合意は **10/2**（第二次要請への対応完了と同日） | FTC 提訴の**前**。会社の当時の見通し |
| FTC＋7州＋DC が差止めを提訴（D. Mass. 1:26-cv-15330）。訴状は合意による一時差止めを求め、判断まで両社は完了しない | [カリフォルニア州司法長官掲載の訴状（2026-12-02 付）](https://oag.ca.gov/system/files/attachments/press-docs/001-20261202-plaintiffs-complaint-permanent-injunctionredacted-ecf-stamped.pdf)、[Boston Globe 12/4](https://www.bostonglobe.com/2026/12/04/business/cintas-unifirst-merger-ftc-antitrust-lawsuit/)（12/28 CTAS.md） | 10月の見通しを覆した出来事 |
| **公判 2027-06-14** | [MLex 12/24](https://www.mlex.com/mlex/mergers-acquisitions/articles/2571134/cintas-unifirst-merger-challenge-set-for-june-14-trial)、[Uniform.News](https://uniform.news/cintas-and-unifirst-will-face-the-ftc-at-trial-on-june-14-and-cintas-is-attacking-the-agencys-national-customer-market)（12/28 news.md、検索要約。**裁判所のスケジュール命令は未読**） | 一番新しい |
| FTC は連邦地裁で差止め請求中 | [Cooley 12/10](https://www.cooley.com/news/insight/2026/2026-12-10-cintas-unifirst-merger-challenge-antitrust-lessons-for-merging-companies)（news.md） | 提訴後も係争中 |

**判断（確度 中）: 矛盾ではなく、古い情報。** 「年内完了」は 10月（提訴の約2か月前）の会社見通しで、12/2 の提訴と一時差止めの合意で前提が崩れた。新しい方の「公判 2027-06-14」（12/24）を採る。完了の発表は見つかっていない（earnings.md、私の 12/31 の検索でも出ず）。スクリーナーの判断と同じ。残る弱点は、公判日が二次資料（MLex・Uniform.News）だけで、ドケットを読んでいないこと。

関連: 合併契約の期限 1/10 は条件により 4か月×2回（5/10・9/10）延長可（12/28 news.md、SEC 提出書類の検索要約、本文未読）。12/31 の検索では「10か月＋4か月×2」は **2025年12月の非拘束の提案時点**の記述として出てきた（最終契約の条項は未確認）。**延長の 8-K は未取得**（12/31 09:1x ET の検索で見つからず）。

## 今日の変化（事実と見立て）
| 項目 | 内容 | 出典 | 確度 |
|---|---|---|---|
| SPY のルール | SPY 729.61 が 733.70 を割った → **12/31 は新規なし**。共通の見直し条件「SPY が SMA200 を終値で割る」にも当たる | brief.md、screener.md | 高 |
| 10年債 | 12/30 終値 約5.056%（引けの時刻は出典になし）、今朝 5.14%（08:46 ET、mlq.ai）。原油 +5〜6% | screener.md、macro.md | 中 |
| UNF 1Q FY27 決算（1/6 寄り前） | 第三者カレンダー（MarketBeat・Benzinga）のみ、**会社告知は未確認**。EPS 予想 2.28、売上予想 6億4,785万ドル | earnings.md | 中〜低 |
| UNF 株価 | **未取得** | — | — |
| 12/30 −1.24% の理由 | 会社ニュースなし。全体安 | news.md | 中 |

見立て（確度 中）: 予想 PER 約41倍の CTAS にとって、10年債 5.14% は逆風。ただ SPY 相関が低く、12/30 も下げは SPY の約1.4倍（−1.24% vs −0.90%）にとどまり、崩れてはいない。

## 強気シナリオ / 弱気シナリオ（見立て）
- **強気（確度 中〜低）**: 1/4 以降に SPY が SMA200 を回復し、CTAS が終値 233.91 超え＋出来高 1.0倍以上（約209万株）。11/5 高値 233.46 を抜けて新値圏へ。
- **弱気（確度 中）**: 10年債 5.10% 超が年を越して定着 → 倍率が縮む。233 前後での二度目の天井（11/5 と 12/29）の形が残り、SMA20（223.47）を割ると撤退 220.92 が近づく。

## カタリストと日付
| 日付 | 内容 | 確度 |
|---|---|---|
| 12/31 | 年内最終日。10年債の終値（金利経由） | 高（brief.md） |
| 1/4 09:30 ET | 休場明け。新規の判断は SPY の SMA200 回復が前提 | 高 |
| **2027-01-06 寄り前** | UniFirst 1Q FY27 決算（第三者カレンダー、会社告知未確認） | 中〜低 |
| 2027-01-10 | 合併期限（延長の 8-K は未取得） | 中 |
| 2027-01-28 | カナダ競争審判所の参加申立て期限（二次情報） | 低 |
| 3月下旬（推定） | CTAS 3Q FY27 決算（earnings.md） | 中〜低 |
| 2027-06-14 | FTC 訴訟の公判（MLex 12/24） | 中 |

## 一番大きなリスク
前回と同じ **バリュエーション × 金利**（予想 PER 約41倍、10年債が今朝 5.14%）。合併は長期戦（結論は早くて夏）で、短期の崖ではない（見立て、確度 中）。

## スクリーナーからの確認依頼への答え
1. **「年内完了」記事の日付**: 2026年10月（ASI Central の URL パス、時期合意は 10/2）。FTC 提訴（12/2）より前。**MLex の公判 6/14**: 12/24 の報道（二次資料）。ドケットは未読。→ 公判 6/14 を採る（確度 中）。
2. **1/10 の延長 8-K**: **未取得**（12/31 09:1x ET の検索で見つからず）。

## 判断材料（条件）
- **検討の条件**: 1/4 以降、SPY が終値で SMA200 を回復したうえで、CTAS が終値 **233.91 超え＋出来高 1.0倍以上**。12/31 は新規なし。
- **撤退の目安**: **220.92**（終値、plan.py、screener.md）。2株なら損失 25.98 ドル（上限 約30.7 以内）。2株は 220.92 のときだけ、WELL と合計4株まで（candidates.md）。
- 1/6 の UNF 決算や 1/10 前後の 8-K で「訴訟の長期化・統合断念」が出たら、初日の反応を見てから判断（見立て、確度 低）。断念なら CTAS が 3.5億ドル払う（12/28 news.md）。

出典（12/31 の検索）: [ASI Central（2026年10月）](https://members.asicentral.com/news/industry-news/october-2026/cintas-moves-closer-to-unifirst-deal-after-regulatory-review/)、[MLex（時期合意）](https://www.mlex.com/mlex/articles/2534850/cintas-unifirst-agree-not-to-close-before-dec-11-unless-us-ftc-closes-merger-probe-sooner)、[Law360](https://law360.com/articles/2476573)、[Barchart（買収発表）](https://www.barchart.com/story/news/683727/cintas-to-acquire-unifirst-in-5-5-billion-transaction-that-expands-service-capabilities-enhances-workday-solutions-and-advances-industry-innovation)
