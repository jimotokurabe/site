"""Render municipal meal delivery and emergency alert information."""

from national_city import card, e, section
from bs4 import BeautifulSoup

ANCHOR = 'watch-meals'
FIELDS = {
    'meals': ('配食サービス', ('対象', '1食の料金', '配達の曜日・回数', '申込先')),
    'alert': ('緊急通報装置', ('対象', '自己負担', '申込先')),
}


def apply_watch_meals(soup, entry):
    records = []
    for key, (title, fields) in FIELDS.items():
        record = entry[key]
        values = record['fields']
        description = ''.join(
            f'<div><dt>{e(field)}</dt><dd>{e(values.get(field, "記載なし／要確認"))}</dd></div>'
            for field in fields
        )
        note = f'<p>{e(record["note"])}</p>' if record.get('note') else ''
        sources = ''.join(
            f'<li><a href="{e(source["url"])}">{e(source["label"])}</a></li>'
            for source in record['sources']
        )
        records.append(card(title, f'{note}<dl class="facts">{description}</dl>'
                                   f'<ul class="sources">{sources}</ul>'
                                   f'<p class="mini-note">確認日 <time datetime="{e(entry["checked"])}">'
                                   f'{e(entry["checked"])}</time></p>'))
    browser = soup.select_one('#benefit-browser')
    entrance = BeautifulSoup(
        f'<p class="family-entry"><a href="#{ANCHOR}">見守りと配食の対象・費用を見る →</a></p>',
        'html.parser',
    )
    browser.select_one('.benefit-list').append(entrance)
    browser.append(BeautifulSoup(section(ANCHOR, '見守りと配食', ''.join(records)), 'html.parser'))
