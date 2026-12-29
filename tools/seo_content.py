"""Search headings and first answers, derived only from already adopted records.

This module never edits records, fetches sources, or decides current entitlement.
Original factual sentences are retained whole: no amount-only or first-sentence
extraction that could omit a restriction, closure, or uncertainty.
"""
import html
import re
import json
from pathlib import Path

# 検索結果測定中のページと公開対象外は既存のメタ情報を維持する。
PRESERVED_CITY_KEYS = {
    ("hokkaido", "sapporo"), ("aichi", "nagoya"), ("miyagi", "sendai"),
    ("kanagawa", "yokohama"), ("saitama", "saitama"),
    ("fukuoka", "kitakyushu"), ("chiba", "ichikawa"),
    ("fukuoka", "fukuoka"), ("chiba", "chiba"),
    ("miyagi", "ohira"), ("miyagi", "misato"),
}
_noindex = json.loads((Path(__file__).resolve().parents[1] / "data/noindex-municipal-pages.json").read_text(encoding="utf-8"))
NOINDEX_CITY_PATHS = {entry["page"] for entry in _noindex["entries"]}
from compact_records import has_sources


def e(value):
    return html.escape(str(value or ''), quote=True)


def values(value):
    if isinstance(value, str):
        return [value] if value and value != '記載なし' else []
    if isinstance(value, list):
        return [x for v in value for x in values(v)]
    return []


def unique(items):
    result=[]
    for item in items:
        if item and item not in result:
            result.append(item)
    return result


def sources(record, inherited, path):
    """Attach each source's own check date, preserving inherited dates separately."""
    result=[]
    local=record.get('checked') or inherited
    for i, source in enumerate(record.get('sources', [])):
        if isinstance(source, dict) and source.get('url'):
            result.append({'url':source['url'], 'label':source.get('label') or source.get('name') or '公式案内',
                           'checked':source.get('checked') or local,
                           'checked_key':f'{path}.sources[{i}].checked' if source.get('checked') else f'{path}.checked' if record.get('checked') else 'inherited',
                           'updated':source.get('updated') or source.get('date') or '',
                           'key':f'{path}.sources[{i}].url'})
    for key,label in [('url','公式案内'),('source','公式案内'),('link_url','特典の公式一覧'),('src_url','出典の案内')]:
        url=record.get(key)
        if isinstance(url,str) and url.startswith(('https://','http://')) and not any(s['url']==url for s in result):
            result.append({'url':url,'label':record.get('src') or record.get('link_label') or record.get('src_label') or label,
                           'checked':local, 'checked_key':f'{path}.checked' if record.get('checked') else 'inherited',
                           'updated':record.get('upd') or '', 'key':f'{path}.{key}'})
    return result


def part(label, text, key):
    return {'label':label,'text':str(text),'key':key}


def question(question, answer, anchor, record, checked, path, fields=(), cautions=(), state='recorded'):
    return {'question':question,'answer':answer,'anchor':anchor,'checked':record.get('checked') or checked,
            'keys':[path+'.'+k for k in fields], 'conditions':[], 'cautions':list(cautions),
            'sources':sources(record,checked,path),'state':state}


def conditions_from_return(q, c):
    guide=c.get('guide',{})
    facts=guide.get('facts',[])
    # Guide conditions can be more precise than a short table cell, e.g. a birth
    # date, return-period limitation, residence-at-return, or postal deadline.
    for label,field,pattern in [('対象・条件','age','対象'),('申請期限','dl','期限')]:
        chosen=[(i,row) for i,row in enumerate(facts) if isinstance(row,list) and len(row)==2 and re.search(pattern,str(row[0]))]
        if chosen:
            i,row=chosen[0]
            q['conditions'].append(part(label,row[1],f'return.guide.facts[{i}][1]'))
        elif values(c.get(field)):
            q['conditions'].append(part(label,c[field],f'return.{field}'))
    for key in ('note','flag'):
        for text in values(c.get(key)):
            q['cautions'].append(part('確認すること',text,f'return.{key}'))
    # Explicit cancellation, budget, and choice constraints are not compressed.
    for i,text in enumerate(guide.get('cautions',[])):
        if isinstance(text,str) and re.search(r'失効|すべて|全て|自主返納だけ|対象になる返納',text):
            q['cautions'].append(part('申請前の注意',text,f'return.guide.cautions[{i}]'))


