# 流入順1083〜1092位の公式再確認（2026年12月14日）

基点 main `9f68cec321703ecc2b9c94bab0c91a8b9e2a13ba`。電話照会はしていない。未確認は制度が存在しないことを意味しない。

|順位・自治体|結論・保留|
|---|---|
|1083 藤沢市|[市の返納案内](https://www.city.fujisawa.kanagawa.jp/bouhan/koureidriver.html)は県の協賛事業者の特典を案内。市独自の返納給付はこの本文では確認できず保留。解説は追加せず、noindex候補として再検討を提案。|
|1084 秦野市|[市の安全案内](https://www.city.hadano.kanagawa.jp/soshiki/3/1015/2/1/2100.html)では返納制度と相談窓口を確認。市独自返納給付と高齢者バス助成の現行実施は確認できず保留。[購入費助成創設を求める陳情](https://www.city.hadano.kanagawa.jp/gikai/seigan-chinjo/1/16/12258.html)は2025年不採択。解説は追加せず、noindex候補として再検討を提案。|
|1085 箱根町|[町案内](https://www.town.hakone.kanagawa.jp/www/contents/1100000001750/index.html)の65歳以上・生活保護世帯除外、回数券購入額35％・年10冊までを照合し購入手続きを解説。返納独自給付と一般高齢者タクシー助成は今回確認できず保留。|
|1086 開成町|[町の安全案内](https://www.town.kaisei.kanagawa.jp/info/2762)は県の返納後サポートと福祉コミュニティバスへのリンクを案内。町独自返納給付と高齢者向けバス・タクシー助成は確認できず保留。解説は追加せず、noindex候補として再検討を提案。|
|1087 真鶴町|[町の返納支援](https://www.town.manazuru.kanagawa.jp/juyo/4342.html)で65歳以上・有効な免許を2013年4月以降返納した町民、200円券100枚と原則1年の利用期間を照合。指定の交通機関と申請書類を解説。|
|1088 南足柄市|[市の返納案内](https://www.city.minamiashigara.kanagawa.jp/kurashi/bouan/koutu/p04403.html)は県のサポートを案内。市独自返納給付と一般高齢者向けバス・タクシー助成は確認できず保留。解説は追加せず、noindex候補として再検討を提案。|
|1089 三浦市|[市の福祉有償運送案内](https://www.city.miura.kanagawa.jp/material/files/group/34/20260401_08_P27.pdf)の対象・会員登録・料金確認先を解説。市独自返納給付、一般高齢者向けバス・タクシー助成の有無は保留。|
|1090 中井町|[町の返納支援](https://www.town.nakai.kanagawa.jp/mokutekibetsudesagasu/korei_kaigo/1541.html)で全免許返納・町税滞納なし、回数券5,000円分の1回交付を照合し申請書類と提出先を解説。一般高齢者向けタクシー助成は確認できず保留。|
|1091 大磯町|[町の介護タクシー](https://www.town.oiso.kanagawa.jp/soshiki/chomin/hukushi/tanto/koureifukushi/koureisyasien/taxi_jyosei.html)を確認し対象・最大36,000円分と申請方法を新規掲載。町民全員対象ではなく、要介護1〜5と常時車椅子等の条件が必要。[富士見地区限定の別制度](https://www.town.oiso.kanagawa.jp/soshiki/toshikensetsubu/toshi/tanto/koukyoukoutuu/25052.html)は介護タクシー助成との併用不可。一般高齢者向けバス助成・町独自返納給付は保留。|
|1092 湯河原町|[町のゆたぽん号](https://www.town.yugawara.kanagawa.jp/soshiki/17/2015.html)の当日予約と運転経歴証明書提示を解説。[コミュニティバス案内](https://www.town.yugawara.kanagawa.jp/soshiki/17/2004.html)では高齢者専用運賃助成を確認できず保留。|

無作為抽出 `random.Random(10831092).sample` で三浦市・湯河原町・中井町を選び、各解説の利用対象と登録、予約時間と証明書提示、申請書類と提出先をそれぞれ公式本文で再照合した。noindex一覧は変更していない。

## 検証

全体ビルド1回完了。Python 113件、全国比較・家族メモ・計測DOM、3問チェック、移動費・お出かけ計画テストに合格。公開構成2,205 HTML・サイトマップ1,981 URL、SEO・47県バス・支援ラベルに合格。全国原文検査は既知の神戸ICOCA終了注記1件のみ。Orcaローカルブラウザーで10ページ×320・390pxの横はみ出し0。大磯町の3問チェックで65〜69歳・返納済・介護認定なしを選ぶとタクシー欄は「条件を確認」。対象10ページの比較帯104項目はリンク先の自地域欄と一致。

対象10ページの既存ID 506件は欠落0。大磯町を比較対象として表示する平塚市（流入445位）・二宮町の帯は、コーディネーターの許可を得て例外として「掲載なし」から「掲載あり」に変更した。両ページは比較帯以外が基点と一致し、帯は大磯町の自地域欄と一致する。その他の対象外ページの生成差分は戻した。
