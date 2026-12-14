# 流入順1133〜1142位の公式再確認（2026年12月14日）

基点 main `54f73707`。電話照会はしていない。未確認は制度がないことを意味しない。

| 順位・自治体 | 結論・保留 |
|---|---|
| 1133 益城町 | [津森地区乗合タクシー](https://www.town.mashiki.lg.jp/kiji0035401/index.html)の予約と乗降制限を解説。高齢者限定バス支援は確認できず保留。 |
| 1134 御船町 | [返納支援](https://www.town.mifune.kumamoto.jp/page9254.html?type=top)の対象交通を解説。2〜4万円の地域別内訳は案内本文にないため保留。 |
| 1135 水俣市 | [無料回数券](https://www.city.minamata.lg.jp/kiji0032406/index.html)の利用と再交付を解説。返納支援の券の期限は本文に記載がなく保留。 |
| 1136 南阿蘇村 | [みなモビ](https://www.vill.minamiaso.lg.jp/kiji0034880/index.html)の平日と土日祝の登録を解説。村独自返納特典・高齢者バス助成・タクシー助成は確認できず保留。 |
| 1137 南小国町 | [小国郷ライナー](https://www.town.kumamoto-oguni.lg.jp/gyoseijyoho/gyosei_kakukanojyoho/gyosei_jyohoseisakuka/gyosei_jyohoseisakuka_kurashi/22038)の経由地と運休日を解説。町独自返納特典・高齢者バス助成は確認できず保留。 |
| 1138 美里町 | [返納後の回数券](https://www.town.kumamoto-misato.lg.jp/kurashi_tetsuzuki/doro_kotsu/2/1374.html)の申請を解説。2024年の案内のため現在の受付・運賃・券期限は保留。高齢者タクシー助成も未確認。 |
| 1139 水上村 | 解説追加を保留。[川内号の案内](https://www.vill.mizukami.lg.jp/kiji003563/index.html)は古く現行運行条件が確認できない。独自返納特典と高齢者バス助成も未確認。独自解説の不足から noindex 候補に提案するが、一覧は変更しない。 |
| 1140 和水町 | [あいのりくん](https://www.town.nagomi.lg.jp/soshiki/machidukuri/bousaikoutsu/3_1700)の事前登録と乗継を解説。高齢者バス助成は確認できず保留。 |
| 1141 西原村 | [益城・西原空港ライナー](https://www.vill.nishihara.kumamoto.jp/kiji0031739/index.html)の実証運行と予約を解説。高齢者バス助成は確認できず保留。 |
| 1142 小国町 | [乗合タクシー](https://www.town.kumamoto-oguni.lg.jp/oguni_about/kotsuakusesu/21256)の往復予約を解説。町独自返納特典・高齢者バス助成・タクシー助成は確認できず保留。 |

無作為抽出 `random.Random(11331142).sample` による水俣市・和水町・小国町の解説を、上記原文の利用方法・登録と乗継・予約方法に照合。

## 検証と残件

全体ビルド1回は終了コード0。Python 113件、3問チェック、移動費・お出かけ計画のテストは合格。ローカルOrcaブラウザーで10ページの320px・390pxの横はみ出しがなく、比較帯と3問チェックの存在を確認。水俣市で75歳以上を選ぶとバス欄に「使えそうな支援あり」と表示された。

今回の調査は上記の解説出典と一部の既存制度出典の確認に限り、各自治体の既存制度データ全項目の原文照合は未完了。制度データの確認状態は更新していない。比較帯の隣接先との全項目突合とDOMテストも未完了で、マージ前に対応する。DOMテスト用の jsdom は未導入で、一時ディレクトリへの導入は自動承認に拒否された。

公開構成・SEO・支援ラベルは合格。全国原文検査は前回と同じ神戸市ICOCA終了注記1件を報告した。