def return_question(city,a):
    c=a['return'];state=c.get('k');name=city['n']
    answer=c.get('what') or '市町村独自の免許返納特典の内容は、掲載情報では確認できていません。'
    if state=='end':
        heading=f'{name}の返納特典は、今も申し込めますか？'
        answer='終了した返納支援の記録です。'+answer
    elif state=='notfound':
        heading=f'{name}独自の免許返納特典はありますか？'
        answer=('掲載調査では、市町村独自の返納特典を確認できていません。'+answer if has_sources(c) else '市町村独自の返納特典について、確認先の記録が不足しています。')
    elif state=='none':
        heading=f'{name}独自の免許返納特典はありますか？'
    elif state=='elder':
        heading=f'返納後に使う高齢者支援の条件は？'
    else:
        heading=f'{name}の免許返納で、どんな支援がありますか？'
    q=question(heading,answer,'benefit',c,a.get('return_checked'),'return',('k','what'),state=state or 'unknown')
    conditions_from_return(q,c)
    return q


def statewide_question(a,prefname):
    record=a.get('statewide') or {}
    common=a.get('common',{}).get('tokuten',{})
    if record and values(record.get('body')):
        # All body paragraphs are evidence; the primary condition paragraph is
        # shown whole, further explanations stay in the linked detailed section.
        answer=values(record['body'])[0]
        q=question(f'{prefname}で共通の返納支援は？',answer,'benefit',record,a.get('common_checked'),'statewide',('body[0]',))
        q['sources']+=sources(common,a.get('common_checked'),'common.tokuten')
        for i,text in enumerate(values(record['body'])[1:],1):
            q['conditions'].append(part('条件・補足',text,f'statewide.body[{i}]'))
    elif common and (values(common.get('what')) or values(common.get('who'))):
        answer=' '.join(values(common.get('who'))+values(common.get('what')))
        q=question(f'{prefname}で共通の返納支援は？',answer,'benefit',common,a.get('common_checked'),'common.tokuten',('who','what'))
    else:
        return None
    return q


def bus_question(a):
    b=a.get('bus')
    if b is None:
        return question('高齢者向けのバス助成はありますか？','自治体別のバス助成データは未掲載です。このページの記録だけでは、制度の有無や対象路線を確認できていません。','support',{},None,'bus',state='unlisted')
    status=b.get('status')
    programs=b.get('programs',[])
    regular=[(i,p) for i,p in enumerate(programs) if p.get('kind')!='henno']
    if status in ('unknown','ended','notfound') or not regular:
        prefix={'unknown':'対象・料金・現在の受付は確認が必要です。','ended':'終了したバス支援の記録です。',
                'notfound':'掲載調査では、自治体独自の高齢者向けバス助成を確認できていません。',
                'henno':'掲載されているのは免許返納に関連する支援です。'}.get(status,'')
        q=question('返納とは別の高齢者バス助成はありますか？',prefix+(b.get('summary') or '通常の高齢者向けバス助成の条件は確認できていません。'),
                   'support',b,a.get('bus_checked'),'bus',('status','summary'),state=status or 'unknown')
        if status=='henno':
            q['conditions'].append(part('支援の区別','返納者向け支援を、高齢者全員が使える制度とは扱っていません。','bus.status'))
    else:
        i,p=regular[0];path=f'bus.programs[{i}]'
        warning='現在の適用条件は確認が必要です。' if p.get('current')=='needs_confirmation' else ''
        answer=warning+p.get('name','掲載されている制度')+'：'+(p.get('benefit') or b.get('summary') or '支援内容は確認が必要です。')
        q=question('掲載されている高齢者のバス支援は？',answer,'support',p,p.get('checked') or a.get('bus_checked'),path,('name','kind','current','benefit'),state=p.get('current') or status)
        for label,key in [('対象・条件','eligibility'),('本人負担・運賃','fare')]:
            if values(p.get(key)):
                q['conditions'].append(part(label,p[key],path+'.'+key))
        for j,text in enumerate(values(p.get('notes'))):
            q['cautions'].append(part('利用前の注意',text,f'{path}.notes[{j}]'))
        if len(regular)>1:
            q['conditions'].append(part('ほかの制度',f'このほかにも掲載情報があります。各制度の対象・条件は詳細欄で確認してください。','bus.programs'))
    for text in values(b.get('flag')):
        q['cautions'].append(part('確認すること',text,'bus.flag'))
    if not q['sources']:
        q['sources']=sources(b,a.get('bus_checked'),'bus')
    return q


