# 流入順1053〜1062位（2026年12月13日）

基点 main `ede27826`。電話照会は行っていない。未確認は制度不存在を意味しない。

|順位・自治体|結論・保留|
|---|---|
|1053 直島町|町の高齢者案内と無料券要綱で、75歳以上と配布場所を照合し解説追加。券の枚数・期限と返納割引の詳細は保留。[町案内](https://www.town.naoshima.lg.jp/oshirase/care/koreisya.html) [要綱](https://www.town.naoshima.lg.jp/reiki_int/reiki_honbun/o124RG00000252.html?id=j3)|
|1054 坂出市|市案内の対象路線と継続受取窓口を解説。プリペイドの現在の券面期限は保留。[市案内](https://www.city.sakaide.lg.jp/soshiki/kikikanrika/menkyohenno.html)|
|1055 小豆島町|額面と申請期限は町案内・要綱で異なり保留、[Issue #418](https://github.com/jimotokurabe/site/issues/418)。現行条件が不明のため解説追加を保留。noindex候補として再検討を提案し、一覧は変更しない。[町案内](https://www.town.shodoshima.lg.jp/gyousei/kakuka/kikakuzaisei/1/koreisha_menkyo/354.html) [要綱](https://www.town.shodoshima.lg.jp/material/files/group/1/hennou-youkou.pdf)|
|1056 土庄町|令和8年改正要綱で共通回数券・IruCaの組合せを制度欄に反映し、解説を追加。対象便・必要書類名の詳細は窓口確認。[町案内](https://www.town.tonosho.kagawa.jp/gyosei/soshiki/kikaku/1/1927.html) [要綱](https://www.town.tonosho.kagawa.jp/section/reiki_int/reiki_honbun/o116RG00001110.html)|
|1057 奄美市|公式一覧で応援券の対象年齢と使い道を解説。居住条件・利用枚数・差額と申請方法は保留。[市一覧](https://www.city.amami.lg.jp/korei/machi/fukushi/koresha/sedo.html)|
|1058 知名町|高齢者福祉案内に返納特典の記載を確認できず、敬老バス資格証の現在の交付条件も保留。解説は追加せず、noindex候補として再検討を提案し、一覧は変更しない。[町案内](https://www.town.china.lg.jp/soshiki/1007/6/760.html)|
|1059 東串良町|公式案内でNORUGAの登録・予約・支払いを解説。高齢者限定のバス助成・タクシー券は未確認。[町案内](https://www.higashikushira.com/docs/2026090400016/)|
|1060 日置市|市のひお吉号案内で登録・予約を解説。高齢者限定バス助成は未確認。[市案内](https://www.city.hioki.kagoshima.jp/teiju/kurashi/tetsuzuki/kokyokotsu/hiokichigo.html)|
|1061 伊仙町|公共ライドシェアの期間限定実証と予約を解説。返納特典とバス助成は未確認、2027年1月31日以降の運行は未確定、[Issue #419](https://github.com/jimotokurabe/site/issues/419)。[町案内](https://www.town.isen.kagoshima.jp/mirai/bus/bus4.html)|
|1062 出水市|市案内と要綱でぐるっと乗車券と乗継券の利用範囲を照合し解説。窓口と必要書類の詳細は保留。[市案内](https://www.city.kagoshima-izumi.lg.jp/page/page_00707.html) [要綱](https://www.city.kagoshima-izumi.lg.jp/reiki_int/reiki_honbun/r334RG00001359.html)|

解説追加8件、保留2件。抽出 `random.Random(10531062).sample`（追加8件より3件）は直島町・日置市・坂出市。配布場所、予約可能期間、路線と継続窓口をそれぞれ町市の公式本文と再照合した。

## 検証

全体ビルド1回は終了コード0。Python 113件、全国比較・家族メモ・計測の実DOMと3問チェックに合格。公開構成は2,205 HTML、サイトマップ1,981 URLで問題なし。全国原文検査は既知の神戸市ICOCA終了注記1件のみ。対象10ページの比較帯124項目はリンク先の自地域欄と相違0、既存ID欠落0。土庄町バス欄の3問チェックは条件を絞り込まない。Orcaローカルブラウザーで対象10ページ×320・390pxの横はみ出し0。対象外の生成差分は戻した。
