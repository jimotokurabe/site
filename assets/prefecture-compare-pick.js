(() => {
  'use strict';
  const root = document.querySelector('[data-compare-pick]');
  const comparison = document.querySelector('.pref-comparison');
  if (!root || !comparison) return;
  const unit = root.dataset.municipalUnit || '市区町村';
  const selects = [...root.querySelectorAll('[data-compare-select]')];
  const status = root.querySelector('#compare-pick-status');
  const result = root.querySelector('#compare-pick-result');
  const groups = [...comparison.querySelectorAll('[data-comparison-kind]')];
  const hint = '2つ以上選ぶと、ここに並べて表示します。';

  const text = (tag, value, className) => {
    const node = document.createElement(tag);
    node.textContent = value;
    if (className) node.className = className;
    return node;
  };
  const rowsFor = (group, slug) => [...group.querySelectorAll('[data-comparison-row]')].filter(row => row.dataset.city === slug);

  // 比較表の行の中身（金額・対象・確認日・出典）をそのまま写す。ここで数字や文章は作らない。
  function cell(row) {
    const box = document.createElement('div');
    box.className = 'compare-pick-item';
    const th = row.querySelector('th');
    const state = th && th.querySelector('.comparison-state');
    const [money, conditions, detail] = [...row.querySelectorAll('td')];
    if (state) box.append(text('p', state.textContent, 'compare-pick-state'));
    [money, conditions, detail].forEach((td, i) => {
      if (!td) return;
      const part = document.createElement('div');
      part.className = 'compare-pick-part';
      part.append(text('h5', ['支援内容・金額', '対象・条件・期限', '確認日・詳細・出典'][i]));
      [...td.childNodes].forEach(node => part.append(node.cloneNode(true)));
      box.append(part);
    });
    return box;
  }

  function render() {
    const picked = [...new Set(selects.map(select => select.value).filter(Boolean))];
    const duplicated = selects.filter(select => select.value).length !== picked.length;
    result.replaceChildren();
    if (picked.length < 2) {
      status.textContent = duplicated ? `同じ${unit}が選ばれています。別の${unit}を選んでください。` : hint;
      return;
    }
    const names = picked.map(slug => selects.map(s => s.querySelector(`option[value="${slug}"]`)).find(Boolean).textContent);
    status.textContent = `${names.join('・')}を並べています。順位・点数はありません。${duplicated ? `同じ${unit}は1つにまとめました。` : ''}`;
    groups.forEach(group => {
      const section = document.createElement('section');
      section.className = 'compare-pick-kind';
      section.append(text('h4', group.querySelector('h3').textContent));
      const grid = document.createElement('div');
      grid.className = 'compare-pick-grid';
      grid.style.setProperty('--compare-cols', String(picked.length));
      picked.forEach((slug, i) => {
        const col = document.createElement('div');
        col.className = 'compare-pick-col';
        const head = text('h5', names[i], 'compare-pick-city');
        col.append(head);
        const rows = rowsFor(group, slug);
        if (!rows.length) col.append(text('p', '掲載記録がありません。制度がないという意味ではありません。', 'compare-pick-state'));
        rows.forEach(row => col.append(cell(row)));
        grid.append(col);
      });
      section.append(grid);
      result.append(section);
    });
  }
  selects.forEach(select => select.addEventListener('change', render));
  root.querySelector('[data-compare-clear]').addEventListener('click', () => {
    selects.forEach(select => { select.value = ''; });
    render();
    selects[0].focus();
  });
  render();
})();