# 2026-10-10 Search Console（9/25〜10/6）で表示が多くクリックが少なかった市の題名。
# 実際の検索語（手続き・特典・タクシー・敬老パス）に合わせ、掲載記録にある制度名だけを使う。
# 横浜・神戸・札幌は2026-10-31に10/1〜10/28の検索語と公式案内を確認して更新。
TITLE_OVERRIDES={
    ('fukuoka','fukuoka'):'免許返納｜地下鉄ちかパス65の割引と手続き',
    ('chiba','chiba'):'免許返納｜県共通の特典と返納手続きを確認',
    ('hyogo','kobe'):'免許返納特典と手続き｜タクシー等の割引・ICOCA配布終了',
    ('kanagawa','yokohama'):'免許返納特典｜敬老パスが3年間無料になる条件',
    ('hyogo','nishinomiya'):'免許返納特典｜市独自の特典はなし・県内割引と高齢者バス助成',
    ('hyogo','akashi'):'免許返納特典｜ICOCAか図書カード3,000円分・申請期限',
    ('hyogo','kawanishi'):'免許返納特典｜ICOCA・hanica・定期券支援の選択と条件',
    ('hyogo','himeji'):'免許返納特典｜市独自の特典は未確認・県内割引と75歳以上のバス・タクシー優待',
    ('hokkaido','sapporo'):'免許返納｜手続きと特典（協力店割引・敬老パス）',
    ('miyagi','sendai'):'免許返納｜手続き・タクシー割引・敬老乗車証',
    ('aichi','nagoya'):'免許返納特典｜マナカチャージ券の対象と申請',
    ('saitama','saitama'):'免許返納｜埼玉県共通の特典と手続き',
    ('fukuoka','kitakyushu'):'免許返納特典｜65歳以上の市営施設無料カード',
    ('chiba','ichikawa'):'免許返納特典｜地域通貨ICHICOポイントと手続き',
    ('shizuoka','hamamatsu'):'免許返納特典｜みをつくしバス半額・70歳以上のタクシー券・県内割引',
    ('kagoshima','kagoshima'):'免許返納者割引と敬老パス｜対象・負担・変更予定',
}

# 題名を手で決めた市の説明文。掲載記録に書かれている内容だけを、検索語に対する答えの順に並べる。
DESCRIPTION_OVERRIDES={
    ('fukuoka','fukuoka'):'福岡市の免許返納後に使える地下鉄の割引ポイントについて、ちかパス65の購入条件や申請期限、問い合わせ先を案内します。福岡県共通の返納支援と、返納を条件としない高齢者乗車券も確認できます。',
    ('chiba','chiba'):'千葉市の免許返納について、千葉県共通の支援や返納手続き、問い合わせ先を案内します。市独自の返納特典は掲載記録では確認できておらず、バス・タクシー助成の確認状況も掲載しています。',
    ('saitama','saitama'):'さいたま市は、独自の返納特典を掲載記録で確認できていません（内容の確認日 2026-11-03）。埼玉県共通の特典、返納の手続き、バス・タクシー支援の確認状況と問い合わせ先をまとめています。',
    ('fukuoka','kitakyushu'):'北九州市で65歳以上が免許を返納すると、運転経歴証明書とあわせて使う「免許返納特典カード」で市営施設の一部が一定回数無料になる制度を案内。申請期限と問い合わせ先、バス定期の案内も載せています。',
    ('chiba','ichikawa'):'運転免許を返納した市川市民に、市のデジタル地域通貨「ICHICO」のポイントが出る制度を案内。申請期限・窓口・オンライン申請の注意、75歳以上のバス・タクシー支援もあわせて確認できます。',
    ('kanagawa','yokohama'):'75歳以上で有効なすべての免許を自主返納した横浜市民は、返納日・誕生日・申請期限の条件を満たすと敬老パスの交付負担が3年間無料。タクシー券とは別制度です。県内の協賛割引と返納手続きも案内。令和9年度以降は各年度の予算議決が条件です。',
    ('hyogo','kobe'):'兵庫県内住所の運転経歴証明書を持つ65歳以上の方は、協賛タクシーなどの割引を利用できます。神戸市独自のICOCA 5,000円分配布は2023年12月28日に受付終了。返納手続きと、70歳以上の敬老パスの条件・自己負担も確認できます。',
    ('hyogo','nishinomiya'):'西宮市の免許返納特典。市のページには「西宮市の特典はありません」と記載があります。代わりに、兵庫県内で使える運転経歴証明書の割引、70歳以上の高齢者バス運賃助成（年5,000円まで）、返納の手続きを掲載しています。',
    ('hyogo','himeji'):'姫路市の免許返納特典。市独自の特典は公式ページで確認できていません（確認日 2026-09-26）。兵庫県内で使える運転経歴証明書の割引と、75歳以上が選べる交通優待（神姫バス市内区間1乗車150円、またはタクシーカード年7,000円分）を掲載しています。',
    ('hokkaido','sapporo'):'札幌市の免許返納と運転経歴証明書の手続きを案内。さっぽろ圏に住む65歳以上で証明書を持つ方が協力店で受けられる割引・サービスと、敬老パスの対象・負担金を分けて確認できます。',
    ('miyagi','sendai'):'仙台市での運転免許の自主返納と運転経歴証明書の手続き、宮城県が案内する返納者向けのタクシー割引を確認できます。仙台市の70歳以上向け敬老乗車証についても案内します。',
    ('aichi','nagoya'):'名古屋市で免許を自主返納した70歳以上の市民が対象のマナカチャージ券（期間限定）の条件と申請方法を案内。65歳以上の敬老パス、敬老パス利用時のタクシー割引、返納の手続きも載せています。',
    ('shizuoka','hamamatsu'):'浜松市の免許返納特典。運転経歴証明書の交付から1年未満の人は、細江みをつくしバスの運賃が半額です。70歳以上で所得条件を満たす市民が選べるタクシー利用券（6,000円分）、静岡県警のサポート店割引、返納の手続きも掲載しています。',
}


