"""支援診断を訪問上位10自治体へ広げる「非公開の設計見本」。build.py には組み込まない。

使い方: python3 tools/diagnosis_multi.py   → preview/shindan-design/ に見本HTMLを作る（preview/ は .gitignore 済みで公開されない）
        python3 tools/diagnosis_multi.py --holes → 12通りの入力ごとの件数と、0件・1件になる条件の数を表示

制度名・条件・内容・出典・確認日は、data/*-bus.json・*-taxi.json・*-menkyo-henno.json の記載をそのまま使う。
金額は取り出さない・計算しない。年代・状況の区分（RULES）は、各制度の「対象条件」の文から人が読み取ったもの。
比べる隣町は NEIGHBORS に1件ずつ固定（国土数値情報の隣接関係 data/municipality-neighbors.json の中から選んだ）。
"""
import json
import sys
from html import escape as e
from pathlib import Path
from bs4 import BeautifulSoup
from site_header import apply_site_header

ROOT = Path(__file__).resolve().parent.parent
PATH = 'shindan/kasugai-komaki.html'  # 公開済みの診断URLに統合（計測を分けない）

# (県の英字, 市町の slug, 県名, 比べる隣町の slug)。仙台市〜下関市は GA4 11/23〜12/20 の表示の多い順。
CITIES = [
    ('miyagi', 'sendai', '宮城県', 'natori'),
    ('osaka', 'kaizuka', '大阪府', 'kumatori'),
    ('tottori', 'hokuei', '鳥取県', 'kotoura'),
    ('oita', 'oita', '大分県', 'bungoono'),
    ('okayama', 'tsuyama', '岡山県', 'misaki'),
    ('chiba', 'kashiwa', '千葉県', 'shiroi'),
    ('hyogo', 'itami', '兵庫県', 'amagasaki'),
    ('kanagawa', 'kawasaki', '神奈川県', 'yokohama'),
    ('tokyo', 'itabashi', '東京都', 'nerima'),
    ('yamaguchi', 'shimonoseki', '山口県', 'mine'),
    ('akita', 'kosaka', '秋田県', 'kazuno'),
    ('akita', 'nikaho', '秋田県', 'yurihonjo'),
    ('saitama', 'soka', '埼玉県', 'yashio'),
    ('saitama', 'shiki', '埼玉県', 'fujimi'),
    ('hokkaido', 'nakafurano', '北海道', 'furano'),
    ('fukushima', 'kaneyama', '福島県', 'tadami'),
    ('ishikawa', 'kaga', '石川県', 'komatsu'),
    ('nara', 'yamatotakada', '奈良県', 'kashihara'),
    ('fukushima', 'ono', '福島県', 'tamura'),
    ('miyazaki', 'saito', '宮崎県', 'nishimera'),
]

