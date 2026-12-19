# market-reports

米国株デスク（skills/us-stock-desk、ブランチ claude/affectionate-edison-86k600）の
保存先。

- `market/watchlist.md`: ここを編集すると、毎時の巡回と朝のデイリーが見張る。
  書き方は `market/watchlist.example.md`。
- `market/<取引日>/`: 平日の寄り前に10人のデスクが書くレポート一式。
  `daily-report.md` が本体。毎時の巡回はいちばん新しいものの候補と撤退ラインを見る。

毎時の巡回（pulse）は push しない。結果はプッシュ通知とそのセッションで見る。