# These pages answer the observed local search intentions.
# Facts remain in their original sections with their original source/check dates.
# The short entry does not determine eligibility or replace those records.
CITY_SEARCH_ENTRIES = {
    ('fukuoka', 'fukuoka'): {
        'heading': '福岡市の免許返納と地下鉄の割引',
        'lead': '免許返納後、運転経歴証明書を見せて地下鉄の定期券「ちかパス65」を購入すると、はやかけんにポイントがつくサービスがあります。返納後の期限などの条件を確認できます。',
        'note': '高齢者乗車券は、免許返納を条件としない別の制度です。',
        'links': [('地下鉄の割引と県の特典', 'benefit'), ('高齢者乗車券', 'support'), ('返納の手続き', 'procedure')],
    },
    ('chiba', 'chiba'): {
        'heading': '千葉市の免許返納と県共通の支援',
        'lead': '千葉市独自の返納特典は掲載記録では確認できていません。千葉県共通の支援一覧と利用条件、免許返納の手続きを確認できます。',
        'note': '市独自のバス・タクシー助成の確認状況も掲載しています。',
        'links': [('県共通の返納支援', 'benefit'), ('返納の手続き', 'procedure')],
    },
    ('kanagawa', 'yokohama'): {
        'heading': '横浜市の免許返納特典と手続き',
        'lead': '75歳以上の横浜市民が有効なすべての免許を自主返納し、返納日・誕生日・申請期限の条件を満たすと、敬老パスの交付負担が3年間無料になります。',
        'note': '敬老パスはタクシー券とは別制度です。令和9年度以降は、各年度の予算議決が条件です。',
        'links': [('無料交付の条件', 'benefit'), ('タクシー割引の確認', 'taxi'), ('返納の手続き', 'procedure')],
    },
    ('hyogo', 'kobe'): {
        'heading': '神戸市の免許返納特典と手続き',
        'lead': '兵庫県内住所の運転経歴証明書を持つ65歳以上の方は、協賛タクシーなどの割引を利用できます。市独自のICOCA 5,000円分配布は2023年12月28日に受付を終了しました。',
        'note': '70歳以上の敬老パスは、返納特典と分けて対象条件・自己負担を確認できます。',
        'links': [('タクシーの割引', 'taxi'), ('県内の返納特典', 'benefit'), ('返納の手続き', 'procedure')],
    },
    ('hokkaido', 'sapporo'): {
        'heading': '札幌市の免許返納の手続きと特典',
        'lead': 'さっぽろ圏に住む65歳以上で運転経歴証明書を持つ方は、協力店で配送料の割引や無料サービスを受けられます。特典の内容・利用条件は店舗ごとに異なります。',
        'note': '返納と運転経歴証明書の手続き、敬老パスの対象・負担金も分けて確認できます。',
        'links': [('返納・証明書の手続き', 'procedure'), ('協力店の特典', 'benefit'), ('敬老パスの条件', 'support')],
    },
    ('miyagi', 'sendai'): {
        'heading': '仙台市の免許返納の手続きと特典',
        'lead': '仙台市で免許を自主返納する場合は、宮城県警の案内で窓口・必要書類と運転経歴証明書の申請方法を確認できます。宮城県の返納者向け支援一覧には、タクシーの運賃割引も載っています。',
        'note': 'タクシー割引の対象・使える事業者は県の一覧でご確認ください。仙台市の敬老乗車証は、市内在住の70歳以上の方が対象です。',
        'links': [('返納・証明書の手続き', 'procedure'), ('県の返納者向け割引', 'benefit'), ('市のタクシー支援', 'taxi'), ('敬老乗車証の条件', 'support')],
    },
}


