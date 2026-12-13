# 流入順1003〜1012位の確認（2026年12月13日）

基点 main 213705fb。制度の不存在と、公式資料から確認できないことを区別する。電話照会は行っていない。

|順位・自治体|結論・残る確認|出典|
|---|---|---|
|1003 鉾田市|市外限定タクシーの範囲と登録方法を解説。市独自返納特典と高齢者限定バス助成は未確認。|[市外限定タクシー](https://www.city.hokota.lg.jp/page/page006535.html)／[返納案内](https://www.city.hokota.lg.jp/page/page005100.html)|
|1004 潮来市|市の令和8年4月広報で返納者向け乗車券を確認。旧案内は2路線、広報は神宮あやめ白帆ラインを記載し、他路線の利用可否・74歳特例・居住要件は保留（[Issue #408](https://github.com/jimotokurabe/site/issues/408)）。解説追加なし。noindex候補としてページ全体を再評価。|[広報いたこ10ページ](https://www.city.itako.lg.jp/data/doc/1775443289_doc_344_0.pdf)／[旧案内](https://www.city.itako.lg.jp/page/page005506.html)|
|1005 かすみがうら市|返納支援の乗合タクシー券と申請条件を解説。高齢者向け独自バス助成の有無は未確認。|[市の返納支援](https://www.city.kasumigaura.lg.jp/page/page002496.html)|
|1006 河内町|2024年広報に70歳以上と65歳以上返納者のパスを確認したが、現行性は保留。返納案内は取得時に認証画面となった。解説追加なし、noindex候補としてページ全体を再評価。|[広報2024年3月](https://www.town.ibaraki-kawachi.lg.jp/data/doc/1709273505_doc_11_0.pdf)|
|1007 美浦村|やまゆりタクシーの区域、登録・予約を解説。高齢者独自のバス助成は未確認。|[村の乗合タクシー](https://www.vill.miho.lg.jp/page/page000155.html)|
|1008 行方市|利用料金表の要介護・要支援認定者は200円、介助者1人は300円と確認し、300円としていた誤記を訂正、利用方法を解説。登録書類の詳細と年齢のみの助成は保留。|[市の乗合タクシー](https://www.city.namegata.ibaraki.jp/seikatsu/koukyokoutsu/page012819.html)／[施行規則](https://www.city.namegata.ibaraki.jp/gyousei/reiki/reiki_int/reiki_honbun/r228RG00000851.html)|
|1009 大洗町|2026年10月の循環バス再編後の返納支援の交付内容と既存券の使用先を保留し注意を追加。[Issue #407](https://github.com/jimotokurabe/site/issues/407)。解説追加なし、noindex候補としてページ全体を再評価。|[返納支援](https://www.town.oarai.lg.jp/cat1/koutsuu/mennkyohannnou/28029/)／[循環バス](https://www.town.oarai.lg.jp/cat1/koutsuu/junnkannbasu/13549/)|
|1010 境町|自動運転バス休止中の代替運行と無料利用を解説。高齢者限定のバス助成と町独自の返納特典は未確認。|[町の自動運転バス](https://www.town.ibaraki-sakai.lg.jp/page/page002440.html)|
|1011 城里町|返納支援のICカード・券の選択肢を確認したが2019年更新で現行性を保留。旧タクシー料金URLは取得不能。解説追加なし、noindex候補としてページ全体を再評価。|[返納支援](https://www.town.shirosato.lg.jp/kurashi/jyukyo-koutsu-machidukuri/page002229.html)／[ふれあいタクシー](https://www.town.shirosato.lg.jp/kurashi/jyukyo-koutsu-machidukuri/koukyoukoutsu/demand-koutsu/page003347.html)|
|1012 利根町|1回限りの選択制と申請期限を公式案内・要綱で確認し、バスデータと解説を更新。|[町の案内](https://www.town.tone.ibaraki.jp/kurashi/shoubou-koutsuu-bouhan/annzenn/page002895.html)／[要綱](https://www.town.tone.ibaraki.jp/gyousei/reiki_int/reiki_honbun/e086RG00000808.html)|

noindexは提案のみで変更していない。解説6件から `random.Random(10031012).sample` で境町・美浦村・鉾田市を選択し原文に再照合。美浦村は検索エンジンが抽出した村公式本文と村の資料で区域・登録・予約・回数券を再照合した。直接取得は不安定だった。

## 検証

全体ビルドは初回に新着分類の入力誤りで失敗し、修正後に成功。失敗時の中間HTMLにより既存ID欠落を検出したため、基点HTMLを復元し、潮来市への注意追記を含めて再ビルドした（成功2回）。最終生成物の変更HTMLで既存ID欠落は0。

公開構成は47都道府県・1741自治体・2205 HTML・214転送・サイトマップ1981件で指摘0。SEO・47県バス・Python 112件、全国比較・家族メモ・計測DOM、3問チェック規則に合格。全国原文検査は既知の神戸ICOCA終了注記1件。

対象10ページの比較帯40列の4項目をリンク先自ページと照合し相違0。ローカルOrcaブラウザーで10ページ×320px・390pxの横はみ出し0。noindex一覧の変更はない。
