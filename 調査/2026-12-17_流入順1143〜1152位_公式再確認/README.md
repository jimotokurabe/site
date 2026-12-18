# 流入順1143〜1152位の公式再確認（2026年12月17日）

基点 origin/main `8ff02634`。open PR を確認し、この10自治体の再調査に重複する作業は見当たらなかった。電話照会は行っていない。未確認は制度がないことを意味しない。

| 順位・自治体 | 解説・既存制度の照合と保留 |
|---|---|
| 1143 大津町 | [乗合タクシー](https://www.town.ozu.kumamoto.jp/page/1196.html)の利用区域を解説。[返納支援](https://www.town.ozu.kumamoto.jp/page/13888.html)と[外出支援](https://www.town.ozu.kumamoto.jp/page/1352.html)を読んだ。乗合タクシーは2026年4月から町内全域へ拡大した一方、外出支援の券枚数は対象地区内・外で分かれており、地区の扱いは町へ確認する。 |
| 1144 苓北町 | [在宅高齢者等移送サービス](https://reihoku-kumamoto.jp/kiji0032110/index.html)の対象条件を解説。県資料との券枚数・条件の違いと受付状況は引き続き町への確認が必要。 |
| 1145 相良村 | [コミュニティバス](https://www.vill.sagara.lg.jp/q/aview/210/3179.html)の2026年12月25日までの実証を解説。終了後は未確認。[高齢者支援](https://www.vill.sagara.lg.jp/q/aview/264/1520.html)と[福祉タクシー要綱](https://www.vill.sagara.lg.jp/reiki/reiki_honbun/q479RG00000260.html)を読み、高齢者一般向けタクシー助成の有無は保留。 |
| 1146 高森町 | [乗合タクシー](https://www.town.kumamoto-takamori.lg.jp/page/1309.html)の予約を解説。[シニアカー貸出](https://www.town.kumamoto-takamori.lg.jp/page/2130.html)は条件を照合したが貸出状況は町へ確認。 |
| 1147 玉名市 | [乗合タクシー](https://www.city.tamana.lg.jp/q/aview/372/28193.html)の登録・乗継を解説。[返納支援](https://www.city.tamana.lg.jp/q/aview/355/16380.html)は2020年の案内で現在の受付は保留。 |
| 1148 多良木町 | [えびすふれあい号](https://www.town.taragi.lg.jp/gyousei/soshiki/kikakukanko/noriaitaxi/index.html)の予約を解説。[令和8年5月広報9ページ](https://www.town.taragi.lg.jp/material/files/group/3/202605.pdf#page=9)に基づき、返納支援を無料券30枚または商品券3,000円の選択制に修正。旧県PDFは404。[県の現行一覧（2026年11月16日現在）](https://www.pref.kumamoto.jp/uploaded/attachment/322729.pdf#page=10)は無料券24回分と経歴証明書取得者への商品券1,000円分と記載し、[町の要綱](https://en3-jg.d1-law.com/taragi/d1w_reiki/H431902500012/H431902500012_j.html)（2026年9月30日現在、2026年4月改正施行）及び広報と食い違う。現在の内容・受付は町へ確認。 |
| 1149 産山村 | [阿蘇市の乗合タクシー](https://www.city.aso.kumamoto.jp/citizens/transportation_security/shared_taxi-2/)で田尻地域〜宮地間には割引が適用されないことを解説。[外出支援](https://www.ubuyama-v.jp/kenko_fukushi/kaigo_fukushi/kaigoservice/461.html)は専用車両であり、詳細な対象条件は村へ確認。 |
| 1150 宇城市 | [乗合タクシー](https://www.city.uki.kumamoto.jp/kurashi/sumai/kokyokotsu/2013022)の予約と地区を解説。[返納後支援](https://www.city.uki.kumamoto.jp/kurashi/sumai/kokyokotsu/2022703)は市内在住等の条件を照合したが、2024年案内のため現在の受付は保留。 |
| 1151 宇土市 | [公共交通の割引](https://www.city.uto.lg.jp/article/view/1038/329.html)に基づき、返納者割引乗車証の発行を解説。住所条件などは市に確認する。 |
| 1152 山江村 | [まるおか号](https://www.vill.yamae.lg.jp/kankou/kiji0031262/index.html)の予約を解説。[外出支援](https://www.vill.yamae.lg.jp/kiji003141/index.html)は古い案内で、現在の対象・負担・運行は保留。 |

10自治体の既存情報には、公式資料が古い・見つからない・資料間で条件が異なる項目が残るため、各データの未確認注記を維持した。大津町の乗合タクシー拡大後の券枚数、多良木町の現在の受付などは担当窓口で確認する。

検証では `check_publication.py` と `validate_bus.py` が成功。`check_national_records.py` は神戸市バス欄の終了済みICOCAキャンペーン注記の表示欠落で失敗し、origin/main の別作業場所でも同じ項目が同じ理由で失敗することを確認した。対象10ページの解説文と出典URLの出力も照合した。