def apply_city_search_entry(soup, pid, slug):
    """Give the selected search landing pages a concrete first answer."""
    entry = CITY_SEARCH_ENTRIES.get((pid, slug))
    if entry is None:
        return
    hero = soup.select_one('.hero > div')
    if hero is None:
        raise ValueError(f'Missing city search hero: {pid}:{slug}')
    heading = hero.find('h1')
    lead = hero.select_one('p:not(.eyebrow)')
    if heading is None or lead is None:
        raise ValueError(f'Missing city search entry: {pid}:{slug}')
    heading.string = entry['heading']
    heading['class'] = list(dict.fromkeys(heading.get('class', []) + ['city-search-heading']))
    lead.string = entry['lead']
    for previous in hero.select('.city-search-note, .city-search-links'):
        previous.decompose()
    note = soup.new_tag('p', attrs={'class': 'city-search-note'})
    note.string = entry['note']
    lead.insert_after(note)
    links = soup.new_tag('nav', attrs={'class': 'city-search-links', 'aria-label': '知りたい内容へ'})
    for label, anchor in entry['links']:
        if soup.find(id=anchor) is None:
            raise ValueError(f'Missing search destination: {pid}:{slug}#{anchor}')
        link = soup.new_tag('a', href='#' + anchor)
        link.string = label
        links.append(link)
    note.insert_after(links)
    style = soup.select_one('link[href="../assets/seo.css"]')
    if style:
        style['href'] = '../assets/seo.css?v=search-entry-20261031'


def notfound_parts(a,prefname):
    """独自特典が見つからなかった市町村のページに、実際に載っているものだけを並べる。"""
    c=a['return'];parts=[]
    if a.get('statewide') or a.get('common',{}).get('tokuten'):parts.append(prefname+'共通の特典')
    if a.get('common',{}).get('hennou'):parts.append('返納手続き')
    if values(c.get('apply')) and '記載なし' not in values(c.get('apply')):parts.append('問い合わせ先')
    return parts


def title_content(pid,city,a):
    c=a['return'];state=c.get('k');b=a.get('bus');text=' '.join(values(c.get('what'))+values(c.get('amt')))
    key=(pid,city['slug'])
    if key in TITLE_OVERRIDES:
        return city['n']+'の'+TITLE_OVERRIDES[key]+'｜じもとくらべ', ['return.k','return.what']+(['return.guide'] if c.get('guide') else [])+(['bus.programs'] if b else [])
    # Exact record terms determine which concrete content is emphasized. Amounts
    # are never independently extracted or advertised as a maximum entitlement.
    labels=[]
    for pattern,label in [(r'ICOCA','ICOCA'),(r'hanica','hanica'),(r'マナカ|manaca','マナカ'),(r'SUGOCA','SUGOCA'),
                          (r'図書カード','図書カード'),(r'商品券','商品券'),(r'タクシー','タクシー支援'),
                          (r'バス','バス支援'),(r'定期券','定期券支援'),(r'自転車','自転車購入支援'),
                          (r'経歴証明書.*(手数料|交付費用)|(手数料|交付費用).*経歴証明書','経歴証明書の手数料助成')]:
        if re.search(pattern,text):labels.append(label)
    topic='・'.join(labels[:2])
    if state in ('end','notfound','none'):
        prefix={'end':'免許返納支援の終了情報','notfound':'免許返納の支援','none':'免許返納の市町村独自特典なし'}[state]
        prefname=a.get('prefname','')
        if b and b.get('status')=='active':
            regular=[p for p in b.get('programs',[]) if p.get('kind')!='henno']
            suffix='敬老パスの対象・条件' if any('敬老' in p.get('name','') and 'パス' in p.get('name','') for p in regular) else 'バス支援の対象・条件'
        elif a.get('statewide') or a.get('common',{}).get('tokuten'):
            # 独自特典が見つからなかった市町村は、ページに載っている県共通の特典・手続き・問い合わせ先を題名にする
            suffix=('・'.join(notfound_parts(a,prefname))) if state=='notfound' and prefname else '都道府県の支援情報'
        else:suffix=('・'.join(notfound_parts(a,prefname)) or '支援の確認状況') if state=='notfound' else '手続きと支援情報'
        content=prefix+'｜'+suffix
    elif state=='elder':content='免許返納と'+(topic or '高齢者支援')+'の条件'
    elif state=='discount':content='免許返納の割引｜'+(topic+'の条件' if topic else '対象・利用条件')
    elif state=='purchase':content='免許返納の購入費補助｜'+(topic+'の条件' if topic else '対象・申請条件')
    else:content='免許返納特典｜'+(topic+'の条件・申請方法' if topic else '支援内容・対象・申請方法')
    return city['n']+'の'+content+'｜じもとくらべ', ['return.k','return.what']+(['return.amt'] if values(c.get('amt')) else [])+(['bus.status','bus.programs'] if b else [])+(['statewide'] if a.get('statewide') else [])