# 対象条件の文から読み取った区分。min/max=年代（歳）、henno=返納済み（免許を持たない）が条件、
# or_henno=年齢条件を満たすか、返納済みならどの年齢でも対象、extra=入力では判定できず別枠に出す。
RETURN = '運転免許の自主返納に関する支援'  # 返納特典の記録には制度名がないため、この呼び名で出す
# 市区の公式案内を個別に照合した、診断専用の補足。運賃や対象路線は公式で確認する。
SUPPLEMENTS = {
    'kaizuka': [dict(name='大阪府 高齢者運転免許自主返納サポート制度', cond='大阪府在住の65歳以上で、免許を自主返納または失効し、運転経歴証明書などを提示できる方。', body='サポート企業・店舗で特典を受けられます。対象店舗と内容は大阪府の最新一覧で確認してください。', src='大阪府 高齢者運転免許自主返納サポート制度', url='https://www.pref.osaka.lg.jp/o130080/dorokankyo/anzen/koureisyajisyuhennnou.html', checked='2026-12-29', min=65, henno=True)],
    'shimonoseki': [dict(name='サンデン交通 ロングライフパス', cond='65歳以上。対象路線・購入条件は事業者に確認。', body='サンデン交通の対象路線で使える高齢者向け定期券を購入できます。', src='サンデン交通 定期券・ロングライフパス', url='https://www.sandenkotsu.co.jp/bus/service/season_ticket_ic/', checked='2026-12-27', min=65)],
    'kawasaki': [dict(name='個人タクシーの免許返納割引', cond='免許を全部自主返納し、運転経歴証明書を提示する方。実施しない事業者もあるため事前に確認。', body='実施事業者のタクシー運賃が割引されます。', src='全国個人タクシー協会関東支部 割引制度', url='https://kojin-taxi-kanto.jp/waribiki', checked='2026-12-27', henno=True)],
    'itami': [dict(name='阪神バス 運転免許自主返納割引', cond='65歳以上で、兵庫県内の住所が記載された運転経歴証明書を持つ方。対象路線・利用方法は事業者に確認。', body='阪神バスの対象路線の運賃が割引されます。', src='阪神バス お得な割引運賃', url='https://www.hanshin-bus.co.jp/rosen/discount/index.html', checked='2026-12-27', min=65, henno=True)],
    'hokuei': [dict(name='日ノ丸バス 高齢者向け定期券「架け橋」', cond='満70歳以上。対象路線・購入条件は事業者に確認。', body='日ノ丸バスの対象路線で使える高齢者向け定期券を購入できます。', src='日ノ丸自動車 よくある質問', url='https://hinomarubus.co.jp/faq/', checked='2026-12-27', min=70)],
    'sendai': [dict(name='宮城県タクシー協会の運転経歴証明書割引', cond='宮城県内在住の65歳以上で、運転経歴証明書を提示できる方。対象は協会加盟各社。', body='対象タクシーの料金が割引されます。詳細は事業者へ確認してください。', src='宮城県 運転免許自主返納支援施策一覧（2026年9月15日現在）', url='https://www.pref.miyagi.jp/documents/40612/zisyuhennou08915.pdf', checked='2026-12-27', min=65, henno=True),
        dict(name='泉交通・永楽交通 運転免許返納者割引', cond='運転免許証を自主返納し、運転経歴証明書を提示できる方。', body='泉交通・永楽交通のタクシー料金が割引されます。', src='泉交通 お得な情報', url='https://izumi-kotsu.jp/service/otoku.html', checked='2026-12-29', henno=True),
        dict(name='仙台中央タクシー シルバーサービス', cond='満65歳以上で、支払い時に身分証明書を提示できる方。', body='仙台中央タクシーの料金が割引されます。同社の各種ポイントサービスとの併用はできません。', src='仙台中央タクシー シルバーサービス', url='https://www.sendaichuotaxi.co.jp/deals/', checked='2026-12-29', min=65)],
    'itabashi': [dict(name='東京都シルバーパス', cond='満70歳以上の都民。寝たきり等でバスの利用が困難な方を除く。', body='都内の民営バスや都営交通に使えるパスを購入できます。費用や対象交通は公式案内で確認してください。', src='板橋区 シルバーパス', url='https://www.city.itabashi.tokyo.jp/kenko/kourei/josei/1003558.html', checked='2026-12-27', min=70),
        dict(name='国際興業バス 彩京のびのびパス', cond='65歳以上。対象路線・発売期間や購入条件は事業者に確認。', body='板橋区のりんりんGOを含む対象路線の定期券を購入できます。', src='国際興業バス 彩京のびのびパス', url='https://5931bus.com/routebus/pass/detail/saikyo_nobinobi.html', checked='2026-12-27', min=65),
        dict(name='個人タクシーの免許返納割引', cond='免許を全部自主返納し、運転経歴証明書を提示する方。実施しない事業者もあるため事前に確認。', body='実施事業者のタクシー運賃が割引されます。', src='全国個人タクシー協会関東支部 割引制度', url='https://kojin-taxi-kanto.jp/waribiki', checked='2026-12-27', henno=True)],
    'kashiwa': [dict(name='東武バス ラブリーパス', cond='65歳以上。対象路線や購入条件は事業者に確認。', body='東武バスの高齢者向け定期券を購入できます。', src='柏市内のバスの高齢者割引', url='https://www.city.kashiwa.lg.jp/kotsuseisaku/bus-discount.html', checked='2026-12-27', min=65)],
}
RULES = {
    ('sendai', '敬老乗車証（ICカード）'): dict(min=70),
    ('sendai', '敬老乗車証（愛子観光バス・タケヤ交通回数券）'): dict(min=70),
    ('hokuei', '北栄町タクシー利用料助成'): dict(henno=True),
    ('oita', '長寿応援バス乗車証（70歳以上）'): dict(min=70),
    ('oita', '長寿応援バス乗車証（免許なし65～69歳）'): dict(min=65, max=69, henno=True),
    ('oita', RETURN): dict(min=70, henno=True),
    ('tsuyama', 'のるイコつやま（AIを活用した予約型乗合交通）'): dict(min=75, or_henno=True),
    ('kashiwa', 'シルバーチケット・市役所ルート'): dict(min=75, henno=True),
    ('kashiwa', 'シルバーチケット・南部ルート'): dict(min=75, henno=True),
    ('itami', '市バス特別乗車証（無料乗車証）'): dict(min=70),
    ('kawasaki', '高齢者特別乗車証IC登録'): dict(min=70),
    ('kawasaki', '高齢者フリーパス'): dict(min=70),
    ('shimonoseki', 'いきいきシルバー100'): dict(min=70),
    ('kosaka', 'かぶきんパス（65歳以上）'): dict(min=65),
    ('kosaka', '運転免許証自主返納支援事業'): dict(henno=True),
    ('nikaho', 'コミュニティバス無料パス（75歳以上）'): dict(min=75),
    ('nikaho', 'コミュニティバス無料パス（返納者）'): dict(henno=True),
    ('soka', '高年者フリーパス購入補助（東武ラブリーパス65～69歳）'): dict(min=65, max=69),
    ('soka', '高年者フリーパス購入補助（東武ラブリーパス70歳以上）'): dict(min=70),
    ('soka', '高年者フリーパス購入補助（朝日アクティブシニアパス）'): dict(min=70),
    ('soka', '高年者フリーパス購入補助（国際興業彩京のびのびパス）'): dict(min=65),
    ('shiki', '志木市デマンド交通'): dict(min=65),
    ('shiki', RETURN): dict(min=70, henno=True),
    ('nakafurano', 'なかふらの予約型乗合タクシー・なかモビ'): dict(min=65),
    ('nakafurano', RETURN): dict(min=65, henno=True),
    ('kaneyama', 'かねやま乗合タクシー'): dict(min=70),
    ('kaneyama', RETURN): dict(min=65, henno=True),
    ('kaga', 'のりあいタクシー（のりあい号）の70歳以上の割引定期券'): dict(min=70),
    ('kaga', RETURN): dict(min=65, henno=True),
    ('yamatotakada', 'きぼう号カード（高齢者優待乗車）'): dict(min=70),
    ('yamatotakada', RETURN): dict(min=65, henno=True),
    ('ono', '小野町タクシー利用料金助成制度（おの町えがおタクシー）'): dict(min=70, or_henno=True),
    ('ono', RETURN): dict(min=70, henno=True),
    ('saito', '西都市敬老バスカード'): dict(min=65),
    ('saito', '宮交スマート65購入費補助'): dict(min=65),
}
EXPANDED = {'kosaka', 'nikaho', 'soka', 'shiki', 'nakafurano', 'kaneyama', 'kaga', 'yamatotakada', 'ono', 'saito'}

