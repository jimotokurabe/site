# 公式情報が見つからない市町村ページを検索対象から外す

2026年12月5日（オーナーの決定）。対象は、2026年12月3日の再確認（PR #343、[`調査/2026-12-03_独自本文300字未満33件_解説拡充`](../2026-12-03_独自本文300字未満33件_解説拡充/README.md)）で、解説文を書けなかった15自治体。

## 結果

- 検索対象から外した（noindex, follow を入れ、サイトマップからも外す）：10自治体。一覧は [`data/noindex-municipal-pages.json`](../../data/noindex-municipal-pages.json) の `entries`。理由と確認した資料は各エントリに書いた。
- 解除（対象から外した）：5自治体。12月3日以降の回で解説文が入ったため。ページは検索に出る。

| 自治体 | ページ | 判断 |
|---|---|---|
| 田舎館村（青森県） | `aomori-menkyo-henno/inakadate.html` | 対象外 |
| 初山別村（北海道） | `hokkaido-menkyo-henno/shosanbetsu.html` | 対象外 |
| 丹波山村（山梨県） | `yamanashi-menkyo-henno/tabayama.html` | 対象外 |
| 西興部村（北海道） | `hokkaido-menkyo-henno/nishiokoppe.html` | 対象外 |
| 伊平屋村（沖縄県） | `okinawa-menkyo-henno/iheya.html` | 対象外 |
| 泉崎村（福島県） | `fukushima-menkyo-henno/izumizaki.html` | 対象外 |
| 勝央町（岡山県） | `okayama-menkyo-henno/shoo.html` | 対象外 |
| 浦添市（沖縄県） | `okinawa-menkyo-henno/urasoe.html` | 対象外 |
| 知夫村（島根県） | `shimane-menkyo-henno/chibu.html` | 対象外 |
| 金武町（沖縄県） | `okinawa-menkyo-henno/kin.html` | 対象外。理由は重複回避（既存の補足に同じ内容あり）。オーナーの決定の一覧に含まれるため対象にした |
| 赤井川村（北海道） | `hokkaido-menkyo-henno/akaigawa.html` | 解除（解説文あり：2026年12月5日確認） |
| 深浦町（青森県） | `aomori-menkyo-henno/fukaura.html` | 解除（解説文あり：2026年12月3日確認） |
| 大任町（福岡県） | `fukuoka-menkyo-henno/oto.html` | 解除（解説文あり：2026年12月4日確認） |
| 新郷村（青森県） | `aomori-menkyo-henno/shingo.html` | 解除（解説文あり：2026年12月3日確認） |
| 厚沢部町（北海道） | `hokkaido-menkyo-henno/assabu.html` | 解除（解説文あり：2026年12月5日確認） |

## 戻し方

公式情報が見つかって解説文を書けたら、`data/noindex-municipal-pages.json` の `entries` からそのページを消し、`python3 tools/build.py` を実行する。ページは検索に出る状態に戻り、サイトマップにも入る。

## 確認

- 対象の判断と確認資料は、[`判断と出典.tsv`](../2026-12-03_独自本文300字未満33件_解説拡充/判断と出典.tsv) の該当行に残っている。
- ページ本文とリンクは変えていない。`noindex, follow` の指示だけを入れた。