def taxi_question(a):
    t=a.get('taxi')
    if not t or t.get('k') not in ('yes','care','henno_only') or t.get('guide_relation')=='same':
        return None
    heading='要介護者等向けのタクシー支援は？' if t.get('k')=='care' else 'タクシー支援の対象・内容は？'
    q=question(heading,t.get('what') or 'タクシー支援の対象は、詳細の記録で確認してください。','taxi',t,a.get('taxi_checked'),'taxi',('k','what'),state=t.get('k'))
    for label,key in [('対象・条件','age'),('返納との関係','henno_link')]:
        if values(t.get(key)):q['conditions'].append(part(label,t[key],'taxi.'+key))
    for key in ('note','flag'):
        for text in values(t.get(key)):q['cautions'].append(part('確認すること',text,'taxi.'+key))
    return q


def render_question(q,index):
    h=f'<article class="answer-item"><h3>{e(q["question"])}</h3><p class="answer-text">{e(q["answer"])}</p>'
    core=[p for p in q['conditions'] if p['label']!='条件・補足']
    extra=[p for p in q['conditions'] if p['label']=='条件・補足']
    if core:
        h+='<dl class="answer-conditions">'+''.join('<div><dt>'+e(p['label'])+'</dt><dd>'+e(p['text'])+'</dd></div>' for p in core)+'</dl>'
    caution=unique([p['text'] for p in q['cautions']])
    visible=[text for text in caution if re.search(r'予算|終了|期限|変更予定|年度以降',text)]
    folded=[text for text in caution if text not in visible]
    if visible:
        h+='<div class="answer-cautions">'+''.join('<p>'+e(text)+'</p>' for text in visible)+'</div>'
    h+='<p class="answer-date">この内容の確認日：'+e(q['checked'] or '未記録')+'</p>'
    if folded or extra or q['sources']:
        h+='<details class="answer-evidence"><summary>注意事項・出典と確認日</summary>'
        h+=''.join('<p>'+e(p['text'])+'</p>' for p in extra)
        h+=''.join('<p class="answer-caution-detail">'+e(text)+'</p>' for text in folded)
        if q['sources']:
            h+='<ul class="answer-sources">'+''.join('<li><a href="'+e(s['url'])+'">'+e(s['label'])+' ↗</a><span>この出典の確認日：'+e(s['checked'] or '未記録')+'</span></li>' for s in q['sources'][:2])+'</ul>'
            if len(q['sources'])>2:h+='<p class="answer-date">関連するほかの出典と各確認日は、下の詳細欄に掲載しています。</p>'
        else:h+='<p>この回答に対応する公式出典は、掲載情報では確認できていません。</p>'
        h+='</details>'
    elif not q['sources']:
        h+='<p class="answer-date">この回答に対応する公式出典は、掲載情報では確認できていません。</p>'
    h+='<a class="answer-detail" href="#'+e(q['anchor'])+'">対象・条件・申請先を詳しく確認する ↓</a></article>'
    return h


