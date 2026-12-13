# 流入順1023〜1032位の確認（2026年12月13日）

基点 main `fa4bfc6d`。制度の不存在は推定しない。電話照会なし。

|順位・自治体|結論・残る確認|
|---|---|
|1023 珠洲市|市のリーフレットに70歳以上で全免許返納した人への2万円分のタクシー券を確認、解説を追加。年齢のみで使えるタクシー助成の有無は保留。|
|1024 輪島市|市案内の返納後3か月以内の申請、バス券・タクシー券計2万円分を解説。高齢者独自タクシー助成は保留。|
|1025 普代村|村営バスは全線無料。福祉タクシー券は村の一覧と2025年ガイドで高齢者の対象記載が異なり、条件を保留し掲載文を訂正。[Issue #412](https://github.com/jimotokurabe/site/issues/412)。既存のバス解説は維持。|
|1026 八幡平市|返納後のバス券・タクシー券の選択と申請を解説。利用券の期限や使用可能会社は保留。|
|1027 平泉町|町の新URLで返納助成1万円と条件・申請を解説。既存データの旧URLは取得できず、リンク先の更新は残る。年齢独自のバス・タクシー助成は保留。|
|1028 洋野町|条例の町営バスの70歳以上無料と証明書提示での無料を解説。タクシー独自助成は保留。|
|1029 一戸町|町の返納商品券2万円の対象・申請を解説。高齢者独自バス助成は保留。|
|1030 岩泉町|要綱で65歳以上の町民バス回数券と路線バス補助の手続きの違いを解説。独自返納特典とタクシー助成は保留。|
|1031 岩手町|町案内に70歳以上と年齢制限なしが併記され、[Issue #412](https://github.com/jimotokurabe/site/issues/412)に記録、解説は追加せず。既存情報を含めnoindex候補として再評価を提案。|
|1032 釜石市|運転経歴証明書提示による2種類のバス半額を解説。高齢者独自タクシー助成の有無は保留。|

無作為抽出 `random.Random(10231032).sample` で輪島市・釜石市・平泉町を選び、各公式本文と再照合。noindex一覧は変更していない。

## 主な公式出典

[珠洲市リーフレット](https://www.city.suzu.lg.jp/uploaded/attachment/3539.pdf)、[輪島市](https://www.city.wajima.ishikawa.jp/docs/2014040400049/)、[普代村の助成制度](https://www.vill.fudai.iwate.jp/docs/306.html)、[八幡平市](https://www.city.hachimantai.lg.jp/soshiki/bouan/17879.html)、[平泉町](https://www.town.hiraizumi.iwate.jp/%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E9%81%8B%E8%BB%A2%E5%85%8D%E8%A8%B1%E8%A8%BC%E3%82%92%E8%87%AA%E4%B8%BB%E8%BF%94%E7%B4%8D%E3%81%97%E3%81%9F%E9%AB%98%E9%BD%A2%E3%81%AE%E6%96%B9%E3%81%AB%E5%8A%A9-24077/)、[洋野町条例](https://www.town.hirono.iwate.jp/reiki_int/reiki_honbun/r238RG00000364.html)、[一戸町](https://www.town.ichinohe.iwate.jp/kurashi_tetsuzuki/anzen_anshin/8/5354.html)、[岩泉町要綱](https://www1.g-reiki.net/town.iwaizumi/reiki_honbun/c147RG00000682.html)、[岩手町](https://town.iwate.iwate.jp/town/bosai/return_lisence/)、[釜石市](https://www.city.kamaishi.iwate.jp/docs/2020102600074/)。

## 検証

全体ビルド成功。最初の試行は更新欄の区分値不正で失敗し、修正後に成功。さらに普代村の比較帯を要確認へ直して再生成した。公開構成・SEO、Python 113件、全国比較・家族メモ・計測DOM、3問チェックに合格。全国原文検査は既知の神戸市ICOCA終了注記1件のみ。対象10ページの比較帯112項目はリンク先と相違0、変更HTMLの既存ID欠落0。Orcaローカルブラウザーで10ページ×320・390pxの横はみ出し0、比較帯修正後の4ページも再確認。全体生成による無関係な558 HTMLの差分は基点へ戻した。
