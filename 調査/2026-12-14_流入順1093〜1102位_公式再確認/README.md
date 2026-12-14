# 流入順1093〜1102位の公式再確認（2026年12月14日）

基点 main `6dd7ab23`。電話照会はしていない。未確認は制度が存在しないことを意味しない。公式資料の記載がない項目は従来の要確認を維持した。

|順位・自治体|結論・保留|
|---|---|
|1093 芸西村|[村のおでかけバス案内](https://www.vill.geisei.kochi.jp/pages/m000780.php)で65歳以上の村民の無料利用と提示・申請を確認し解説。返納独自特典は村の[福祉案内](https://www.vill.geisei.kochi.jp/pages/m000160.php)では確認できず保留。|
|1094 日高村|[村の送迎案内](https://www.vill.hidaka.kochi.jp/kurashi/child_category_free_page.cgi?SITE_ID=1&CATEGORY_ID=3&CATEGORY_ID2=8&CATEGORY_ID3=2&CATEGORY_ID4=5&FREE_PAGE_ID=358)で予約方法を解説。返納独自特典と高齢者向けバス・タクシー助成は確認できず保留。|
|1095 北川村|[村の運賃表](https://www.kitagawamura.jp/download/?t=LD&id=932&fid=4516)で村内在住の後期高齢者医療被保険者の現金半額と確認方法を照合、更新・解説。提示書類と端数処理、独自返納特典とタクシー助成は保留。|
|1096 黒潮町|[くじらん案内](https://www.town.kuroshio.lg.jp/img/files/pv/sosiki/2025/11/kujiran_flyer20251101.pdf)で登録と予約を解説。[返納支援要綱](https://www.town.kuroshio.lg.jp/reiki_int/reiki_honbun/r256RG00001040.html)は証明書等の手数料補助。追加の高齢者バス・タクシー助成は確認できず保留。|
|1097 三原村|[村バス時刻表](https://www.vill.mihara.kochi.jp/life/list.php?hdnCat=&hdnJPN=%E6%97%A5%E6%9C%AC%E8%AA%9E&hdnKeyword=%E4%B8%89%E5%8E%9F%E6%9D%91%E3%83%90%E3%82%B9&hdnSKBN=&hdnZoku=&txtKeyword=)の時刻表と待機場所を解説。追加の高齢者バス助成は確認できず保留。|
|1098 本山町|[町案内](https://www.town.motoyama.kochi.jp/soshikikarasagasu/seisakukikakuka/1_1/2532.html)の65歳以上、2025年4月以降の全免許返納と1年間の減免・申請先を解説。通院利用券の現行条件は県の2025年資料のみのため保留。|
|1099 奈半利町|[外出支援案内](https://www.town.nahari.kochi.jp/life/dtl.php?hdnKey=1367)で行き先と自己負担の納付を解説。独自返納特典とバス助成は確認できず保留。|
|1100 中土佐町|[令和8年度事業概要](https://www.town.nakatosa.lg.jp/download/?fid=16102&id=1672&t=LD)で65歳以上等のバスパス交付を確認し出典と注意書きを更新。[公共交通案内](https://www.town.nakatosa.lg.jp/life/detail.php?hdnKey=1248)の時刻表を解説。要綱は取得不能で、無料対象区間・現行本人確認書類は保留。|
|1101 南国市|[市案内](https://www.city.nankoku.lg.jp/life/life_dtl.php?hdnKey=7517)でNACOバス・予約型乗合タクシーの返納者と同伴者1名の半額と証明書を解説。区間別最新運賃は保留。|
|1102 大川村|[村の移住支援案内](https://www.vill.okawa.kochi.jp/life/dtl.php?hdnKey=1404)で条件付きの無料通院支援バスと登録・予約を解説。県の2025年資料の70歳以上向け96回分助成について現行条件と期間は確認できず保留。返納特典とタクシー助成も保留。|

10自治体すべてに出典付き解説を追加したため、今回追加できなかった自治体に対するnoindex提案は該当なし。noindex一覧は変更していない。無作為抽出 `random.Random(10931102).sample` で日高村・奈半利町・中土佐町を選び、予約、行き先と納付、時刻表の各文を公式本文と再照合した。

## 検証

全体ビルド1回完了。Python 113件、全国比較・家族メモ・計測DOM、3問チェック、移動費・お出かけ計画テストに合格。公開構成2,205 HTML・サイトマップ1,981 URL、SEO・47県バス・支援ラベルに合格。Orcaローカルブラウザーで10ページ×320・390pxの横はみ出し0。北川村の3問チェックで75歳以上を選ぶと、加入資格によるバス欄は「条件を確認」と表示された。対象10ページの比較帯112項目はリンク先の自地域欄と一致し、既存IDの欠落は0。対象外ページの生成差分は戻した。

全国原文検査は基点と同じ神戸ICOCA終了注記1件を報告した。