def search_support_types(a):
    """Use only names present in adopted records, without implying eligibility."""
    c = a['return']
    text = ' '.join(values(c.get('what')) + values(c.get('amt')))
    labels = []
    for pattern, label in (
        (r'ICOCA', 'ICOCA'), (r'hanica', 'hanica'), (r'マナカ|manaca', 'マナカ'),
        (r'SUGOCA', 'SUGOCA'), (r'商品券', '商品券'), (r'図書カード', '図書カード'),
        (r'タクシー', 'タクシー支援'), (r'バス', 'バス支援'),
        (r'定期券', '定期券支援'), (r'自転車', '自転車支援'),
        (r'経歴証明書.*(?:手数料|交付費用)|(?:手数料|交付費用).*経歴証明書', '証明書の費用助成'),
    ):
        if re.search(pattern, text, re.I):
            labels.append(label)
    bus = a.get('bus') or {}
    if bus.get('status') in ('active', 'henno') and bus.get('programs') and 'バス支援' not in labels:
        labels.append('バス支援')
    taxi = a.get('taxi') or {}
    if taxi.get('k') in ('yes', 'care', 'henno_only') and 'タクシー支援' not in labels:
        labels.append('タクシー支援')
    shared = a.get('statewide') or {}
    shared_text = ' '.join(values(shared.get('title')) + values(shared.get('body')))
    if re.search(r'協賛店|協力店|協力する店|加盟店', shared_text) and '割引' in shared_text:
        labels.append('協力店割引')
    return labels


def search_city_metadata(city, prefname, a):
    labels = search_support_types(a)
    state = a['return'].get('k')
    status_label = {'end': '終了情報', 'notfound': '確認状況', 'none': '確認状況'}.get(state)
    parts = ([status_label] if status_label else []) + labels[:2]
    suffix = '・'.join(parts) if parts else '支援の確認状況'
    title = f'{city["n"]}の免許返納特典｜{suffix}（{prefname}）'
    while len(title) > 38 and len(parts) > 1:
        parts.pop()
        title = f'{city["n"]}の免許返納特典｜{"・".join(parts)}（{prefname}）'
    status = {'end': '市町村の返納支援には終了した情報を含みます。',
              'notfound': '市町村独自の返納特典は掲載調査では確認できていません。',
              'none': '市町村独自の返納特典がないとする公式案内を掲載しています。'}.get(state, '')
    if labels:
        topics = '・'.join(labels[:4])
        description = (f'{prefname}の{city["n"]}の免許返納特典と、{topics}の掲載情報を案内。'
                       f'{status}返納を条件とするかどうかや対象、申請先、公式出典を確認できます。'
                       '利用前に自治体の最新情報をご確認ください。')
    else:
        description = (f'{prefname}の{city["n"]}の免許返納特典と返納後の支援について、掲載情報を案内。'
                       f'{status}対象条件や申請先、公式出典を確認できます。制度の内容は地域によって異なるため、'
                       '利用前に自治体の最新情報をご確認ください。')
    return title, description


