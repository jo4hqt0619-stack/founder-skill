# ORCL Oracle 2026-12-23
判定: 中立（確度 低） ※価格データ未取得のためテクニカル確認ができていない

**取得の制約**: Tiingo は時間あたり上限で ORCL の日足が未取得（screener-indicators.md、08:40〜08:41 ET のエラー）。market/prices/ に ORCL は無い。investor.oracle.com・seekingalpha.com・fourweekmba.com はネットワーク許可外で本文を開けず（WebFetch 失敗、09:00 ET ごろ）。以下の会社数字は **WebSearch の検索要約経由で一次資料の本文は未確認**。取得時刻はいずれも 2026-12-23 09:00 ET ごろ。

## 一言で: なぜ今この銘柄か
年初来 −46〜49% と大きく売られた後（247wallst 12/14・12/16）、12/14 の Q2 FY27 決算が売上・OCI で予想超え → 12/15 に +約10%、週間 +約23%。「資金繰り不安で売られすぎた AI インフラ株」が見直される入口にいるかどうか、が論点。ただし FCF は大幅マイナスで、見直しのきっかけは「資金需要が減った」と市場が信じること（Citi の論点）に尽きる。

## 事業と業績（数字は出典つき）
Q2 FY27（9〜11月、12/14 発表）。出典: Oracle IR リリース（[investor.oracle.com](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion)、検索要約）、[stockanalysis](https://stockanalysis.com/news/orcl-q2-fy2027-earnings-beat/)、[finviz](https://finviz.com/news/433446/oracles-oci-surge-delivers-a-beat-and-raise-but-a-24-billion-cash-burn-and-an-rpo-reset-keep-a-41-sell-off-in-focus)
- 売上 221億ドル（前年比 +38%）、会社ガイダンスを約10億ドル上回る。
- セグメント: クラウドインフラ（OCI）100億ドル（+146%）／クラウドアプリ 43億ドル（+10%）／ソフトウェア −4%（金額 未取得）／ハード・サービス 未取得。
- RPO（受注残）6,380億ドル（前年比 +1,150億ドル）だが、8月末 6,640億ドルから**前期比で減少**。期中に Google・Meta などと 420億ドルの新規 OCI 契約。減少理由はリリースに説明なし（10-Q で要確認）。
- 営業CF 64億ドル、設備投資 約310億ドル（Bloomberg 予想 202億ドル）、**FCF 約 −244億ドル**。通期設備投資 900〜950億ドルを維持。CFO「Q3・Q4 の設備投資は軽くなる」、下期 FCF 約 −50億ドル見通し（[finviz](https://finviz.com/news/433838/oracle-eps-soaring-cloud-revenue-a-path-to-positive-fcf)、[stocktwits](https://stocktwits.com/news-articles/markets/equity/orcl-pares-some-after-hours-gains-on-heavy-capex-rising-debt-cfo-warns-margins-will-face-near-term-pressure-despite-strong-demand/cN5UjhWRaGG)）。
- 通期 FY27 ガイダンス: 売上 900億ドル超、非GAAP EPS 8.10 ドル超。Q3 売上 233.8〜240.7億ドル。長期: FY28 下期に FCF 黒字化、FY29 FCF 300億ドル超、FY30 売上 2,250億ドル以上。
- 粗利率・営業利益率: **未取得**（CFO は「短期は利益率に圧力」と発言、stocktwits）。
- 資金: 期中に借入と新株で 200億ドル調達、FY30 まで投資資金は確保済み（借換を除く）と会社説明。負債は約1,300〜1,350億ドル（リース込み 1,690億ドルの推計も）、ソースで食い違い（[dealroom](https://dealroom.co/news/139759-oracle-taps-25b-bond-as-debt-hits-130b-and-rating-slips-to-junk-s-edge/) ほか）。S&P は BBB-（7/9、投資適格の最下位）、Moody's Baa2 ネガティブ（同）。新株発行＝希薄化も論点。
- 直近4四半期の推移表: **未取得**（一次資料に届かず）。

## 株価（すべて二次情報、Tiingo 未取得）
| 日付 | 値 | 出典 |
|---|---|---|
| 12/7 | 52週安値 92.27 | trefis（検索要約） |
| 12/14 終値 | 98.60 | fourweekmba（検索要約） |
| 12/18 終値 | 120.46（前日 120.01） | [AAII](https://www.aaii.com/investingideas/article/580992-why-oracle-corporation8217s-orcl-stock-is-up-558) |
| 12/21 | 「5日 +23.96% 後、20日高値を維持」 | [journalarta](https://journalarta.com/en/2026/12/21/oracle-orcl-holds-20-day-high-after-23-96-five-day-surge-as-patch-and-pipeline-delays-loom/) |
| 12/22 終値・寄り前 | **未取得** | — |
| 52週高値 | 250.25（12/4 時点の表示） | investing.com（検索要約） |

SMA20/50/200・RSI・ATR・出来高倍率: **未取得**。12/14 時点で SMA200 の 35.1% 下（trefis 検索要約）→ 12/18 の 120 前後でも SMA200 の下にいる可能性が高い（見立て、確度 中）。
参考（python で計算、12/18 終値ベース）: 1株 120.46 ドル = 口座 3,090 ドルの 3.9%。52週安値から +30.6%、52週高値から −51.9%。

## バリュエーション（同業比較の表）
| 銘柄 | 予想PER | PSR | EV/EBITDA | 出典・時点 |
|---|---:|---:|---:|---|
| ORCL | 約14.9倍（計算: 12/18 終値 120.46 ÷ FY27 EPS ガイダンス 8.10）。決算前 約12倍・後 約13倍、5年平均 21倍 | 未取得 | 未取得 | AAII・会社ガイダンス／[trefis 12/16](https://www.trefis.com/stock/orcl/articles/635238/what-s-different-about-oracle-stock-after-earnings/2026-12-16) |
| MSFT | 約23倍 | 未取得 | 未取得 | [TIKR](https://www.tikr.com/blog/microsoft-alphabet-or-amazon-the-one-cloud-stock-id-own-through-2027)（「12/8 終値」、年の特定不可） |
| AMZN | 約25倍 | 未取得 | 未取得 | 同上 |
| GOOGL | 約20倍 | 未取得 | 未取得 | 同上 |
同業の数字は日付が不確かで参考値。ORCL は PER で同業より大幅に安いが、FCF が赤字で負債が重いため「安いのは理由がある」状態。PER だけで見直しは起きない。

## 強気シナリオ / 弱気シナリオ
- 強気（見立て、確度 低〜中）: 設備投資のピークアウト（Q3・Q4 軽め）と「FY30 まで資金確保」を市場が受け入れ、信用スプレッドが縮む → 決算前 12倍から平均 21倍方向へ戻る。OCI +146% と Google・Meta の契約が「OpenAI 依存」を薄める。Citi は資金需要の「大幅な減少」を挙げ強気（[stocktwits](https://stocktwits.com/news-articles/markets/equity/orcl-stock-could-nearly-triple-citi-says-citing-meaningful-reduction-in-funding-needs/cN508tRR9H9)）。
- 弱気: RPO の前期比減少（6,640→6,380億ドル）が受注の質への疑問を呼ぶ。FCF −244億ドル、希薄化、BBB- からの格下げ（ジャンク化）リスク、10年債 5% 前後で利払い増（macro.md）。決算後 6社が目標株価を引き下げ、中央値 220→162.50 ドル、引き上げ 0（fourweekmba 検索要約）。Yorkville Ives は 120 ドルへ引き下げ（In Line）。
- アナリスト平均目標株価: **未取得**（236.18 ドルは 12/1 時点で決算後の引き下げ前。最新値は確認できず）。中央値 162.50 は 12/18 終値比 +34.9%（計算）。

## カタリストと日付
- 12/23 08:30 ET PCE・GDP（macro.md）: 金利上昇は ORCL の資金コスト懸念に直結。
- 社債スプレッド・格付け会社の判断（日付 未定）。Oracle は 2026 年中の追加社債発行なしと表明済み。
- 次回 Q3 FY27 決算: **日付未取得**（例年3月中旬、見立て）。RPO の再増加と設備投資の減速が確認ポイント。
- 大口顧客（OpenAI など）の資金調達ニュース。

## 一番大きなリスク
資金繰り（FCF 大幅赤字 × 1,300億ドル超の負債 × 5% 金利）。格下げや追加の株式調達が出れば、決算後の戻り（+約23%）は簡単に消える。

## スクリーナーからの確認依頼への答え
- **12/22 の格上げの証券会社名と目標株価**: **未確認**。news.md の出典は Seeking Alpha の「SA analyst upgrades/downgrades」まとめ（本文はネットワーク許可外で開けず）。このシリーズは Seeking Alpha 寄稿者の格付け変更をまとめる形式の回が多く、ウォール街の証券会社の格上げでない可能性がある（見立て、確度 中）。12/22 付の大手証券の ORCL 格上げは検索で見つからず。材料としての重みは小さいと見る。
- **日足の取り直しとトレンド確認**: Tiingo 上限のため未実施（指示により新規リクエストなし）。二次情報では 12/14 の 98.60 → 12/18 の 120.46 と急反発、20日高値圏だが SMA200 の下（推定）。**Tiingo 復旧後に日足を取り、SMA20/50/200 と出来高を確認すること。**
- 判断材料（助言ではない）: 検討するなら「12/15 の決算後ギャップ（12/14 終値 98.60 → 12/15 約 108）を埋めずに 120 前後を保ち、SMA50 を上抜く」ことが条件。撤退の目安は決算後ギャップの起点付近 108 割れ（終値ベース、日足未取得のため暫定値）。
