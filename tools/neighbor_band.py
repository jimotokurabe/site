"""「お隣の市町村とくらべる」帯。

隣り合う市町村（または、島などで陸続きの隣がないときは同じ県の近い市町村）を
最大3件選び、4種類の支援の「掲載状況」を小さな表で並べる。

- 内容は、各市町村ページに実際に表示している要約（既存の公式出典付きの記録）だけを使う。
  金額・条件を新しく作らない。長い条件は載せず、相手のページへ案内する。
- 「掲載なし」は、制度がないという意味ではない（既存の表現の方針どおり）。
- 隣接関係は data/municipality-neighbors.json に事前計算して置く（tools/build_neighbors.py）。
  ページを開いたときに外部のサーバーやAPIは使わない。
"""
import copy
import json
from html import escape as e
from pathlib import Path

ITEMS = (
    ('benefit', '免許返納の特典'),
    ('support', 'バス助成・敬老パス'),
    ('taxi', 'タクシー支援'),
    ('rides', '通院・買い物の足'),
)
SHOW = 3
DETAIL_MAX = 36
PLACEHOLDER = '<!--jk-neighbor-band-->'
SOURCE_URL = 'https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html'

# state -> (visible label, counts as "listed")
STATES = {
    'present': ('掲載あり', True),
    'statewide': ('都道府県共通の特典のみ', True),
    'ended': ('終了した制度の掲載', False),
    'check': ('要確認', False),
    'unlisted': ('掲載なし', False),
}

# Differences are drawn between these groups; ended / check / unlisted read alike.
GROUP = {'present': 'own', 'statewide': 'common', 'ended': 'none', 'check': 'none', 'unlisted': 'none'}


def load_neighbors(root):
    return json.loads((Path(root) / 'data/municipality-neighbors.json').read_text(encoding='utf-8'))


def _plain(node):
    node = copy.copy(node)          # never change the page being built
    for small in node.select('small'):
        small.decompose()
    return node.get_text(' ', strip=True)


def summarize(soup, adopted):
    """What this page already says about the four kinds of support.

    Called after the compact layout is built and before the entrances are moved
    into the integrated browser, so each `.compact-highlight` still holds the
    short summary that the page shows.
    """
    highlights = {h['href'].lstrip('#'): h for h in soup.select('a.compact-highlight[href^="#"]')}
    bus = adopted.get('bus') or {}
    taxi = adopted.get('taxi') or {}
    ret = adopted.get('return') or {}
    ended = {'benefit': ret.get('k') == 'end', 'support': bus.get('status') == 'ended',
             'taxi': taxi.get('k') == 'end', 'rides': False}
    check = {'benefit': False, 'support': bus.get('status') == 'unknown', 'taxi': bool(taxi.get('needs_confirmation')), 'rides': False}
    result = {}
    for key, _ in ITEMS:
        node = highlights.get(key)
        if node is None:
            state = 'ended' if ended[key] else 'check' if check[key] else 'unlisted'
            result[key] = {'state': state}
            continue
        title = node.find('strong').get_text(strip=True) if node.find('strong') else ''
        state = 'statewide' if key == 'benefit' and title == '県共通の返納支援' else 'present'
        detail = ''
        cond, value = node.select_one('.condition'), node.select_one('.value')
        if state == 'present' and cond and value:
            c, v = _plain(cond).rstrip('。'), _plain(value).rstrip('。')
            # Show a detail only when both halves are short, whole sentences taken
            # from the page. A lone amount without its condition could mislead.
            if (c and v and len(c) <= DETAIL_MAX and len(v) <= DETAIL_MAX and '…' not in c + v
                    and '詳しく' not in v and '記載なし' not in c + v and '未' not in c + v and '確認' not in v and '→' not in v):
                detail = c + '・' + v
        result[key] = {'state': state, 'detail': detail}
    return result


def _name(key, names, home_pref):
    pid, _ = key.split(':')
    pref, name = names[key]
    return name if pid == home_pref else pref + name


def band_html(key, neighbors, summaries, names):
    """Return the band for `key`, or '' when there is nobody to compare with."""
    entry = neighbors['cities'].get(key)
    if not entry:
        return ''
    chosen = [k for k, _ in entry['near'] if k in summaries and k in names][:SHOW]
    if not chosen:
        return ''
    home_pref = key.split(':')[0]
    home_name = names[key][1]
    near_mode = entry['mode'] == 'near'
    own = summaries[key]
    columns = []
    for position, col_key in enumerate([key] + chosen):
        is_home = col_key == key
        label = home_name if is_home else _name(col_key, names, home_pref)
        pid, slug = col_key.split(':')
        rows = []
        for item, title in ITEMS:
            cell = summaries[col_key][item]
            text, listed = STATES[cell['state']]
            diff = (not is_home) and (GROUP[cell['state']] != GROUP[own[item]['state']])
            tag = ''
            if diff:
                tag = '<span class="nb-diff-mark">' + e(home_name) + 'は' + e(STATES[own[item]['state']][0]) + '</span>'
            detail = '<span class="nb-detail">' + e(cell['detail']) + '</span>' if cell.get('detail') else ''
            rows.append('<div class="nb-row' + (' is-diff' if diff else '') + ' is-' + cell['state'] + '">'
                        '<dt>' + e(title) + '</dt><dd><strong class="nb-state">' + e(text) + '</strong>' + tag + detail + '</dd></div>')
        if is_home:
            head = '<h3 class="nb-name">' + e(label) + '<small>このページ</small></h3>'
            go = ''
        else:
            href = f'../{pid}-menkyo-henno/{slug}.html'
            tracking = f' data-neighbor-position="{position}"'
            head = '<h3 class="nb-name"><a' + tracking + ' href="' + e(href) + '">' + e(label) + '</a></h3>'
            go = '<a class="nb-go"' + tracking + ' href="' + e(href) + '">' + e(label) + 'のページで条件を見る →</a>'
        columns.append('<section class="nb-col' + (' nb-self' if is_home else '') + '" aria-label="' + e(label) + '">'
                       + head + '<dl class="nb-rows">' + ''.join(rows) + '</dl>' + go + '</section>')
    if near_mode:
        title = '近くの市町村とくらべる'
        lead = (e(home_name) + 'は島などで陸続きのとなりがないため、同じ県の近い市町村を並べています。'
                '色が付いたところは、' + e(home_name) + 'との違いです。')
    else:
        title = 'お隣の市町村とくらべる'
        lead = ('境を接する市町村の掲載状況です。家族が近くに住んでいる場合の比較にも使えます。'
                '色が付いたところは、' + e(home_name) + 'との違いです。')
    note = ('「掲載なし」は、この調査で公式ページから確認できた制度がないという意味です。制度がないと断定するものではありません。'
            '金額や条件は、それぞれのページで公式出典と確認日を確かめてください。')
    credit = ('隣り合う市町村の判定：<a href="' + SOURCE_URL + '" rel="noopener">国土交通省「国土数値情報（行政区域データ）」</a>'
              '（2025年1月1日時点）をもとに、じもとくらべが境界の共有を計算して作成。'
              '原典は国土地理院「数値地図（国土基本情報）」。')
    return ('<section class="neighbor-band" id="neighbors" aria-labelledby="neighbors-h" data-neighbor-count="' + str(len(chosen)) + '">'
            '<h2 id="neighbors-h">' + title + '</h2><p class="nb-lead">' + lead + '</p>'
            '<div class="nb-grid" style="--nb-cols:' + str(len(chosen) + 1) + '">' + ''.join(columns) + '</div>'
            '<p class="nb-note">' + note + '</p><p class="nb-credit">' + credit + '</p></section>')
