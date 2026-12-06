"""Use published eligibility fields to annotate the existing support cards."""
import json
import re
from html import escape

from bs4 import BeautifulSoup
from compact_records import BUS_PRESENT, RETURN_PRESENT, TAXI_PRESENT

QUESTIONS = (
    ('age', '年齢は？', ('65歳未満', '65〜69歳', '70〜74歳', '75歳以上')),
    ('license', '免許は？', ('返納した', '返す予定', '持っていない・もともと運転しない')),
    ('care', '介護認定は？', ('受けている', '受けていない・わからない')),
)

# Read only whole, simple eligibility statements. A condition embedded in a
# longer statement may be an alternative, exception or historical criterion.
AGE = r'満?([0-9]{2})歳以上'
RESIDENCY = r'(?:(?:市|区|町|村)内在住の)?'
RETURN = r'(?:運転)?免許(?:証)?を(?:自主)?返納した人'
CARE = r'要介護([1-5])(?:以上|〜[1-5])?(?:の人)?'
CERTIFIED = r'(?:要介護（要支援）認定|介護認定)を受けている(?:人|方)'


def simple_conditions(value):
    value = (value or '').strip().removesuffix('。')
    match = re.fullmatch(RESIDENCY + AGE + r'(?:の人|の(?:市|区|町|村)民)?', value)
    if match:
        return {'age': int(match[1])}
    match = re.fullmatch(RESIDENCY + AGE + r'(?:で|の)' + RETURN, value)
    if match:
        return {'age': int(match[1]), 'returned': True}
    if re.fullmatch(RETURN, value):
        return {'returned': True}
    match = re.fullmatch(RESIDENCY + AGE + r'で、?' + CARE, value)
    if match:
        return {'age': int(match[1]), 'care': int(match[2])}
    match = re.fullmatch(RESIDENCY + AGE + r'で、?' + CERTIFIED, value)
    if match:
        return {'age': int(match[1]), 'certified': True}
    if re.fullmatch(CERTIFIED + r'|要介護・要支援認定者本人。認定されている介護保険証を提示。年齢・居住条件の記載なし', value):
        return {'certified': True}
    match = re.fullmatch(CARE, value)
    return {'care': int(match[1])} if match else {}


def bus_conditions(city, program):
    if city.get('status') not in BUS_PRESENT or program.get('current') != 'document_checked':
        return {}
    eligibility = program.get('eligibility', '')
    result = simple_conditions(eligibility)
    age = program.get('age_min')
    ambiguous = r'記載なし|不明|要確認|または|又は|もしくは|あるいは|いずれか|[／/]|歳未満|おおむね|概ね'
    if eligibility and not re.search(ambiguous, eligibility) and type(age) is int and 0 < age <= 120:
        result['age'] = age
    return result


def text_record_conditions(record, present):
    if record.get('k') not in present or record.get('flag') or not record.get('url'):
        return {}
    # A separate return-related route can have different conditions.
    if record.get('henno_link') not in (None, '', '記載なし'):
        return {}
    return simple_conditions(record.get('age'))


def apply_quickcheck(soup, adopted, *, hand_written=False):
    browser = soup.select_one('#benefit-browser')
    questions = []
    for key, label, options in QUESTIONS:
        buttons = ''.join(f'<button type="button" data-question="{key}" data-answer="{i}" '
                          f'aria-pressed="false">{escape(option)}</button>'
                          for i, option in enumerate(options))
        questions.append(f'<fieldset><legend>{escape(label)}</legend><div>{buttons}</div></fieldset>')
    browser.insert_before(BeautifulSoup(
        '<section class="quickcheck" aria-labelledby="quickcheck-title" hidden>'
        '<h2 id="quickcheck-title">あなたの場合 3問チェック</h2>'
        '<p>この市町村の支援を、選んだ条件で見比べられます。利用前に公式の条件をご確認ください。</p>'
        + ''.join(questions) +
        '<button type="button" data-quickcheck-reset>選択をやめる</button>'
        '<p class="quickcheck-feedback" role="status"></p></section>', 'html.parser'))
    bus = adopted['bus'] or {}
    return_conditions = text_record_conditions(adopted['return'], RETURN_PRESENT)
    conditions = {
        'support': [bus_conditions(bus, p) for p in bus.get('programs', [])],
        'benefit': [return_conditions, {}] if adopted['statewide'] or adopted['common'].get('tokuten')
                   else [return_conditions],
        'taxi': [text_record_conditions(adopted['taxi'] or {}, TAXI_PRESENT)],
    }
    if hand_written:
        # Some handcrafted categories include extra support absent from the
        # corresponding structured record.
        conditions = {}
    for card in browser.select('[data-pick]'):
        card['data-quickcheck-rules'] = json.dumps(conditions.get(card['data-pick'], []), separators=(',', ':'))
    for status in browser.select('#unlisted-support'):
        status['data-quickcheck-rules'] = '[]'
    soup.head.append(soup.new_tag('link', rel='stylesheet', href='../assets/quickcheck.css?v=1'))
    soup.body.append(soup.new_tag('script', src='../assets/quickcheck.js?v=1', defer=True))
