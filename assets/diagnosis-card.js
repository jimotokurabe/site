/* 春日井市・小牧市の支援診断。入力は端末の中だけで使い、送信も保存もしない。 */
(() => {
  'use strict';
  const D = JSON.parse(document.getElementById('dg-data').textContent);
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const track = (name, arg) => { try { window.jkAnalytics && window.jkAnalytics[name](arg); } catch (_) {} };
  const names = k => D[k].rows.concat(D[k].extra).map(x => x.name);
  const quote = a => a.map(x => '「' + x + '」').join('、');
  function pick(c, age, st) {
    const out = [];
    for (const r of D[c].rows) {
      if (r.min && age < r.min) continue;
      if (r.max && age > r.max) continue;
      let tag = r.confirm ? '条件の一部は要確認' : '';
      if (r.henno) { if (st === 'worry') continue; if (st === 'plan') tag = '返納すると対象'; }
      out.push({r, tag});
    }
    return out;
  }
  function diff(c) {
    const o = c === 'kasugai' ? 'komaki' : 'kasugai';
    const A = names(c), B = names(o);
    const onlyA = A.filter(x => !B.includes(x)), onlyB = B.filter(x => !A.includes(x));
    const common = A.filter(x => B.includes(x));
    const part = (city, list) => list.length ? `${city}だけにある制度（${list.length}件）：${quote(list)}。` : `${city}だけにある制度はありません。`;
    return `${D[c].name}の記録は${A.length}件、${D[o].name}は${B.length}件です。` + part(D[c].name, onlyA) + part(D[o].name, onlyB) +
      (common.length ? `同じ名前の制度は${common.length}件です。` : '') + '制度名で数えた件数で、内容の良しあしを比べるものではありません。';
  }
  function render() {
    const c = $('dg-city').value, age = +$('dg-age').value, st = $('dg-st').value;
    const o = c === 'kasugai' ? 'komaki' : 'kasugai';
    const rows = pick(c, age, st), n = rows.length, name = D[c].name;
    let h = `<h2>${esc(name)}で、この条件で受けられる支援 <span class="dg-count">${n}件</span></h2><p class="dg-sub">${esc($('dg-age').selectedOptions[0].text)}・${esc($('dg-st').selectedOptions[0].text)}</p>`;
    if (!n) h += '<div class="dg-empty">この条件に当てはまる制度は、記録の中にありませんでした。</div>';
    for (const {r, tag} of rows)
      h += `<div class="dg-row"><h3>${esc(r.name)}${tag ? `<span class="dg-tag">${esc(tag)}</span>` : ''}</h3><dl><dt>条件</dt><dd>${esc(r.cond)}</dd><dt>内容</dt><dd>${esc(r.body)}</dd></dl><p class="dg-meta">出典：<a href="${esc(r.url)}">${esc(r.src)}</a>／確認日 ${esc(r.checked)}</p></div>`;
    for (const x of D[c].extra)
      h += `<div class="dg-extra"><strong>ほかの条件で対象になる制度（この3つの入力では判定できません）</strong>${esc(x.name)}：${esc(x.cond)}<p class="dg-meta">出典：<a href="${esc(x.url)}">${esc(x.src)}</a>／確認日 ${esc(x.checked)}</p></div>`;
    h += `<p class="dg-diff">${esc(diff(c))} <a href="../${esc(D[o].page)}" data-diagnosis-neighbor>${esc(D[o].name)}のページを見る</a></p>`;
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
