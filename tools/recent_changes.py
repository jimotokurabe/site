"""Render the editorial feed from reviewed changes in published records."""

from datetime import date
from html import escape
import json

KINDS = {'新設', '終了', '変更'}
ANCHORS = {'return-record', 'support', 'taxi', 'rides', 'watch-meals'}


def load_changes(root, records):
    cities = {record['url']: record for record in records}
    excluded = {
        entry['page']
        for entry in json.loads((root / 'data/noindex-municipal-pages.json').read_text())['entries']
    }
    changes = []
    for entry in json.loads((root / 'data/recent-changes.json').read_text()):
        prefecture, municipality = entry['prefecture'], entry['municipality']
        path = f'{prefecture}-menkyo-henno/{municipality}.html'
        if path in excluded:
            continue
        if path not in cities or entry['kind'] not in KINDS or entry['anchor'] not in ANCHORS:
            raise ValueError(f'Invalid recent change: {entry}')
        checked = date.fromisoformat(entry['checked'])
        city = cities[path]
        changes.append((checked, prefecture, city['name'], f"{path}#{entry['anchor']}", entry))
    return sorted(changes, key=lambda change: change[0], reverse=True)


def render_changes(changes, prefecture=None):
    rows = []
    for checked, pid, name, target, entry in changes:
        if prefecture is not None and pid != prefecture:
            continue
        rows.append(
            f'<li><time datetime="{checked.isoformat()}" aria-label="{checked:%Y年%m月%d日}">'
            f'{checked.month}/{checked.day}</time> <span>［{escape(entry["kind"])}］</span>'
            f'<a href="{escape(target)}">{escape(name)}：{escape(entry["summary"])}</a>'
            f'<small>出典 {escape(entry["source"])}</small></li>'
        )
    body = '<p>最近の掲載項目はありません。</p>'
    if rows:
        body = '<ul>' + ''.join(rows[:3]) + '</ul>'
    if len(rows) > 3:
        body += (
            f'<details><summary>ほかの更新 {len(rows) - 3}件</summary>'
            '<ul>' + ''.join(rows[3:]) + '</ul></details>'
        )
    return (
        '<section class="recent-changes" aria-labelledby="recent-changes-title">'
        '<h2 id="recent-changes-title">最近わかったこと</h2><p>日付は確認日です。</p>'
        + body + '</section>'
    )
