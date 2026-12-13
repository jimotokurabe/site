# 流入順1073〜1082位の公式再確認（2026年12月13日）

基点 main `bd720378c8ed333a87eea1b409cd0f0718ebf673`。電話照会はしていない。未確認は制度不存在を意味しない。

|順位・自治体|結論・保留|
|---|---|
|1073 さつま町|乗合タクシーの予約を解説。返納者への無料回数券は[認知症ケアパス](https://www.satsuma-net.jp/material/files/group/8/keapasu061226.pdf)に記載があるが、現行の交付条件は再確認できず保留。[乗合タクシー](https://www.satsuma-net.jp/soshiki/yakuba/1003/3/kotsu_access/1354.html)|
|1074 瀬戸内町|80歳以上の無料乗車・乗船資格者証の申請を解説。資格証の利用期間・提示方法は本文に記載がなく保留。[町案内](https://www.town.setouchi.lg.jp/fukushi/koureisyamuryoujousya.html)|
|1075 志布志市|返納支援の申請手続を解説。市の公共交通と返納支援の案内では高齢者バス助成を確認できず保留。[返納支援](https://www.city.shibushi.lg.jp/soshiki/2/1949.html) [公共交通](https://www.city.shibushi.lg.jp/soshiki/1/23759.html)|
|1076 龍郷町|無料バスの対象と申請書類を確認し解説。町外区間や乗車証の提示方法は記載がなく保留。[町案内](https://www.town.tatsugo.lg.jp/hokenfukushi/kurashi/kenko/muryo-bus.html)|
|1077 徳之島町|町の無料利用案内と既存掲載を照合。案内は2014年更新で現在の受付・対象便を確定できず保留。解説追加を保留し、noindex候補として再検討を提案。[町案内](https://www.tokunoshima-town.org/kaigofukushika/kurashi/fukushi/140601bus-free.html)|
|1078 十島村|高齢者特別乗船券の対象を解説。村の高齢者福祉案内では高齢者向けバス助成を確認できず保留。[村案内](https://www.tokara.jp/health/kourei/)|
|1079 和泊町|敬老バスの資格者証の写真とデマンドバスの予約を解説。受付条件など未記載の事項は保留。[町案内](https://www.town.wadomari.lg.jp/hukusi/kurashi/kenko/fukushi/koresha/fukushi.html) [運行者](https://okinoerabubus.org/demand/)|
|1080 大和村|村民パスポート・きびきび号の案内を再確認し、巡回バスの運行と乗車方法を解説。証明方法や返納者割引の詳細は保留。[パスポート](https://www.vill.yamato.lg.jp/kikaku/sonse/yamatoson/teikiken.html) [きびきび号](https://www.vill.yamato.lg.jp/kikaku/kurashi/yamatobasu/kibikibigo.html)|
|1081 与論町|町案内と利用案内のバス運賃・券枚数が食い違うため現行額を保留し [Issue #422](https://github.com/jimotokurabe/site/issues/422) に記録。解説追加を保留し、noindex候補として再検討を提案。[町案内](https://www.yoron.jp/kiji0032086/index.html) [利用案内](https://www.yoron.jp/kiji0032086/3_2086_2102_up_terxxawy.pdf)|
|1082 湧水町|タクシー利用券の対象区間・利用枚数・期限を解説。高齢者専用バス助成は確認できず保留。[町案内](https://www.town.yusui.kagoshima.jp/site/kanko/5944.html)|

noindex一覧は変更しない。無作為抽出 `random.Random(10731082).sample` による志布志市・龍郷町・大和村の解説はそれぞれ、申請期限と書類、役場撮影と返納書類、運行曜日と乗車合図を公式本文と再照合。

## 検証

全体ビルド1回は終了コード0。Python 113件、全国比較・家族メモ・計測のDOM、3問チェック、移動費・お出かけ計画に合格。公開構成は2,205 HTML・サイトマップ1,981 URL、47県バスと支援ラベル検査に合格。全国原文検査は既知の神戸ICOCA終了注記1件。対象10ページの比較帯92項目はリンク先の自地域欄と相違0、既存ID欠落0。龍郷町で65〜69歳・返納済み・介護認定なしを選択し、掲載されている返納・バス両欄が「条件を確認」と表示。Orcaローカルブラウザーで10ページ×320・390pxの横はみ出し0。対象外の生成差分は戻した。初回のPythonテストは全体生成中に並行実行して失敗したため、生成完了後に再実行した。
