(() => {
  'use strict';

  const ageRanges = [[0, 64], [65, 69], [70, 74], [75, Infinity]];

  function evaluate(rule, answers) {
    const range = ageRanges[answers.age];
    if (rule.age && range && range[1] < rule.age) return 'unlikely';
    // 返す予定 is assessed for after the return. The second care answer
    // combines no certification and uncertainty, so it cannot rule care out.
    if (rule.returned && answers.license === 2) return 'unlikely';
    if (rule.care || (rule.certified && answers.care !== 0) || (rule.age && (!range || range[0] < rule.age)) ||
        (rule.returned && answers.license === undefined)) return 'check';
    return rule.age || rule.returned || rule.certified ? 'possible' : 'check';
  }

  function summarize(rules, answers) {
    const results = rules.map(rule => evaluate(rule, answers));
    if (results.includes('possible')) return 'possible';
    if (results.length && results.every(result => result === 'unlikely')) return 'unlikely';
    return 'check';
  }

  if (typeof module === 'object' && module.exports) {
    module.exports = {evaluate, summarize};
    return;
  }

  const form = document.querySelector('.quickcheck');
  if (!form) return;
  const labels = {possible: '使えそうな支援あり', check: '条件を確認', unlikely: '条件が合わない見込み'};
  const buttons = [...form.querySelectorAll('[data-question]')];
  const targets = [...document.querySelectorAll('[data-quickcheck-rules], [data-quickcheck-program]')].map(node => ({
    node, rules: JSON.parse(node.dataset.quickcheckRules ?? node.dataset.quickcheckProgram),
    label: document.createElement('small')
  }));
  for (const {node, label} of targets) {
    label.className = 'quickcheck-label';
    label.hidden = true;
    const programHeading = node.hasAttribute('data-quickcheck-program') && node.querySelector('h3');
    if (programHeading) programHeading.after(label);
    else node.append(label);
  }
  const feedback = form.querySelector('[role="status"]');
  let answers = {};

  function update() {
    const active = Object.keys(answers).length > 0;
    const counts = {possible: 0, check: 0, unlikely: 0};
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(answers[button.dataset.question] === Number(button.dataset.answer)));
    }
    for (const {node, rules, label} of targets) {
      const result = summarize(rules, answers);
      label.hidden = !active;
      if (active) {
        node.dataset.quickcheckResult = result;
        label.textContent = labels[result];
        if (node.hasAttribute('data-quickcheck-rules')) counts[result]++;
      } else {
        delete node.dataset.quickcheckResult;
        label.textContent = '';
      }
    }
    feedback.textContent = active
      ? `使えそうな支援がある欄 ${counts.possible}、条件を確認する欄 ${counts.check}、条件が合わない見込みの欄 ${counts.unlikely}。` +
        (answers.license === 1 ? '免許は返納した後の条件で見ています。' : '')
      : '選択を解除しました。';
  }

  for (const button of buttons) {
    button.addEventListener('click', () => {
      answers[button.dataset.question] = Number(button.dataset.answer);
      update();
      window.jkAnalytics?.quickcheckUsed?.();
    });
  }
  form.querySelector('[data-quickcheck-reset]').addEventListener('click', () => {
    answers = {};
    update();
  });
  form.hidden = false;
})();