AGES = (('60', '65歳未満'), ('67', '65〜69歳'), ('72', '70〜74歳'), ('80', '75歳以上'))
STATUS = (('done', '返納済み'), ('plan', '返納予定'), ('worry', '運転に不安（返納は未定）'))


def _load(pref, cache={}):
    if pref not in cache:
        r = lambda f: json.loads((ROOT / f'data/{pref}-{f}.json').read_text(encoding='utf-8'))
        cache[pref] = (
            {c['slug']: c for c in r('bus')['cities']},
            r('taxi')['cities'],
            {c['slug']: c for c in r('menkyo-henno')['cities']},
            r('menkyo-henno')['checked'],
        )
    return cache[pref]


def city_record(pref, slug):
    """バス・タクシー・返納特典の3つの記録を、同じ形の行にそろえる。同じ公式ページを指す重複は1件にする。"""
    bus, taxi, henno, hchecked = _load(pref)
    b = bus[slug]
    rows, extra, seen = [], [], set()

    def add(dst, name, cond, body, label, url, checked, confirm=False):
        rule = RULES.get((slug, name), {})
        dst.append(dict(name=name, cond=cond, body=body, src=label, url=url, checked=checked, confirm=confirm, **rule))
        seen.add(url)

    for p in b['programs']:
        s = p['sources'][0]
        add(rows, p['name'], p['eligibility'], p['benefit'], s['label'], s['url'],
            p.get('checked') or s['checked'], p.get('current') == 'needs_confirmation')
    t = taxi.get(slug) or {}
    if t.get('k') == 'yes' and t.get('url') not in seen:
        add(rows, t['name'], t['age'], t['what'], t['src'], t['url'], t.get('checked') or hchecked)
    elif t.get('k') == 'care':
        # 要介護などが条件で、年代・状況の入力では判定できない制度。件数には入れず別枠に出す。
        add(extra, t['name'], t['age'], t['what'], t['src'], t['url'], t.get('checked') or hchecked)
    h = henno[slug]
    if h.get('k') in ('give', 'elder', 'discount') and h['url'] not in seen:
        add(rows, RETURN, h['age'], h['what'], h['src'], h['url'], hchecked)
    return dict(name=b['name'], pref=pref, page=f'{pref}-menkyo-henno/{slug}.html', rows=rows, extra=extra)


