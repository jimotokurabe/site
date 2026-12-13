# 流入順1033〜1042位（2026年12月13日）

基点 main `f97cd2c16f8d612c3bb7e160dd169ec1d8093864`。公式公開資料の確認であり、電話照会はしていない。制度の不存在は推定しない。

|順位・自治体|結論と保留|
|---|---|
|1033 金ケ崎町|田園バス案内に返納者用助成券を確認し未発見表示を修正。交通計画には5,000円の記載があるが、現在の交付条件・金額は窓口確認として保留。町のタクシー券の対象と期限を解説。|
|1034 軽米町|町民バス運賃とコミュニティバスのポイントを解説。返納助成の75歳判定時点は町の案内と2025年のお知らせが異なるため要確認に訂正、[Issue #414](https://github.com/jimotokurabe/site/issues/414)。高齢者独自バス助成は保留。|
|1035 北上市|令和8年度助成券の種類と期限を解説。差額・釣銭や途中転入の取扱いは保留。|
|1036 久慈市|返納年度の年齢条件と1回限りの券・ICカード選択を解説。現行受付と有効期限は窓口確認として保留。|
|1037 九戸村|循環バス無料券の対象と使い方を解説。返納支援の村要綱にICカード、県警一覧にバスカードとあり、現行媒体と利用範囲は保留、[Issue #414](https://github.com/jimotokurabe/site/issues/414)。年齢独自タクシー助成は保留。|
|1038 葛巻町|令和8年度タクシー券の使用条件と交付枚数を解説。75歳と生年月日の基準が公式本文内で一致しないため対象を保留、[Issue #414](https://github.com/jimotokurabe/site/issues/414)。高齢者独自バス助成は保留。|
|1039 二戸市|既存の市コミュニティバス解説を維持。市の外出支援は一般交通の利用が困難な人向けで、詳しい利用条件や年齢のみのタクシー助成は保留。独自返納支援は計画だけでは実施確定できず保留。|
|1040 西和賀町|町民バスの町内と町外の運賃を解説。独自返納特典は保留。|
|1041 野田村|既存の無料村営バス解説を維持。通院支援バスは病院受診に限定、福祉タクシーは障害等の条件付き。独自返納特典と年齢のみのタクシー助成は保留。|
|1042 大船渡市|令和8年度タクシーチケットの条件と使い方を解説。独自返納特典と高齢者独自バス助成は保留。|

解説の新規保留は0件。二戸市・野田村には既存解説があり、noindex一覧への追加提案は今回なし。noindex一覧は変更していない。

主な出典： [金ケ崎町田園バス](https://www.town.kanegasaki.iwate.jp/docs/2017072100611/)、[交通計画](https://www.town.kanegasaki.iwate.jp/articles/2026120700017/file_contents/koutsukeikakuR2-R9.pdf)、[軽米町バス](https://www.town.karumai.iwate.jp/article/kurashitetsuduki/traffic/bustraffic/entry-basename.html)、[北上市助成券](https://www.city.kitakami.iwate.jp/life/soshikikarasagasu/toshisaiseisuishin/koutsuuseisaku/1_1/23369.html)、[久慈市](https://www.city.kuji.lg.jp/soshiki/seikatsukankyo/1/6/1/1767.html)、[九戸村無料券](https://www.vill.kunohe.iwate.jp/docs/1681.html)、[九戸村要綱](https://www.vill.kunohe.iwate.jp/reiki_int/reiki_honbun/c157RG00000656.html)、[葛巻町](https://www.town.kuzumaki.lg.jp/docs/2015111000359/)、[二戸市](https://www.city.ninohe.lg.jp/Info/946)、[西和賀町](https://www.town.nishiwaga.lg.jp/benrinaservice/bus_jrjikokuhyo/3382.html)、[野田村](https://www.vill.noda.iwate.jp/soshiki/miraizukurisuishinka/miraizukurisuishinhan/doro_kotsu/642.html)、[大船渡市](https://www.city.ofunato.iwate.jp/archive/contents-34760)。

無作為抽出 `random.Random(10331042).sample` は九戸村・金ケ崎町・二戸市。無料券の対象と使い方、タクシー券の対象と期限、二戸市の路線区間の利用条件を各公式本文と照合。

## 検証

全体ビルド成功。初回はバスの状態値、次は出典更新日の形式で検証に失敗し、修正して再生成した。全国の公開構成・SEOは2,205 HTML・1,981サイトマップURLで問題なし、Python 113件、全国比較・家族メモ・計測DOMと3問チェックはいずれも合格。全国原文検査は既知の神戸市ICOCA終了注記1件のみ。10ページの比較帯156項目はリンク先と相違0、変更HTMLの既存ID欠落0。3問チェックは軽米町の返納条件・葛巻町のタクシー条件・金ケ崎町のバス条件を絞り込まず「条件を確認」とし、西和賀町バスは75歳を設定。Orcaローカルブラウザーで10ページ×320・390pxの横はみ出し0。隣接する奥州市の比較帯は金ケ崎町の変更に合わせて更新し、その他の対象外HTMLは戻した。