def make_city_content(pid,city,pref_data,adopted):
    a=adopted;key=(pid,city['slug']);c=a['return'];prefname=pref_data['pref']['name'];a['prefname']=prefname
    title,title_keys=title_content(pid,city,a)
    title=title.replace(city['n']+'の',city['n']+'（'+prefname+'）の',1)
    questions=[return_question(city,a)]
    state=c.get('k')
    if state in ('end','none','notfound'):
        sq=statewide_question(a,pref_data['pref']['name'])
        if sq:questions.append(sq)
    bq=bus_question(a)
    tq=taxi_question(a)
    if tq and (not a.get('bus') or a['bus'].get('status')=='notfound'):
        bq=tq
        if c.get('k') in ('end','notfound','none'):
            title=re.sub(r'｜(?:都道府県の支援情報|手続きと支援情報|.+共通の特典・返納手続き・問い合わせ先|返納手続き・問い合わせ先)｜じもとくらべ$', '｜タクシー支援の対象・条件｜じもとくらべ',title)
            title_keys.append('taxi')
    # Henno-only bus records repeat the same municipal benefit. Show their
    # distinction as one concise note on the first answer, not another overview.
    if a.get('bus') and a['bus'].get('status')=='henno':
        questions[0]['cautions'].append(part('バス支援の区別',a['bus'].get('summary','通常の高齢者向けバス助成は確認できていません。'),'bus.summary'))
        questions[0]['cautions']+=bq['cautions']
        questions[0]['sources']+= [s for s in bq['sources'] if not any(old['url']==s['url'] and old['checked']==s['checked'] for old in questions[0]['sources'])]
    else:questions.append(bq)
    # Preserve special qualifications across differing source versions. These
    # labels explain the existing records; they do not reconcile them as new facts.
    if key==('kanagawa','yokohama'):
        questions[0]['question']='免許返納で敬老パスの負担が無料になる条件は？'
        p=a['bus']['programs'][1];path='bus.programs[1]'
        questions[0]['answer']=p['benefit']
        questions[0]['conditions']=[part('対象・申請期限',p['eligibility'],path+'.eligibility')]
        questions[0]['keys']=[path+'.benefit',path+'.current']
        questions[0]['cautions']=[v for v in questions[0]['cautions'] if not v['key'].startswith('return.guide.cautions')]
        questions[0]['sources']=sources(p,a.get('bus_checked'),path)
        questions[0]['checked']=p.get('checked') or a.get('bus_checked')
        questions[-1]['question']='70歳以上の通常の敬老パスは無料ですか？'
    if key==('hyogo','kobe'):
        questions[0]['question']='返納するとICOCA 5,000円分はもらえますか？'
    if key==('hyogo','akashi'):
        questions[0]['question']='返納特典はICOCAと図書カードの両方をもらえますか？'
    if key==('hyogo','kawanishi'):
        questions[0]['question']='ICOCA・hanica・定期券支援は、どれを選べますか？'
    if key==('kagoshima','kagoshima'):
        questions[0]['question']='免許返納者の市営バス・市電割引は？'
        p=a['bus']['programs'][2];path='bus.programs[2]'
        questions[0]['answer']='年齢・対象範囲などは確認が必要です。'+p['benefit']
        questions[0]['conditions']=[part('対象・確認が必要な点',p['eligibility'],path+'.eligibility')]
        questions[0]['keys']=[path+'.benefit',path+'.current']
        questions[0]['sources']=sources(p,a.get('bus_checked'),path)
        questions[0]['checked']=p.get('checked') or a.get('bus_checked')
        questions[0]['state']=p['current']
        questions[-1]['question']='70歳以上の敬老パスの負担は変わりますか？'
    questions=questions[:3]
    topic=title.split('）の',1)[-1].rsplit('｜じもとくらべ',1)[0].replace('｜','、')
    description=prefname+'の'+city['n']+'。'+topic+'を、掲載情報から確認できます。'
    status_line={'end':'終了した返納支援の案内を含みます。','notfound':'市町村独自の返納特典は掲載調査では確認できていません。',
                 'none':'市町村独自の返納特典がないとする公式案内を掲載しています。'}.get(state,'対象・申請期限・公式出典と確認日を掲載しています。')
    if state=='notfound':
        # 何が載っているかを先に書く（独自特典の有無だけで終わらせない）
        parts=notfound_parts(a,prefname);parts.insert(len(parts)-1 if '問い合わせ先' in parts else len(parts),'バス・タクシー支援の確認状況')
        conclusion = ('独自の返納特典は掲載記録で確認できていません（内容の確認日 '+str(a.get('return_checked') or '未記録')+'）。'
                      if has_sources(a['return']) else '独自の返納特典は確認先の記録が不足しています。')
        description = prefname+'の'+city['n']+'。'+conclusion+'・'.join(parts)+'を掲載しています。'
    else:description+=status_line
    if a.get('bus') and a['bus'].get('status')=='unknown':description+='バス支援の現在の条件は要確認です。'
    if key in DESCRIPTION_OVERRIDES:description=DESCRIPTION_OVERRIDES[key]
    if key not in PRESERVED_CITY_KEYS and f'{pid}-menkyo-henno/{city["slug"]}.html' not in NOINDEX_CITY_PATHS:
        title, description = search_city_metadata(city, prefname, a)
    intro='<aside class="search-answer" id="quick-answer" aria-labelledby="quick-answer-title"><h2 id="quick-answer-title">まず知っておきたいこと</h2><p class="answer-intro">掲載情報から、よくある疑問を確認できます。</p>'+''.join(render_question(q,i) for i,q in enumerate(questions))+'</aside>'
    audit={'key':pid+':'+city['slug'],'title':title,'title_evidence_keys':title_keys,'return_state':state,
           'bus_state':a['bus'].get('status') if a.get('bus') else 'unlisted',
           'questions':questions,'policy':'Existing adopted records only; complete factual sentences; source-local checked dates retained.'}
    return {'title':title,'description':description,'intro_html':intro,'audit':audit}