def build_data():
    from diagnosis_card import build_data as aichi_data
    data = aichi_data(ROOT)  # 春日井市・小牧市は公開済みの判定のまま
    for slug, other in (('kasugai', 'komaki'), ('komaki', 'kasugai')):
        o = data[slug]
        n = data[other]
        o.update(pref_name='愛知県', neighbor=dict(slug=other, name=n['name'], page=n['page'],
                                                  names=[x['name'] for x in n['rows'] + n['extra']]))
    for pref, slug, pref_name, nb in CITIES:
        c = city_record(pref, slug)
        c['rows'].extend(SUPPLEMENTS.get(slug, []))
        if slug in EXPANDED:
            original = c['rows'] + c['extra']
            c['rows'] = [r for r in original if (slug, r['name']) in RULES
                         and not r.get('confirm') and r.get('url') and r.get('checked')]
            c['extra'] = []
            c['unverified'] = len(c['rows']) < len(original)
        n = city_record(pref, nb)
        c.update(pref_name=pref_name, neighbor=dict(slug=nb, name=n['name'], page=n['page'],
                                                    names=[x['name'] for x in n['rows'] + n['extra']]))
        data[slug] = c
    return data


def count(c, age, st):
    """assets/diagnosis-multi.js の pick() と同じ判定。"""
    n = 0
    for r in c['rows']:
        age_ok = not (r.get('min') and age < r['min']) and not (r.get('max') and age > r['max'])
        if r.get('or_henno'):
            if age_ok or st in ('done', 'plan'):
                n += 1
        elif age_ok and not (r.get('henno') and st == 'worry'):
            n += 1
    return n


def holes(data):
    out = {}
    for slug, c in data.items():
        grid = {(a, s): count(c, int(a), s) for a, _ in AGES for s, _ in STATUS}
        out[slug] = (c['name'], len(c['rows']), len(c['extra']), sum(v == 0 for v in grid.values()), sum(v == 1 for v in grid.values()), grid)
    return out


def _static_list(data):
    out = []
    for c in data.values():
        out.append(f'<h3>{e(c["name"])}（{e(c["pref_name"])}）</h3>')
        for r in c['rows'] + c['extra']:
            out.append(f'<div><h4>{e(r["name"])}</h4><p>条件：{e(r["cond"])}</p><p>内容：{e(r["body"])}</p>'
                       f'<p>出典：<a href="{e(r["url"])}">{e(r["src"])}</a>／確認日 {e(r["checked"])}</p></div>')
        if not (c['rows'] or c['extra']):
            out.append('<p>公式ページで確かめた制度の記録は、いまのところありません（記載なし）。</p>')
    return ''.join(out)


