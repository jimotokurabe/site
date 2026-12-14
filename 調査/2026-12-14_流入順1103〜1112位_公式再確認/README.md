# 流入順1103〜1112位の公式再確認（2026年12月14日）

基点 main `8d0acfe8`。電話照会はしていない。未確認は制度が存在しないことを意味しない。

|順位・自治体|確認・保留|
|---|---|
|1103 大豊町|[乗合タクシー案内](https://www.town.otoyo.kochi.jp/download/?fid=9570&id=488&t=LD)全2ページを画像で確認し、町民対象と前日17時までの電話予約を解説。県手引きと[通院タクシー要綱](https://en3-jg.d1-law.com/otoyo/d1w_reiki/H422902600001/H422902600001_j.html)を全文照合し、「500円の助成」としていた表示を利用者負担500円・残額助成に訂正。現在の受付と乗合との併用時精算は保留（[Issue #429](https://github.com/jimotokurabe/site/issues/429)）。町独自の返納特典と高齢者バス助成は保留。|
|1104 大月町|[交通案内](https://www.town.otsuki.kochi.jp/life/dtl.php?hdnKey=1794)の生活交通バスと循環線の時刻表を解説。[支援一覧](https://www.town.otsuki.kochi.jp/life/dtl.php?hdnKey=2058)と[要綱](https://www.town.otsuki.kochi.jp/download/?fid=8688&id=1794&t=LD)を確認。対象便と現在の提示書類、返納特典・タクシー助成は保留。旧県警PDFは404のため[令和8年9月25日一覧](https://www.police.pref.kochi.lg.jp/docs/2023103100048/file_contents/file_2026928115159_1.pdf)に差し替え、宿毛支部による手数料補助を確認。|
|1105 佐川町|[ぐるぐるバス](https://www.town.sakawa.lg.jp/life/dtl.php?hdnKey=1605)の曜日別運行を解説。返納割引の年齢条件は明記されず保留。[福祉チケット](https://www.town.sakawa.lg.jp/life/dtl.php?hdnKey=2943)は障害者手帳の要件あり。|
|1106 四万十町|[町案内](https://www.town.shimanto.lg.jp/life/detail.php?hdnKey=1405)で返納者の初回申請書類を解説。[令和8年3月一覧](https://www.town.shimanto.lg.jp/download/?fid=64628&id=1614&t=LD)と県警一覧の額・郵送月に差があるため現行額は保留。[広報](https://www.town.shimanto.lg.jp/download/?fid=64102&id=215&t=KHN)の令和8年度交付条件を追記。年度内に80歳到達する人には利用実績にかかわらず交付する例外を追記。差は [Issue #427](https://github.com/jimotokurabe/site/issues/427)。|
|1107 四万十市|[デマンドバス案内](https://www.city.shimanto.lg.jp/soshiki/3/1348.html)の八束線は登録不要と解説。市独自の高齢者バス・タクシー助成は引き続き保留。|
|1108 宿毛市|[はなちゃんバス運賃](https://www.city.sukumo.kochi.jp/docs-05/2685.html)の返納者の半額と証明書を解説。65歳以上の確認書類、タクシー助成は保留。|
|1109 須崎市|[令和8年度案内](https://www.city.susaki.lg.jp/life/detail.php?hdnKey=5952)から本人確認書類の申請を解説し、対象施設の説明を修正。対象バス路線と支払方法は保留。|
|1110 土佐町|[チョイソコ](https://www.town.tosa.kochi.jp/life/detail.php?hdnKey=212)の登録と土曜乗車の予約を解説。[福祉タクシー要綱](https://www.town.tosa.kochi.jp/reiki/H407902600003/H407902600003_j.html)の令和6年改正を全文確認し、75歳以上等の対象・通院と入退院・料金・券を更新。現行受付・事業者、通院バス助成の現行条件・対象路線は保留。[要綱](https://www.town.tosa.kochi.jp/reiki/H406902600006/H406902600006_j.html)は検索ツールでは取得不能だったがcurlで取得し全文を確認。現行事業者と居住条件はなお保留。|
|1111 土佐市|[無料乗車証](https://www.city.tosa.lg.jp/life/detail.php?hdnKey=6348)の対象路線を解説。[返納案内](https://www.city.tosa.lg.jp/life/detail.php?hdnKey=1986)の対象欄と申請書類、県警一覧の差を記載。[申請書](https://www.city.tosa.lg.jp/download/?fid=51023&id=6348&t=LD)は75歳の誕生日の前日が属する月から申請・使用可と記載し、対象欄に追記。居住条件や返納支援の現行書類は保留（[Issue #427](https://github.com/jimotokurabe/site/issues/427)）。|
|1112 土佐清水市|[おでかけ号](https://www.city.tosashimizu.kochi.jp/kurashi/section/kikaku/12668.html)の事前予約と朝便の予約期限を解説。予約先は資料で異なり保留（[Issue #430](https://github.com/jimotokurabe/site/issues/430)）。返納者割引の住所・年齢条件は県警一覧と差があり保留（[Issue #427](https://github.com/jimotokurabe/site/issues/427)）。|

全10件に出典付きの解説を追加したため、解説を書けなかった自治体のnoindex追加提案は該当なし。noindex一覧は変更しない。抽出 `random.Random(11031112).sample` は土佐市・四万十町・土佐町で、対象路線、初回申請時の書類、登録と土曜日予約の各文を該当する原文と照合した。

## 追加確認が必要な範囲

四万十市は八束線のほか、後川と富山・蕨岡の画像PDFを目視で確認。発行年が古いため全エリアの現在の運賃・割引は保留。土佐町の通院バスの居住条件と福祉タクシーの現在の受付・事業者、土佐清水市の割引の年齢・住所条件は担当課での確認が必要。須崎市の別の高齢者等福祉タクシーチケットは[9月の市案内](https://www.city.susaki.lg.jp/life/detail.php?hdnKey=3915)で対象・併用不可を確認した。県の令和7年4月手引きは全68ページの本文を通読し、対象自治体の事例・一覧の条件を比較した。既存資料の時点と現行の運賃・受付状況を区別し、県の旧資料だけでは現行を断定しない。

## 途中の検証

全体ビルドを1回行った後、土佐町と土佐市の追加照合を反映し、市町村ページ・高知県の比較ページ・関連データを再生成した。Python 113件、全国比較・家族メモ・計測DOM、3問チェック、移動費・お出かけ計画テストに合格。公開2,205 HTML・サイトマップ1,981 URL、SEO・47県バス・支援ラベルを確認。全国原文検査は神戸ICOCA終了注記1件を報告。ローカルOrcaブラウザーで対象10ページ×320・390pxの横はみ出し0。比較帯の隣接116項目は各リンク先の自地域欄と一致。四万十町で75歳以上を、土佐市で70〜74歳を選択すると、該当するバス欄は「条件を確認」と表示された。対象外ページの生成差分は戻した。

出典35件のHTTP取得結果とSHA-256は `source-manifest.json` に記録。旧大月町県警PDFは404だったため現行一覧に差し替えた。

## マージ前の全文・画像資料の再確認（2026年12月14日）

[県の手引き](https://www.pref.kochi.lg.jp/doc/2020040700294/file_contents/file_2025724411730_1.pdf)全68ページをテキスト抽出して通読し、各市町村の事例と一覧の金額・年齢・交通手段・予約条件を既存出典と照合した。作成時点は令和7年4月（一覧は同年3月31日）であり、それだけで令和8年12月の受付・運行・条件の継続を確定しない。

- 大豊町：県手引きPDF33・56ページは乗合タクシーの料金と通院タクシーの利用者負担500円を区別している。町の乗合案内には「助成金（500円）」という表現があり、[町の要綱](https://en3-jg.d1-law.com/otoyo/d1w_reiki/H422902600001/H422902600001_j.html)第6条は料金から利用者負担500円を除いた額を町が助成すると定めるため、固定500円助成の表示を訂正した。乗合との併用時の精算は未確定とし [Issue #429](https://github.com/jimotokurabe/site/issues/429) に記録。
- 四万十市：県手引きPDF27ページは八束線を月・木運行としているが、[市の令和8年4月案内](https://www.city.shimanto.lg.jp/uploaded/attachment/14746.pdf)は月〜土運行で、公開解説は市の一覧で確認できる「八束線は登録不要」のみを記載する。旧運行日や予約時間を現行として掲載していない。
- 四万十市の[後川4ページ](https://www.city.shimanto.lg.jp/uploaded/attachment/1902.pdf)（平成31年発行）と[富山・蕨岡4ページ](https://www.city.shimanto.lg.jp/uploaded/attachment/1904.pdf)（平成25年発行）は画像を全ページ目視。どちらも登録・予約、エリア別料金、小人・障害者等の割引を記載し、高齢者一律割引の記載はない。[西土佐2ページ](https://www.city.shimanto.lg.jp/uploaded/attachment/9408.pdf)（平成30年）と[登録票2ページ](https://www.city.shimanto.lg.jp/uploaded/attachment/1906.pdf)はテキストを確認。古い案内の現行条件は未確定のままとし、画像が読めなかったという従来注記を訂正した。
- 土佐町：県手引きPDF35・56ページの通院助成は、町の令和6年改正要綱の75歳以上等・利用者負担500円・年48枚と整合。現在の受付・事業者と、バス助成の居住条件は引き続き保留。
- 土佐清水市：県手引きPDF25・59ページは返納者のおでかけ号半額と返納者向け券を記載。ただし県警一覧と市案内の年齢・住所条件の差は解消せず、[Issue #427](https://github.com/jimotokurabe/site/issues/427) のまま。PDF26ページの図版は予約センターの番号を示すが、市案内は区間別の番号を示すため、現在の予約先を保留し [Issue #430](https://github.com/jimotokurabe/site/issues/430) に記録。公開文から区間別の予約先という断定を外した。
- 大月町、佐川町、四万十町、宿毛市、須崎市、土佐市の該当欄も確認。県資料が古い時点の運行・交付内容を示す箇所は、市町の新しい原文を優先し、資料間の差と未確定条件は既存の保留を維持した。

## 全文確認後の再検証

修正後に市町村ページと高知県の関連出力を再生成し、対象外の生成差分を戻した。Python 113件、全国比較・家族メモ・計測DOM、3問チェック、移動費・お出かけ計画テストは合格。公開構成・SEO・47県バス・支援ラベルも合格。全国原文検査は基点と同じ神戸市ICOCA受付終了注記1件を報告した。修正した大豊町・四万十市・土佐清水市は320・390pxで横はみ出しなし、比較帯48項目はリンク先と一致し、既存IDの欠落はない。最初の全体ビルド1回に追加で全体ビルドは行っていない。
