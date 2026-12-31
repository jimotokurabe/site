"""Current service information and privacy disclosures, in the shared warm UI."""
from bs4 import BeautifulSoup
from site_header import apply_site_header

ICONS = {
    'place': '<path d="M25 13c0 8-9 15-9 15S7 21 7 13a9 9 0 1 1 18 0Z"/><circle cx="16" cy="13" r="3"/>',
    'talk': '<path d="M5 5h22v16H14l-7 6v-6H5Z"/><path d="M10 11h12M10 16h8"/>',
    'route': '<circle cx="7" cy="7" r="3"/><circle cx="25" cy="25" r="3"/><path d="M10 7h9a6 6 0 0 1 0 12h-6a6 6 0 0 0 0 12M22 25h-6"/>',
    'note': '<rect x="7" y="3" width="18" height="26" rx="3"/><path d="M12 10h8M12 16h8M12 22h5"/>',
    'device': '<rect x="3" y="5" width="26" height="18" rx="3"/><path d="M11 28h10M16 23v5M11 14l3 3 7-7"/>',
    'chart': '<path d="M5 4v24h24M11 22v-7M18 22V9M25 22V4"/>',
}


def cards(items):
    return '<nav class="info-cards" aria-label="このページの要点">' + ''.join(
        f'<a href="{href}"><svg viewBox="0 0 32 32" aria-hidden="true">{ICONS[icon]}</svg><span><strong>{title}</strong><small>{body}</small></span><span class="info-arrow" aria-hidden="true">{"↓" if href.startswith("#") else "→"}</span></a>'
        for icon, title, body, href in items) + '</nav>'


def about_content(contact):
    return f'''<header class="info-hero"><h1>運営者情報</h1></header>
<div class="info-body">
<section><h2>運営者</h2><p>じもとくらべ運営事務局</p></section>
<section><h2>このサイトについて</h2><p>じもとくらべは、免許返納・移動・ごみ出しなど、暮らしの支援制度を市町村ごとに比べられるサイトです。<br>制度は市町村ごとに内容も金額も違い、公式ページも市町村ごとに分かれています。<br>「隣の市ではどうなっているか」「自分の市ではいくらもらえるか」を、1か所で比べられるように作りました。<br>高齢の家族の移動や免許返納を考える場面で、制度の違いを家族で話し合える材料になることを目指しています。</p></section>
<section><h2>情報の集め方と確認方法</h2><ul><li>金額や対象などの制度情報は、市町村や都道府県の公式ページを出典としています</li><li>各ページに出典へのリンクを付けています</li><li>公式ページで確認できなかった項目は「要確認」と表示し、推測で埋めていません</li><li>制度は年度で変わるため、確認した時期をページに表示しています</li></ul></section>
<section><h2>更新について</h2><p>制度の変更や誤りが分かった場合は、随時修正します。<br>お気づきの点がありましたら、お問い合わせからご連絡ください。</p></section>
<section><h2>お問い合わせ</h2><p><a href="{contact}" target="_blank" rel="noopener">お問い合わせ</a></p></section>
<section><h2>関連ページ</h2><ul><li><a href="privacy.html">プライバシーポリシー</a></li></ul></section>
</div>'''


