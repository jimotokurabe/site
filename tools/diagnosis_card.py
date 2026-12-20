"""「あなたが受けられる支援の診断」（公開テスト）。春日井市と小牧市だけを対象にする。

制度名・条件・内容・出典・確認日は、data/aichi-bus.json と data/aichi-taxi.json の記載をそのまま使う。
金額を取り出したり計算したりしない。年代・状況の区分（RULES）は、各制度の「対象条件」の文から読み取ったもの。
"""
import json
from html import escape as e
from pathlib import Path
from bs4 import BeautifulSoup
from site_header import apply_site_header

PATH = 'shindan/kasugai-komaki.html'
PREF = 'aichi'
CITIES = (('kasugai', '春日井市'), ('komaki', '小牧市'))

# 対象条件の文から読み取った区分。min/max は年代の下限・上限（歳）、henno は返納済みであることが条件。
RULES = {
    'シティバス高齢者割引': dict(min=75),
    '北部オンデマンドバス高齢者割引': dict(min=75),
    'シティバス正式返納者割引': dict(max=74, henno=True),
    '北部オンデマンドバス正式返納者割引': dict(max=74, henno=True),
    '交通共通利用助成券（75歳以上・2026年度）': dict(min=75),
    'こまくる高齢者無料乗車': dict(min=65),
}


def build_data(root):
    root = Path(root)
    bus = {c['slug']: c for c in json.loads((root / f'data/{PREF}-bus.json').read_text(encoding='utf-8'))['cities']}
    taxi = json.loads((root / f'data/{PREF}-taxi.json').read_text(encoding='utf-8'))['cities']
    data = {}
    for slug, name in CITIES:
        rows = []
        for p in bus[slug]['programs']:
            src = p['sources'][0]
            rows.append(dict(name=p['name'], cond=p['eligibility'], body=p['benefit'], src=src['label'], url=src['url'],
                             checked=p.get('checked') or src['checked'], confirm=p.get('current') == 'needs_confirmation',
                             **RULES[p['name']]))
        data[slug] = dict(name=name, page=f'{PREF}-menkyo-henno/{slug}.html', rows=rows, extra=[])
    t = taxi['komaki']
    # 対象は要介護1以上で、年代・状況の入力では判定できない制度。件数には入れず別枠に出す。
    data['komaki']['extra'].append(dict(name=t['name'], cond=t['age'], body=t['what'], src=t['src'], url=t['url'], checked=t['checked']))
    return data


def _static_list(data):
    out = []
    for slug, c in data.items():
        out.append(f'<h3>{e(c["name"])}</h3>')
        for r in c['rows'] + c['extra']:
            out.append(f'<div><h4>{e(r["name"])}</h4><p>条件：{e(r["cond"])}</p><p>内容：{e(r["body"])}</p>'
                       f'<p>出典：<a href="{e(r["url"])}">{e(r["src"])}</a>／確認日 {e(r["checked"])}</p></div>')
    return ''.join(out)


def diagnosis_page(shell, root, draft=False):
    data = build_data(root)
    blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    main = f'''<nav class="crumbs" aria-label="現在の場所"><a href="../index.html">トップ</a> ／ 春日井市・小牧市の支援診断</nav>
<header class="dg-hero">
<p class="dg-test">公開テスト中。表示や内容を変えることがあります。</p>
<h1>春日井市・小牧市で、あなたが受けられる支援は？</h1>
<p>自治体・年代・状況を選ぶと、公式ページで確かめて記録した制度のうち、当てはまるものを一覧にします。</p>
</header>
<div class="dg-inputs">
<label>自治体<select id="dg-city"><option value="kasugai">春日井市（愛知県）</option><option value="komaki">小牧市（愛知県）</option></select></label>
<label>年代<select id="dg-age"><option value="60">65歳未満</option><option value="67">65〜69歳</option><option value="72">70〜74歳</option><option value="80" selected>75歳以上</option></select></label>
<label>状況<select id="dg-st"><option value="done" selected>返納済み</option><option value="plan">返納予定</option><option value="worry">運転に不安（返納は未定）</option></select></label>
</div>
<section class="dg-card" id="dg-card" aria-live="polite" aria-label="診断の結果"><p>結果を読み込んでいます。</p></section>
<noscript><section class="dg-static"><h2>記録している制度の一覧</h2>{_static_list(data)}</section></noscript>
<p class="dg-note">制度名・条件・内容は、公式ページを確かめて記録した本文のままです。金額の計算や、受けられるかどうかの最終判断はしていません。申し込む前に、出典の公式ページで確かめてください。入力した内容は送信も保存もしません。</p>
<p class="dg-note" id="dg-pages"></p>
<script type="application/json" id="dg-data">{blob}</script>'''
    raw = shell(title='春日井市・小牧市で受けられる支援を診断｜年代と状況で絞り込み｜じもとくらべ',
                description='春日井市と小牧市の、バス・タクシーなどの高齢者向け支援を、年代と状況で絞り込みます。制度名・条件・内容・出典・確認日は公式ページを確かめた記録のまま。受けられるかの最終判断はしません。',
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
    soup.head.append(soup.new_tag('link', rel='stylesheet', href='../assets/diagnosis-card.css?v=20261220'))
    apply_site_header(soup, base='../')
    for src in ('../assets/warm-guides.js', '../assets/diagnosis-card.js?v=20261220'):
        soup.body.append(soup.new_tag('script', src=src, defer=True))
    return str(soup)
