/** Home dashboard: subjects, overall progress, and data management. */
(function () {
  'use strict'; const { App } = window; const root = App.qs('#app');
  document.addEventListener('DOMContentLoaded', init);
  async function init() {
    App.initTheme();
    const revisionLink = App.qs('#revision-link');
    revisionLink.addEventListener('click', (event) => {
      event.preventDefault();
      window.location.assign(revisionLink.href);
    });
    const toggle = App.qs('#theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => {
      toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    });
    bindReportDownload();
    App.showLoading(root, 'Loading subjects…');
    try { const [site, papers, raw] = await Promise.all([App.applyBranding(), App.loadPapersList(), App.loadSubjects()]); render(site, App.normaliseSubjects(raw, papers), papers); } catch (err) { App.showError(root, 'Could not load practice papers', err.message); }
    App.finishStartup();
  }
  function render(site, subjects, papers) {
    const overall = App.getOverallProgress(papers); root.innerHTML = '';
    root.appendChild(summary([[`${overall.completed}/${overall.total}`, 'Papers completed'], [overall.completed ? `${overall.avg}%` : '—', 'Average score'], [overall.bestPaper ? `${overall.bestPaper.pct}%` : '—', 'Best score'], [overall.bestPaper ? overall.bestPaper.title : '—', 'Best paper']]));
    root.appendChild(App.el('div', { className: 'section-header' }, App.el('h2', { className: 'section-title' }, 'Choose a subject'), App.el('span', { className: 'text-muted' }, `${subjects.length} subjects`)));
    const grid = App.el('div', { className: 'subjects-grid' }); subjects.forEach((s) => grid.appendChild(subjectCard(s, papers.filter((p) => App.subjectIdFor(p, subjects) === s.id)))); root.appendChild(grid);
    root.appendChild(footer());
  }
  function summary(stats) { const wrap = App.el('div', { className: 'summary-strip glass' }); stats.forEach(([v, l]) => wrap.appendChild(App.el('div', { className: 'summary-stat' }, App.el('span', { className: 'summary-stat-value' }, v), App.el('span', { className: 'summary-stat-label' }, l)))); return wrap; }
  function bindReportDownload() {
    const link = App.qs('#download-result-link');
    const modal = App.qs('#no-result-modal');
    if (!link || !modal) return;

    let lastFocused = null;
    const closeModal = () => {
      modal.hidden = true;
      document.body.classList.remove('classic-modal-open');
      if (lastFocused && typeof lastFocused.focus === 'function') lastFocused.focus();
    };
    const openModal = () => {
      lastFocused = document.activeElement;
      modal.hidden = false;
      document.body.classList.add('classic-modal-open');
      requestAnimationFrame(() => App.qs('#no-result-close')?.focus());
    };

    link.addEventListener('click', (event) => {
      event.preventDefault();
      const store = App.loadStore();
      const hasCompleted = Object.values(store).some((state) =>
        state && typeof state === 'object' &&
        state.status === 'submitted' &&
        (state.percentage !== undefined || state.score !== undefined)
      );
      if (!hasCompleted) openModal();
      else window.location.assign(link.href);
    });

    App.qs('#no-result-close')?.addEventListener('click', closeModal);
    App.qs('#no-result-close-icon')?.addEventListener('click', closeModal);
    modal.addEventListener('click', (event) => {
      if (event.target === modal) closeModal();
    });
    App.qs('#start-practising')?.addEventListener('click', () => {
      closeModal();
      App.qs('#app')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && !modal.hidden) closeModal();
      if (event.key === 'Tab' && !modal.hidden) {
        const controls = [...modal.querySelectorAll('button, a[href]')].filter((element) => !element.disabled);
        if (!controls.length) return;
        const first = controls[0];
        const last = controls[controls.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      }
    });
  }
  function subjectCard(s, papers) {
    const practicePapers = papers.filter((p) => p.contentMode !== 'EXTERNAL_SOURCE' && p.file);
    const sourceLinks = papers.filter((p) => p.contentMode === 'EXTERNAL_SOURCE').length;
    const done = practicePapers.filter((p) => App.getPaperState(p.id)?.status === 'submitted');
    const avg = done.length ? Math.round(done.reduce((n,p) => n + (App.getPaperState(p.id).percentage || 0), 0) / done.length * 10) / 10 : null;
    const cardHref = s.href || `subject.html?subject=${encodeURIComponent(s.id)}`;
    const isStaticPage = Boolean(s.href);
    const hasContent = papers.length > 0;
    const card = App.el((hasContent || isStaticPage) ? 'a' : 'div', { className: `subject-card glass${hasContent || isStaticPage ? '' : ' is-empty'}`, ...(hasContent || isStaticPage ? { href: cardHref } : {}) });
    card.append(
      App.el('div', { className: 'subject-icon' }, s.icon || '📚'),
      App.el('div', { className: 'card-title' }, s.title),
      App.el('p', { className: 'subject-description' }, s.description || 'Practice papers'),
      App.el('div', { className: 'subject-card-stats' }, hasContent ? [
        practicePapers.length ? `${practicePapers.length} practice papers · ${done.length} completed${avg === null ? '' : ` · ${avg}% average`}` : '',
        sourceLinks ? `${sourceLinks} PYQ source links (external)` : ''
      ].filter(Boolean).join(' · ') : (isStaticPage ? 'Dedicated roadmap' : 'Coming soon'))
    );
    return card;
  }
  function footer() {
    const f = App.el('footer', { className: 'home-footer' });
    const reset = App.el('button', { className: 'btn btn-danger btn-sm reset-data-btn' }, '🗑 Reset All Data');
    reset.onclick = () => {
      if (confirm('Reset all progress and settings? This cannot be undone.')) {
        App.resetAll();
        location.reload();
      }
    };
    const contact = App.el('a', {
      className: 'btn btn-sm signature-contact-btn',
      href: 'contact.html',
      'aria-label': 'Contact Developer',
    }, App.el('span', { 'aria-hidden': 'true' }, '✉'), 'CONTACT DEVELOPER');
    const actions = App.el('div', { className: 'signature-footer-actions' }, reset, contact);
    App.setSignatureFooter(f, [actions]);
    return f;
  }
})();
