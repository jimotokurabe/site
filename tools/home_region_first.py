"""トップの冒頭を「地域を選ぶ」に集約する（デザイン作り直し A・保守案）。

既存の都道府県の選択部品（#prefectures）・市町村名検索・ごみ出しの入口をそのまま使い、
置き場所と見出しだけを変える。配色・URL・出典・計測には触れない。
"""
from bs4 import BeautifulSoup


def fragment(markup):
    return BeautifulSoup(markup, 'html.parser')


def apply_region_first(soup):
    hero = soup.select_one('.warm-home-hero')
    directory = soup.select_one('#prefectures')
    if hero is None or directory is None or hero.select_one('#prefectures'):
        return
    soup.body['class'] = [*soup.body.get('class', []), 'region-first']
    soup.head.append(soup.new_tag('link', rel='stylesheet', href='assets/home-region-first.css'))
    hero['class'] = [*hero.get('class', []), 'region-first-hero']
    intro = hero.select_one('.intro')
    intro.select_one('.eyebrow').string = '免許返納・移動・ごみ出しの支援'
    intro.h1.clear()
    intro.h1.append(fragment('お住まいの地域の<br><span>支援を探す。</span>'))
    intro.select_one('.lead').string = '条件・申請先・公式の案内を、市町村ごとに確認できます。まずは、お住まいの地域から。'
    chips = fragment('<ul class="region-first-chips" aria-label="探せる支援"><li>免許返納の特典</li><li>バス・タクシーの助成</li><li>ごみ出しの支援</li></ul>')
    intro.select_one('.lead').insert_after(chips)
    # 地域選択が主役になるので、「どの支援か」を先に選ばせるリンクは外す。
    # ごみ出しの入口は、冒頭に小さく残し、下の専用入口にもつなぐ。
    nav = intro.select_one('.home-topic-jump')
    if nav:
        nav.clear()
        nav.append(fragment('<a href="#gomi-support-entry">ごみ出しの支援を探す</a>'))
    # イラストは冒頭から外し、直後の帯に移す（削除はしない）。
    scene = hero.select_one('.warm-scene')
    scene_band = None
    if scene:
        scene_band = soup.new_tag('div', attrs={'class': 'region-first-scene'})
        scene_band.append(scene.extract())
    directory = directory.extract()
    head = directory.select_one('.section-head')
    head.clear()
    head.append(fragment('<p class="region-first-step">まずは地域を選ぶ</p><h2 id="region-first-title">どちらにお住まいですか？</h2><p>地方 → 都道府県 → 市町村の順に選べます。市町村名がわかる方は、下の「市町村名から探す」も使えます。</p>'))
    directory['aria-labelledby'] = 'region-first-title'
    search = directory.select_one('#search')
    if search is not None:
        summary = search.select_one('summary')
        if summary:
            summary.clear()
            summary.append(fragment('市町村名から探す <span aria-hidden="true">⌄</span>'))
    # 「最近わかったこと」は地域選択の外へ出し、冒頭を短く保つ（内容はそのまま）。
    recent = directory.select_one('.recent-changes')
    recent = recent.extract() if recent else None
    hero.append(directory)
    anchor = hero
    if scene_band is not None:
        anchor.insert_after(scene_band)
        anchor = scene_band
    if recent is not None:
        anchor.insert_after(recent)
