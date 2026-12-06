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
    return f'''<header class="info-hero">
<p class="info-eyebrow">じもとくらべについて</p><h1>運営者情報</h1>
<p class="info-lead">住み慣れたまちで、<br>これからの移動を考えるために。</p>
<p>免許返納の前も、車を使わない日も。<br>地域の支援を調べ、本人と家族で次の一歩を考えるサイトです。</p>
</header>
{cards([('place', '地域の支援を探す', '返納特典・バス助成・タクシー支援', 'index.html#prefectures'), ('talk', '家族と話し始める', '話の切り出し方や、ひと言の例', 'henno-hanashikata.html'), ('route', '車なしの往復を考える', 'いつもの病院・お店への方法と費用', 'outing-plan.html')])}
<div class="info-layout"><div class="info-body">
<section id="editorial"><h2>情報をどう確かめるか</h2>
<p>市町村の制度案内を起点に、必要に応じて要綱・申請書・年度ごとのお知らせや、都道府県・警察の案内、交通事業者の運賃表を照らし合わせます。対象の年度や期間を見たうえで、年齢・居住地・返納の要否、支援額、申請期限や窓口を確かめます。</p>
<ul class="info-principles"><li><strong>根拠になった公式資料へリンクする</strong><span>制度の欄に、条件や手続きが載っている公式ページやPDFへのリンクを添えます。</span></li><li><strong>確かめられた範囲を伝える</strong><span>資料に書かれていない項目は「記載なし」とし、現年度の資料が見つからない場合や資料の記載が食い違う場合は「要確認」とします。制度を確認できなかった場合も、支援がないとは断定しません。終了は公式案内で確認できた場合に示します。</span></li><li><strong>確認日を制度や出典ごとに記録する</strong><span>確認日は掲載内容を公式資料と照合した日です。一部の制度や資料を見直したときは、照合した箇所の確認日を更新します。</span></li></ul>
<p class="info-note">画面のデザイン変更だけで、制度の確認日を更新することはありません。</p></section>
<section id="map-data"><h2>「お隣の市町村」の元データ</h2>
<p>市町村ページの「お隣の市町村とくらべる」で、どの市町村が隣り合うかは、国土交通省「<a href="https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html" target="_blank" rel="noopener">国土数値情報（行政区域データ）</a>」（2025年1月1日時点）をもとに、じもとくらべが境界の共有を計算して作りました。原典は国土地理院「数値地図（国土基本情報）」で、利用条件はCC BY 4.0です。あらかじめ計算した結果をサイトに置いているため、ページを開いたときに外部の地図サービスは使いません。</p>
<p class="info-note">表に並べるのは各ページに載せている掲載状況で、金額や条件は各市町村ページの公式出典で確かめてください。</p></section>
<section id="ai"><h2>生成AIの使い方</h2>
<p>生成AIは、公式資料の候補探しや、原文の該当箇所と比較項目の整理を補助するために使います。金額・対象・期限や制度の有無を、AIの回答だけで決めることはありません。掲載の根拠は、制度を案内する公式資料です。</p>
<p>運営者は掲載の範囲や公開の可否を判断します。公式資料との照合にもAIを使うことがあり、制度の確認日は人がすべての項目を目視した日を示すものではありません。</p></section>
<section id="review"><h2>いつ見直すか</h2>
<p>年度が替わる4月を、掲載済みの制度を見直す時期としています。廃止や運賃改定などの告知が分かったときにも、該当する地域の公式資料を開き直し、掲載内容と照らし合わせます。期限を過ぎた制度は、次の年度も続くかを公式の案内で確かめます。</p></section>
<section id="use"><h2>利用するときに知っておいてほしいこと</h2>
<p>個人が運営する情報サイトで、自治体や交通事業者の公式サイトではありません。制度への申請や交通の予約は、各窓口で行ってください。</p>
<p>掲載内容は確認日時点の情報です。対象になるか、今も利用できるかは、申し込み前に公式ページや窓口で確かめてください。</p>
<p>「移動費の目安」では、地域の掲載情報と料金・回数の例から支援利用後の費用を概算します。対象資格・実際の受給額・経路運賃を確定するものではありません。</p>
<p>会話のひと言は、このサイトが作成した例です。お出かけ計画は入力した方法・費用を整理する道具で、経路・運賃や利用資格を自動で調べるものではありません。</p>
<p class="info-note">このサイトの情報の利用により生じた損害について、責任を負いかねます。</p></section>
<section id="ads"><h2>広告について</h2><p>じもとくらべでは、Google AdSenseなどの広告を掲載する場合があります。広告の都合で掲載する制度の内容を変えることはありません。広告を掲載するときは、本文と区別できるように表示します。</p><p><a href="privacy.html#ads">広告配信とCookieの取り扱い</a></p></section>
</div><aside class="info-aside" aria-label="運営と連絡先">
<section class="info-profile"><p class="info-eyebrow">運営の基本情報</p><h2>じもとくらべ</h2><dl><div><dt>運営形態</dt><dd>個人運営</dd></div><div><dt>サイト</dt><dd><a href="https://jimotokurabe.jp/">jimotokurabe.jp</a></dd></div></dl><a href="privacy.html">プライバシーポリシー →</a></section>
<section class="info-contact" id="contact"><h2>間違い・変更のお知らせ</h2><p>掲載内容の間違いや制度の変更にお気づきのときは、地域名、該当ページのURL、気づいた内容をお知らせください。根拠となる公式ページが分かれば、そのURLもお送りください。公式情報を確認し、必要に応じて修正します。</p><a class="info-button" href="{contact}" target="_blank" rel="noopener">お問い合わせ ↗</a><p class="info-note">Googleフォームが開きます。制度の申請・利用可否の相談は、各制度の窓口へお願いします。</p></section>
</aside></div><p class="info-updated">2026年9月26日 作成 ／ 2026年11月28日 更新</p>'''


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
        'じもとくらべの運営者情報。制度の調べ方、生成AIの使い方、情報の見直し、広告方針とお問い合わせについて。'),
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
