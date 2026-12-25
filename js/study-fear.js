/* Study & Fear: bilingual glossary and instant-feedback practice. */
(function () {
  'use strict'; const { App } = window; const root = document.querySelector('#study-fear-root'); let terms = [], questions = [], section = 'Phobia', subsection = 'all', mode = 'learn', mixedQuiz = false, wrong = [], run = [], index = 0, score = 0;
  document.addEventListener('DOMContentLoaded', init);
  async function init() {
    App.initTheme(); const toggle = document.querySelector('#theme-toggle'); toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙'; toggle.onclick = () => toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    try { const [site, loadedTerms, bank] = await Promise.all([App.applyBranding(), App.fetchJSON('data/study-fear/terms.json'), App.fetchJSON('data/study-fear/mcqs.json')]); terms = loadedTerms; questions = bank.sections[0].questions; document.title = `Study & Fear – ${site.name}`; render(); } catch (error) { App.showError(root, 'Could not load Study & Fear', error.message); } finally { App.finishStartup(); }
  }
  const matches = () => terms.filter((item) => item.section === section && (subsection === 'all' || item.subsection === subsection));
  function tab(label) { const button = App.el('button', { className: `sf-tab${!mixedQuiz && section === label ? ' is-active' : ''}` }, label); button.onclick = () => { section = label; subsection = 'all'; mixedQuiz = false; wrong = []; render(); }; return button; }
  function testCard(title, subtitle, paperId, icon) {
    const card = App.el('article', { className: 'glass sf-test-card' },
      App.el('div', { className: 'subject-icon' }, icon),
      App.el('div', { className: 'sf-test-copy' },
        App.el('h3', {}, title),
        App.el('p', { className: 'text-muted' }, subtitle)
      ),
      App.el('a', { className: 'btn btn-primary', href: `test.html?paper=${encodeURIComponent(paperId)}` }, 'Open 100-question test')
    );
    return card;
  }
  function render() { root.replaceChildren(App.el('nav', { className: 'breadcrumb' }, App.el('a', { href: 'index.html' }, 'Home'), App.el('span', {}, '›'), App.el('span', {}, 'Study & Fear')),
    App.el('section', { className: 'subject-hero sf-hero' }, App.el('span', { className: 'subject-icon' }, '🧠'), App.el('div', {}, App.el('h1', {}, 'Study & Fear'), App.el('p', {}, '260 bilingual terms · 520 instant-feedback practice questions'))),
    App.el('section', { className: 'sf-test-section', 'aria-labelledby': 'sf-test-heading' },
      App.el('h2', { id: 'sf-test-heading', className: 'section-title' }, 'Examination Tests'),
      App.el('p', { className: 'text-muted' }, 'Three independent 100-question exams with +1 marks, −0.25 negative marking and detailed answer analysis.'),
      App.el('div', { className: 'sf-test-grid' },
        testCard('Phobias', 'Names of Fears', 'study-fear-phobias-100', '😨'),
        testCard('Philias', 'Names of Interests and Attractions', 'study-fear-philias-100', '📚'),
        testCard('Branches of Study', 'Scientific and Academic Terms', 'study-fear-branches-100', '🔬')
      )
    ),
    App.el('div', { className: 'sf-tabs', role: 'tablist' }, tab('Phobia'), tab('Philia'), tab('Studies')), controls(), mode === 'learn' ? learn() : practice()); }
  function controls() { const select = App.el('select', { className: 'sf-select', 'aria-label': 'Filter subsection' }, new Option(mixedQuiz ? 'All topics (mixed)' : 'All subsections', 'all')); [...new Set(terms.filter((item) => item.section === section).map((item) => item.subsection))].forEach((name) => select.add(new Option(name, name))); select.value = subsection; select.disabled = mixedQuiz; select.onchange = () => { subsection = select.value; wrong = []; render(); }; const learnButton = App.el('button', { className: `btn ${mode === 'learn' ? 'btn-primary' : 'btn-outline'}` }, 'Learn'); learnButton.onclick = () => { mode = 'learn'; mixedQuiz = false; render(); }; const practiceButton = App.el('button', { className: `btn ${mode === 'practice' ? 'btn-primary' : 'btn-outline'}` }, 'Practice'); practiceButton.onclick = () => { mode = 'practice'; mixedQuiz = false; begin(false); }; const mixedButton = App.el('button', { className: 'btn btn-outline' }, 'Mixed quiz'); mixedButton.onclick = () => { mode = 'practice'; subsection = 'all'; mixedQuiz = true; begin(false); }; return App.el('div', { className: 'sf-controls' }, select, learnButton, practiceButton, mixedButton); }
  function learn() { const search = App.el('input', { type: 'search', className: 'sf-search', placeholder: 'Search term or meaning…', 'aria-label': 'Search Study & Fear terms' }); const grid = App.el('div', { className: 'sf-term-grid' }); const draw = () => { const q = search.value.trim().toLowerCase(); grid.replaceChildren(...matches().filter((item) => !q || `${item.term} ${item.english_meaning} ${item.hindi_meaning}`.toLowerCase().includes(q)).map((item) => App.el('article', { className: 'glass sf-term' }, App.el('small', {}, item.subsection), App.el('h3', {}, item.term), App.el('p', {}, item.english_meaning), App.el('p', { className: 'sf-hindi' }, item.hindi_meaning)))); }; search.oninput = draw; draw(); return App.el('section', {}, search, App.el('p', { className: 'text-muted sf-count' }, `${matches().length} terms`), grid); }
  function begin(retry) { const ids = new Set(retry ? wrong : (mixedQuiz ? questions.map((q) => q.id) : matches().map((item) => item.id))); run = questions.filter((q) => retry ? ids.has(q.id) : (mixedQuiz ? ids.has(q.id) : ids.has(q.termId))); run.sort(() => Math.random() - .5); index = score = 0; wrong = []; render(); }
  function practice() { if (!run.length || index >= run.length) { const done = run.length > 0; if (done) App.savePaperState('study-fear-practice', { status: 'submitted', score, total: run.length, percentage: Math.round(score / run.length * 100), completedAt: new Date().toISOString() }); return App.el('section', { className: 'glass sf-quiz sf-empty' }, App.el('h2', {}, done ? `Score: ${score}/${run.length}` : 'Ready to practise?'), App.el('p', {}, done ? `${wrong.length} question${wrong.length === 1 ? '' : 's'} to revisit.` : `Mixed questions from ${mixedQuiz ? 'all three sections' : (subsection === 'all' ? `all ${section} subsections` : subsection)}.`), App.el('button', { className: 'btn btn-primary', onclick: () => begin(false) }, 'Start topic practice'), wrong.length ? App.el('button', { className: 'btn btn-outline', onclick: () => begin(true) }, `Retry wrong answers (${wrong.length})`) : ''); }
    const q = run[index], card = App.el('section', { className: 'glass sf-quiz' }, App.el('p', { className: 'text-muted' }, `${q.topic} · ${q.subtopic} · ${index + 1}/${run.length}`), App.el('h2', { className: 'sf-question' }), App.el('div', { className: 'sf-options' })); card.querySelector('h2').innerHTML = q.q; q.options.forEach((option, optionIndex) => { const b = App.el('button', { className: 'sf-option' }, option); b.onclick = () => answer(q, optionIndex, b, card); card.querySelector('.sf-options').append(b); }); return card; }
  function answer(q, selected, button, card) { card.querySelectorAll('.sf-option').forEach((b, i) => { b.disabled = true; if (i === q.answer) b.classList.add('is-correct'); }); const correct = selected === q.answer; if (!correct) { button.classList.add('is-wrong'); wrong.push(q.id); } else score++; const feedback = App.el('div', { className: `sf-feedback ${correct ? 'correct' : 'wrong'}` }); feedback.innerHTML = `${correct ? 'Correct.' : 'Not quite.'} ${q.explanation}`; const next = App.el('button', { className: 'btn btn-primary' }, index + 1 === run.length ? 'See score' : 'Next question'); next.onclick = () => { index++; render(); }; card.append(feedback, next); }
})();