def diagnosis_page(shell, root=None, draft=False):
    data = build_data()
    blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    groups = {}
    for slug, c in data.items():
        groups.setdefault(c['pref_name'], []).append(f'<option value="{slug}">{e(c["name"])}</option>')
    options = ''.join(f'<optgroup label="{e(p)}">{"".join(o)}</optgroup>' for p, o in groups.items())
    main = f'''<nav class="crumbs" aria-label="現在の場所"><a href="../index.html">トップ</a> ／ 受けられる支援の診断</nav>
<header class="dg-hero">
<p class="dg-test">公開テスト中。表示や内容を変えることがあります。</p>
<h1>あなたの市町で、受けられる支援は？</h1>
<p>自治体・年代・状況を選ぶと、公式ページで確かめて記録した制度のうち、当てはまるものを一覧にします。同じ県の隣町の記録とも件数を並べます。対象は、春日井市・小牧市と、訪問の多い市区町です。</p>
</header>
<div class="dg-inputs">
<label>自治体<select id="dg-city">{options}</select></label>
<label>年代<select id="dg-age"><option value="60">65歳未満</option><option value="67">65〜69歳</option><option value="72">70〜74歳</option><option value="80" selected>75歳以上</option></select></label>
<label>状況<select id="dg-st"><option value="done" selected>返納済み</option><option value="plan">返納予定</option><option value="worry">運転に不安（返納は未定）</option></select></label>
</div>
<section class="dg-card" id="dg-card" aria-live="polite" aria-label="診断の結果"><p>結果を読み込んでいます。</p></section>
<noscript><section class="dg-static"><h2>記録している制度の一覧</h2>{_static_list(data)}</section></noscript>
<p class="dg-note">制度名・条件・内容は、公式ページを確かめて記録した本文のままです。金額の計算や、受けられるかどうかの最終判断はしていません。申し込む前に、出典の公式ページで確かめてください。入力した内容は送信も保存もしません。</p>
<p class="dg-note" id="dg-pages"></p>
<script type="application/json" id="dg-data">{blob}</script>'''
    raw = shell(title='市町で受けられる支援を診断｜春日井市・小牧市・仙台市ほか22市区町｜じもとくらべ',
                description='春日井市・小牧市・仙台市・柏市・大分市など22の市区町で、バス・タクシーなどの高齢者向け支援を、年代と状況で絞り込みます。制度名・条件・内容・出典・確認日は公式ページを確かめた記録のまま。受けられるかの最終判断はしません。',
                path=PATH, main=main, draft=draft, base='../')
    soup = BeautifulSoup(raw, 'html.parser')
    soup.body['class'] = ['diagnosis-page']
    mast = soup.select_one('.topbar')
    mast['class'] = ['mast']
    mast.select_one('.sizer')['class'] = ['size']
    for script in soup.select('script:not([src])'):
        if 'jk-size' in script.get_text() and script.get('type') != 'application/json':
            script.decompose()
    for link in soup.select('link[href]'):
        if 'fonts.google' in link['href']:
            link.decompose()
    boot = soup.new_tag('script')
    boot.string = "try{document.documentElement.classList.toggle('large',sessionStorage.getItem('jk-national-size')==='large')}catch(e){}"
    soup.head.append(boot)
    for css in ('diagnosis-card.css', 'diagnosis-multi.css'):
        soup.head.append(soup.new_tag('link', rel='stylesheet', href=f'../assets/{css}?v=20261224'))
    apply_site_header(soup, base='../')
    for src in ('../assets/warm-guides.js', '../assets/diagnosis-multi.js?v=20261227'):
        soup.body.append(soup.new_tag('script', src=src, defer=True))
    return str(soup)


def main():
    if '--holes' in sys.argv:
        for name, rows, extra, zero, one, grid in holes(build_data()).values():
            print(f'{name}: 判定できる制度{rows}件・別枠{extra}件 / 12通りのうち 0件={zero} 1件={one}')
        return
    sys.path.insert(0, str(ROOT / 'tools'))
    from build import shell
    out = ROOT / 'preview/shindan-design'
    (out / PATH).parent.mkdir(parents=True, exist_ok=True)
    (out / PATH).write_text(diagnosis_page(shell, draft=True), encoding='utf-8')
    for name in ('assets', 'site.css'):  # 見本の表示用。コピーではなく参照だけ
        link = out / name
        if not link.exists():
            link.symlink_to(ROOT / name)
    print(out / PATH)


if __name__ == '__main__':
    main()