def privacy_content(contact):
    return f'''<header class="info-hero">
<p class="info-eyebrow">安心して使うために</p><h1>プライバシー<wbr>ポリシー</h1>
<p class="info-lead">入力したこと、保存すること。</p>
<p>じもとくらべで扱う情報を、機能ごとに説明します。<br>会員登録は不要です。お問い合わせは外部のフォームで受け付けています。</p>
</header>
{cards([('note', 'お出かけ計画の入力', '行き先・日時・費用は画面内で処理', '#inputs'), ('device', 'ブラウザに残るもの', '確認チェック・表示設定など', '#storage'), ('chart', '外部に送るもの', 'アクセス解析・お問い合わせなど', '#analytics')])}
<div class="info-layout"><div class="info-body">
<section id="inputs"><h2>入力内容と、コピー・共有</h2>
<p><strong>お出かけ計画の行き先・日時・費用・メモは、画面内で処理します。</strong>サイトの機能として保存したり、運営者へ送信したりする処理はありません。再読み込みすると消えるため、必要な内容はコピーや印刷で残してください。</p>
<p>地域を選ぶと、その都道府県の公開制度データを読み込みます。地域・制度のリンクには選択先の識別情報が含まれますが、入力した行き先や費用は含めません。</p>
<p>「移動費の目安」の料金・回数・検索語は画面内で処理し、保存や送信はしません。選択した地域の識別情報だけをページのURLに含めます。試算メモはコピー操作をしたときだけ端末のクリップボードへ書き込みます。</p>
<p>家族向けの質問や費用の試算も画面内で処理します。地域のページから戻ったときに結果を表示するため、一部の結果と選択地域を同じタブ内に一時保存します。</p>
<p>コピーは端末のクリップボードへ書き込みます。メッセージアプリなどへ貼り付けて送った内容や、外部サービスで共有した情報は、送信先サービスの取り扱いに従います。</p>
<p class="info-note">ページの閲覧・操作については、下記のアクセス解析が行われます。</p></section>
<section id="storage"><h2>ブラウザに保存する情報</h2>
<p>続きから確認したり、選んだ表示で読んだりできるよう、以下をブラウザ内に保存します。これらの保存情報を運営者へ送信する処理はありません。</p>
<dl class="info-storage"><div><dt>市町村ページの確認チェック・家族用メモの支援選択</dt><dd>同じ端末・ブラウザで見直せるように保存します。支援の選択は各項目の「解除」で外せます。共有する文章は画面内で作成し、自動送信しません。</dd></div><div><dt>文字の大きさ</dt><dd>主なページでは同じタブ内で引き継ぎます。一部のページでは、ブラウザを閉じた後も設定を保存します。</dd></div><div><dt>選択した都道府県</dt><dd>一部の地域選択で、次に開くときのために保存します。</dd></div><div><dt>家族向け質問の結果・選択地域</dt><dd>地域情報から戻るときのために、同じタブ内に一時保存します。</dd></div></dl>
<p class="info-note">保存した設定やチェックは、ブラウザの設定でこのサイトのデータを削除すると消せます。削除すると、確認チェックや表示設定も初期状態に戻ります。</p></section>
<section id="analytics"><h2>アクセス解析</h2>
<p>使われ方を知り、サイトを改善するために Google アナリティクス 4 を利用しています。Cookieなどを使い、閲覧ページ、アクセス日時、端末・ブラウザ、参照元のドメイン、ページ内の操作などの情報をGoogleへ送信します。</p>
<p>公式案内への移動、家族用メモの入口が画面に表示されたこと・メモを開いたこと、メモのコピー成功、移動費の試算結果の表示などを計測します。「お隣の市町村とくらべる」「近くの市町村とくらべる」の帯が画面に表示されたことと、帯から市町村のページへのリンクが押されたことも計測します。ページや機能・入口の種類、公開されている地域ID、試算の対応状況、公式リンク先のドメインを使います。申し込み・受給・満足度を確認するものではありません。</p>
<p>解析用のページURLからクエリ文字列とページ内位置を除きます。リンク先の詳しいURL、入力値・検索語・選択した会話や支援の内容・メモ本文・料金・回数は解析へ送りません。開発・ローカル環境では本番用の解析を読み込みません。</p>
<p>市町村ページの3問チェックはページ表示につき利用を1回まで計測し、回答は保存も送信もしません。</p>
<p><a href="https://support.google.com/analytics/answer/6004245?hl=ja" target="_blank" rel="noopener">Google アナリティクスのデータの取り扱い ↗</a></p>
<p>対応するブラウザでは、<a href="https://tools.google.com/dlpage/gaoptout?hl=ja" target="_blank" rel="noopener">Google アナリティクス オプトアウト アドオン</a>で計測を無効にできます。Cookieの許可・削除はブラウザの設定でも管理できます。</p></section>
<section id="ads"><h2>広告配信</h2>
<p>当サイトでは、Google AdSenseなどの第三者配信の広告を掲載する場合があります。広告を配信する際、Googleなどの第三者配信事業者がCookieを設定・読み取り、当サイトや他のウェブサイトへの過去のアクセス情報に基づいて広告を表示することがあります。Googleとそのパートナーは、このために広告用Cookieを使用します。</p>
<p>広告配信に伴い、第三者配信事業者がウェブビーコンやIPアドレスなどを使って情報を収集する場合があります。</p>
<p>利用者は、<a href="https://adssettings.google.com/" target="_blank" rel="noopener">Googleの広告設定</a>で、パーソナライズド広告を無効にできます。</p>
<p><a href="https://policies.google.com/technologies/partner-sites?hl=ja" target="_blank" rel="noopener">Googleのサービスを使うサイトやアプリからの情報をGoogleが利用する方法 ↗</a></p></section>
<section id="services"><h2>ページの表示に使う外部サービス</h2>
<dl class="info-storage"><div><dt>GitHub Pages</dt><dd>サイトの公開に利用しています。GitHubは、セキュリティのために訪問者のIPアドレスを記録します。<a href="https://docs.github.com/ja/pages/getting-started-with-github-pages/what-is-github-pages" target="_blank" rel="noopener">GitHubの説明 ↗</a></dd></div><div><dt>Google Fonts</dt><dd>一部のページで文字の表示に使っています。文字データを読み込む際にGoogleのサーバーへ接続し、IPアドレスなどが送られます。<a href="https://policies.google.com/privacy?hl=ja" target="_blank" rel="noopener">Googleのプライバシーポリシー ↗</a></dd></div></dl></section>
<section id="inquiries"><h2>お問い合わせの情報</h2>
<p><a href="{contact}" target="_blank" rel="noopener">お問い合わせ用のGoogleフォーム ↗</a>から送信された内容は、Googleのサーバーに保存されます。いただいた内容やメールアドレスは、お問い合わせへの対応のために使います。</p>
<p>お問い合わせ内容に関する確認・訂正・削除のご相談も、同じフォームからご連絡ください。</p></section>
<section id="changes"><h2>このページの変更</h2><p>情報の取り扱いを変更するときは、このページと更新日を更新します。</p></section>
</div><aside class="info-aside" aria-label="ページ内の案内"><nav class="info-index" aria-label="プライバシーポリシーの目次"><p class="info-eyebrow">確認したい項目へ</p><a href="#inputs">入力・コピー・共有</a><a href="#storage">ブラウザ内の保存</a><a href="#analytics">アクセス解析</a><a href="#ads">広告配信</a><a href="#services">外部サービス</a><a href="#inquiries">お問い合わせの情報</a><a href="#changes">このページの変更</a></nav><p class="info-related"><a href="about.html">運営者情報を見る →</a></p></aside></div>
<p class="info-updated">2026年11月28日 更新</p>'''


