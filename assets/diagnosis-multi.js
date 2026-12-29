/* 市町で受けられる支援の診断（10自治体の設計見本）。入力は端末の中だけで使い、送信も保存もしない。 */
(() => {
  'use strict';
  const D = JSON.parse(document.getElementById('dg-data').textContent);
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const track = (name, arg) => { try { window.jkAnalytics && window.jkAnalytics[name](arg); } catch (_) {} };
  const names = c => c.rows.concat(c.extra).map(x => x.name);
  const quote = a => a.map(x => '「' + x + '」').join('、');
  const ageOk = (r, age) => !(r.min && age < r.min) && !(r.max && age > r.max);
  // 年齢・返納の条件に合う制度を選ぶ。tools/diagnosis_multi.py の count() と同じ判定。
  function pick(c, age, st) {
    const out = [];
    for (const r of c.rows) {
      let tag = r.confirm ? '条件の一部は要確認' : '';
      if (r.or_henno) {
        if (!ageOk(r, age)) { if (st === 'worry') continue; if (st === 'plan') tag = '返納すると対象'; }
      } else {
        if (!ageOk(r, age)) continue;
        if (r.henno) { if (st === 'worry') continue; if (st === 'plan') tag = '返納すると対象'; }
      }
      out.push({r, tag});
    }
    return out;
  }
  function diff(c) {
    const n = c.neighbor, A = names(c), B = n.names;
    const onlyA = A.filter(x => !B.includes(x)), onlyB = B.filter(x => !A.includes(x));
    const common = A.filter(x => B.includes(x));
    const part = (city, list) => list.length ? `${city}だけにある制度（${list.length}件）：${quote(list)}。` : `${city}だけにある制度はありません。`;
    return `${c.name}の記録は${A.length}件、${n.name}は${B.length}件です。` + part(c.name, onlyA) + part(n.name, onlyB) +
      (common.length ? `同じ名前の制度は${common.length}件です。` : '') + '制度名で数えた件数で、内容の良しあしを比べるものではありません。';
  }
  // 結果が0件のときの文。記録がそもそも無いのか、年代・状況が条件に合わないのかで言い分けて、推測では埋めない。
  function empty(c) {
    if (!c.rows.length && !c.extra.length)
      return `${esc(c.name)}は、公式ページで確かめた制度の記録が、いまのところありません（記載なし）。制度が無いという意味ではありません。市町の窓口か公式ページで確かめてください。`;
    if (!c.rows.length)
      return `${esc(c.name)}で年代・状況から判定できる制度の記録は、ありません（記載なし）。下の「ほかの条件で対象になる制度」を見てください。`;
    const mins = c.rows.map(r => r.min).filter(Boolean);
    const lowest = mins.length ? Math.min(...mins) : 0;
    return `この年代・状況で当てはまる制度は、記録の中にありませんでした。` +
      (lowest ? `記録している制度は、${lowest}歳以上などの条件があります。年代や状況を変えると、当てはまる制度が出ることがあります。` : '年代や状況を変えると、当てはまる制度が出ることがあります。');
  }
  function render() {
    const c = D[$('dg-city').value], age = +$('dg-age').value, st = $('dg-st').value;
    const rows = pick(c, age, st), n = rows.length, name = c.name;
    let h = `<h2>${esc(name)}で、この条件で受けられる支援 <span class="dg-count">${n}件</span></h2><p class="dg-sub">${esc($('dg-age').selectedOptions[0].text)}・${esc($('dg-st').selectedOptions[0].text)}</p>`;
    if (!n) h += `<div class="dg-empty"><strong>公式で要確認</strong><br>${empty(c)} 記録は網羅的ではないため、公式ページや窓口で対象となる支援を確認してください。</div>`;
    if (c.unverified) h += `<div class="dg-empty"><strong>公式で要確認</strong><br>条件や出典を判断できない記録は件数に含めていません。公式ページや窓口でご確認ください。</div>`;
    for (const {r, tag} of rows)
      h += `<div class="dg-row"><h3>${esc(r.name)}${tag ? `<span class="dg-tag">${esc(tag)}</span>` : ''}</h3><dl><dt>条件</dt><dd>${esc(r.cond)}</dd><dt>内容</dt><dd>${esc(r.body)}</dd></dl><p class="dg-meta">出典：<a href="${esc(r.url)}">${esc(r.src)}</a>／確認日 ${esc(r.checked)}</p></div>`;
    for (const x of c.extra)
      h += `<div class="dg-extra"><strong>ほかの条件で対象になる制度（この3つの入力では判定できません）</strong>${esc(x.name)}：${esc(x.cond)}<p class="dg-meta">出典：<a href="${esc(x.url)}">${esc(x.src)}</a>／確認日 ${esc(x.checked)}</p></div>`;
    h += `<p class="dg-diff">${esc(diff(c))} <a href="../${esc(c.neighbor.page)}" data-diagnosis-neighbor>${esc(c.neighbor.name)}のページを見る</a></p>`;
    const share = `${name}で受けられる支援は${n}件でした`;
    h += `<div class="dg-share"><p id="dg-sharetext">${esc(share)}</p><button type="button" id="dg-copy">この1行をコピー</button><span id="dg-copied" role="status"></span></div>`;
    $('dg-card').innerHTML = h;
    $('dg-copy').onclick = async () => {
      try { await navigator.clipboard.writeText(share); } catch (_) {
        const t = document.createElement('textarea'); t.value = share; document.body.append(t); t.select();
        try { document.execCommand('copy'); } catch (_) {} t.remove();
      }
      $('dg-copied').textContent = 'コピーしました';
      track('diagnosisShareCopy');
    };
  }
  $('dg-pages').innerHTML = Object.keys(D).map(k => `<a href="../${esc(D[k].page)}">${esc(D[k].name)}の返納特典・移動支援ページ</a>`).join('　');
  const q = new URLSearchParams(location.search).get('city');
  if (D[q]) $('dg-city').value = q;
  [['dg-city', 'city'], ['dg-age', 'age'], ['dg-st', 'status']].forEach(([id, field]) =>
    $(id).addEventListener('change', () => { render(); track('diagnosisSelect', field); }));
  render();
  track('diagnosisView');
})();
