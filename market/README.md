# market-reports

米国株デスク（skills/us-stock-desk、ブランチ claude/affectionate-edison-86k600）の
保存先。

- `market/candidates.md`: デスクが自分で見つけた「これから上がりそうな株」の候補
  （最大10銘柄）。毎週日曜の research で作り直し、平日朝のデイリーで更新する。
  毎時の巡回はここの検討ゾーンと撤退ラインを見張る。
- `market/track-record.md`: 候補にした全銘柄の成績（S&P500 比）。外れも消さない。
- `market/research/<日付>/`: 週次の銘柄発掘のレポート一式。
- `market/<取引日>/`: 平日の寄り前に10人のデスクが書くレポート一式。
- `market/watchlist.md`（任意）: 自分で追加で見張らせたい銘柄があれば作る。
  書き方は `market/watchlist.example.md`。なくても動く。

毎時の巡回（pulse）は push しない。結果はプッシュ通知とそのセッションで見る。