def info_page(shell, contact, draft, privacy=False):
    title = 'プライバシーポリシー' if privacy else '運営者情報'
    path = 'privacy.html' if privacy else 'about.html'
    main = f'<nav class="crumbs" aria-label="パンくず"><a href="index.html">ホーム</a> / {title}</nav><article class="site-info">' + (privacy_content(contact) if privacy else about_content(contact)) + '</article>'
    soup = BeautifulSoup(shell(title=title+'｜じもとくらべ', description=(
        '入力内容、ブラウザ内の保存、アクセス解析、広告配信、お問い合わせの情報の取り扱いについて。' if privacy else
        'じもとくらべの運営者、制度情報の確認方法、更新とお問い合わせについて。'),
        path=path, main=main, draft=draft), 'html.parser')
    soup.body['class'] = ['info-page']
    soup.select_one('.topbar')['class'] = ['mast']
    soup.select_one('.sizer')['class'] = ['size']
    for script in soup.select('script:not([src])'):
        if 'jk-size' in script.get_text():
            script.decompose()
    for link in soup.select('link[href]'):
        if 'fonts.google' in link['href']:
            link.decompose()
    boot = soup.new_tag('script')
    boot.string = "try{document.documentElement.classList.toggle('large',sessionStorage.getItem('jk-national-size')==='large')}catch(e){}"
    soup.head.append(boot)
    soup.head.append(soup.new_tag('link', rel='stylesheet', href='assets/site-info.css?v=20261010'))
    apply_site_header(soup)
    soup.body.append(soup.new_tag('script', src='assets/warm-guides.js', defer=True))
    return str(soup)
