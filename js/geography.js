/** Geography hub: reads the existing paper results without changing them. */
(function () {
  'use strict';
  document.addEventListener('DOMContentLoaded', async () => {
    App.initTheme();
    const toggle = document.getElementById('theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => { toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙'; });
    App.applyBranding().catch(console.error);
    const target = document.getElementById('geography-stats');
    try {
      const papers = (await App.loadPapersList()).filter(p => p.subject === 'geography' && p.file && p.contentMode !== 'EXTERNAL_SOURCE');
      const results = papers.map(paper => ({ paper, state: App.getPaperState(paper.id) })).filter(item => item.state?.status === 'submitted');
      const totals = results.reduce((sum, { state }) => {
        sum.correct += Number(state.correct) || 0;
        sum.wrong += Number(state.wrong) || 0;
        return sum;
      }, { correct: 0, wrong: 0 });
      const attempted = totals.correct + totals.wrong;
      let bookmarks = [];
      try { bookmarks = JSON.parse(localStorage.getItem('lakshya_geography_bookmarks') || '[]'); } catch (error) { bookmarks = []; }
      const summary = App.el('div', { className: 'summary-strip glass' });
      [[results.length + '/' + papers.length, 'Papers completed'], [attempted, 'Questions attempted'], [attempted ? Math.round(totals.correct / attempted * 100) + '%' : '—', 'Accuracy'], [bookmarks.length, 'Bookmarked locations']].forEach(([value, label]) => {
        summary.appendChild(App.el('div', { className: 'summary-stat' }, App.el('span', { className: 'summary-stat-value' }, String(value)), App.el('span', { className: 'summary-stat-label' }, label)));
      });
      const list = App.el('div', { className: 'subjects-grid' });
      if (!results.length) list.appendChild(App.el('p', { className: 'text-muted' }, 'No geography papers submitted yet. Complete a paper to build your progress history.'));
      results.forEach(({ paper, state }) => {
        const count = (Number(state.correct) || 0) + (Number(state.wrong) || 0);
        const accuracy = count ? Math.round(Number(state.correct) / count * 100) + '% accuracy' : 'No answers attempted';
        list.appendChild(App.el('a', { className: 'subject-card glass', href: 'result.html?paper=' + encodeURIComponent(paper.id) }, App.el('div', { className: 'card-title' }, paper.title), App.el('p', { className: 'subject-description' }, accuracy + ' · View result and answer review')));
      });
      target.replaceChildren(summary, list);
    } catch (error) {
      console.error(error);
      target.textContent = 'Could not load geography progress. Please refresh or try again later.';
    }
  });
})();
