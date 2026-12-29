(function () {
  'use strict';
  const { App } = window;
  const STORAGE_KEY = 'lakshya_military_mottos_v1';
  let data = null;
  let questions = [];
  let progress = loadProgress();
  let activeTab = 'instant';
  let instantIndex = 0;
  let instantAnswered = false;
  let flashDirection = 'forward';
  let flashIndex = 0;
  let flashRevealed = false;

  function defaultProgress() {
    return { entries: {}, practised: 0, correct: 0, incorrect: 0, bookmarks: [], testHistory: [] };
  }
  function loadProgress() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
      return saved ? { ...defaultProgress(), ...saved } : defaultProgress();
    } catch {
      return defaultProgress();
    }
  }
  function saveProgress() { localStorage.setItem(STORAGE_KEY, JSON.stringify(progress)); }
  function shuffle(items) {
    const copy = [...items];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }
  function recordAttempt(entryId, correct) {
    const meta = progress.entries[entryId] || { seen: 0, correct: 0, incorrect: 0, recalls: 0, status: 'unseen', nextReview: null };
    meta.seen += 1;
    progress.practised += 1;
    if (correct) {
      meta.correct += 1;
      meta.recalls += 1;
      meta.status = meta.recalls >= 3 ? 'mastered' : 'learning';
      const days = [1, 3, 7, 14, 30][Math.min(meta.recalls - 1, 4)];
      meta.nextReview = new Date(Date.now() + days * 86400000).toISOString();
      progress.correct += 1;
    } else {
      meta.incorrect += 1;
      meta.status = 'revision';
      meta.recalls = 0;
      meta.nextReview = new Date(Date.now() + 86400000).toISOString();
      progress.incorrect += 1;
    }
    progress.entries[entryId] = meta;
    saveProgress();
  }
  async function init() {
    App.initTheme();
    App.applyBranding().catch(() => {});
    const toggle = App.qs('#theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => {
      toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    });
    try {
      data = await fetch('data/military-mottos-war-cries.json').then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json();
      });
      const usable = data.entries.filter((entry) => entry.motto);
      questions = shuffle(usable.flatMap((entry) => [
        { entryId: entry.id, type: 'Motto Identification', entry, question: `Which motto is associated with ${entry.name}?`, correct: entry.motto, options: shuffle([entry.motto, ...shuffle(usable.filter((item) => item.id !== entry.id).slice(0, 20).map((item) => item.motto)).slice(0, 3)]), explanation: `The official or verified classification for ${entry.name} is ${entry.motto}: ${entry.meaning}.` },
        { entryId: entry.id, type: 'Meaning Identification', entry, question: `What is the meaning of “${entry.motto}”?`, correct: entry.meaning, options: shuffle([entry.meaning, ...shuffle(usable.filter((item) => item.id !== entry.id).slice(0, 20).map((item) => item.meaning)).slice(0, 3)]), explanation: `“${entry.motto}” means ${entry.meaning}.` }
      ]));
      renderHero();
      bindTabs();
      renderActiveTab();
    } catch (error) {
      App.showError(App.qs('#military-content'), 'Could not load Military Mottos module', error.message);
    }
    App.finishStartup();
  }
  function renderHero() {
    const verifiedFacts = data.entries.filter((entry) => entry.motto).length;
    const practiced = Object.keys(progress.entries).length;
    const mastered = Object.values(progress.entries).filter((entry) => entry.status === 'mastered').length;
    const accuracy = progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0;
    App.qs('#military-hero-stats').innerHTML = `
      <div><strong>${verifiedFacts}</strong><span>Verified facts</span></div>
      <div><strong>${250}</strong><span>Available MCQs</span></div>
      <div><strong>${practiced}</strong><span>Practiced</span></div>
      <div><strong>${mastered}</strong><span>Mastered</span></div>
      <div><strong>${accuracy}%</strong><span>Accuracy</span></div>
      <div><strong>8</strong><span>Timed tests</span></div>`;
  }
  function bindTabs() {
    App.qsAll('.military-tab').forEach((tab) => tab.addEventListener('click', () => {
      App.qsAll('.military-tab').forEach((item) => item.classList.remove('active'));
      tab.classList.add('active');
      activeTab = tab.dataset.tab;
      renderActiveTab();
    }));
  }
  function renderActiveTab() {
    if (activeTab === 'instant') renderInstant();
    if (activeTab === 'flashcards') renderFlashcards();
    if (activeTab === 'timed') renderTimed();
    if (activeTab === 'revision') renderRevision();
    if (activeTab === 'weak') renderWeak();
  }
  function renderInstant() {
    const root = App.qs('#military-content');
    instantIndex = Math.max(0, Math.min(instantIndex, questions.length - 1));
    instantAnswered = false;
    const question = questions[instantIndex];
    const meta = progress.entries[question.entryId] || { correct: 0, incorrect: 0, status: 'unseen' };
    root.innerHTML = `
      <div class="military-layout">
        <aside class="military-sidebar glass"><h2>Live Learning</h2><div class="military-progress"><span style="width:${Math.round((instantIndex + 1) / questions.length * 100)}%"></span></div>
          <div class="military-sidebar-grid"><div><strong>${progress.practised}</strong><span>Practised</span></div><div><strong>${progress.correct}</strong><span>Correct</span></div><div><strong>${progress.incorrect}</strong><span>Incorrect</span></div><div><strong>${progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0}%</strong><span>Accuracy</span></div></div>
        </aside>
        <article class="military-card glass">
          <div class="military-card-head"><span class="military-chip">${question.type}</span><button class="military-bookmark" id="military-bookmark">${progress.bookmarks.includes(question.entryId) ? '★' : '☆'} Bookmark</button></div>
          <h2>${question.question}</h2>
          <div class="military-options">${question.options.map((option, index) => `<button class="military-option" data-index="${index}"><span class="military-letter">${String.fromCharCode(65 + index)}</span><span>${option}</span></button>`).join('')}</div>
          <div class="military-feedback" id="military-feedback" hidden></div>
          <div class="military-actions"><button class="btn btn-secondary" id="military-prev" ${instantIndex === 0 ? 'disabled' : ''}>← Previous</button><button class="btn btn-ghost" id="military-skip">Skip</button><button class="btn btn-primary" id="military-next" disabled>Next →</button></div>
        </article>
      </div>`;
    App.qsAll('.military-option').forEach((button) => button.addEventListener('click', () => answerInstant(Number(button.dataset.index), question)));
    App.qs('#military-bookmark').addEventListener('click', () => {
      progress.bookmarks = progress.bookmarks.includes(question.entryId) ? progress.bookmarks.filter((id) => id !== question.entryId) : [...progress.bookmarks, question.entryId];
      saveProgress(); renderInstant();
    });
    App.qs('#military-prev').addEventListener('click', () => { instantIndex = Math.max(0, instantIndex - 1); renderInstant(); });
    App.qs('#military-next').addEventListener('click', () => { instantIndex = (instantIndex + 1) % questions.length; renderInstant(); renderHero(); });
    App.qs('#military-skip').addEventListener('click', () => { instantIndex = (instantIndex + 1) % questions.length; renderInstant(); });
  }
  function answerInstant(selectedIndex, question) {
    if (instantAnswered) return;
    instantAnswered = true;
    const correct = question.options[selectedIndex] === question.correct;
    App.qsAll('.military-option').forEach((button, index) => {
      button.disabled = true;
      if (question.options[index] === question.correct) button.classList.add('correct');
      if (index === selectedIndex && !correct) button.classList.add('incorrect');
    });
    recordAttempt(question.entryId, correct);
    const feedback = App.qs('#military-feedback');
    feedback.hidden = false;
    feedback.innerHTML = `<strong>${correct ? 'Correct!' : 'Not quite.'}</strong><p>${question.explanation}</p><p><b>Associated formation:</b> ${question.entry.name}</p>`;
    App.qs('#military-next').disabled = false;
    App.Sound?.play(correct ? 'correct' : 'incorrect');
  }
  function renderFlashcards() {
    const usable = data.entries.filter((entry) => entry.motto);
    const entry = usable[flashIndex % usable.length];
    const front = flashDirection === 'forward' ? entry.name : (entry.warCry || entry.motto);
    const back = flashDirection === 'forward' ? `${entry.motto}${entry.warCry ? ` • War cry: ${entry.warCry}` : ''}` : entry.name;
    App.qs('#military-content').innerHTML = `
      <article class="military-card military-flashcard glass" id="flashcard">
        <span class="military-chip">${flashRevealed ? 'Answer' : 'Question'} • ${flashDirection === 'forward' ? 'Formation → Motto' : 'Motto / War Cry → Formation'}</span>
        <strong>${flashRevealed ? back : front}</strong>
        ${flashRevealed ? `<p>${entry.meaning ? `Meaning: ${entry.meaning}` : 'No disputed or unverified meaning generated.'}</p>` : '<p>Tap to reveal the answer</p>'}
      </article>
      <div class="military-actions"><button class="btn btn-secondary" id="flash-prev">← Previous</button><button class="btn btn-outline" id="flash-direction">${flashDirection === 'forward' ? 'Reverse Direction' : 'Forward Direction'}</button><button class="btn btn-primary" id="flash-next">Next →</button></div>`;
    App.qs('#flashcard').addEventListener('click', () => { flashRevealed = !flashRevealed; renderFlashcards(); });
    App.qs('#flash-prev').addEventListener('click', () => { flashIndex = Math.max(0, flashIndex - 1); flashRevealed = false; renderFlashcards(); });
    App.qs('#flash-next').addEventListener('click', () => { flashIndex = (flashIndex + 1) % usable.length; flashRevealed = false; renderFlashcards(); });
    App.qs('#flash-direction').addEventListener('click', () => { flashDirection = flashDirection === 'forward' ? 'reverse' : 'forward'; flashRevealed = false; renderFlashcards(); });
  }
  function renderTimed() {
    const tests = [
      ['military-mottos-quick','Quick Revision Test','15 questions · 8 minutes'],
      ['military-mottos-armed-capf','Armed Forces & CAPFs Test','25 questions · 15 minutes'],
      ['military-mottos-regiments','Regimental Mottos Test','25 questions · 15 minutes'],
      ['military-mottos-war-cries','War Cries Challenge','25 questions · 15 minutes'],
      ['military-mottos-special-corps','Special Forces & Army Corps Test','25 questions · 15 minutes'],
      ['military-mottos-advanced','Advanced Statement-Based Test','30 questions · 20 minutes'],
      ['military-mottos-mixed','Mixed Defence Knowledge Test','50 questions · 30 minutes'],
      ['military-mottos-master','Military Mottos Master Test','100 questions · 60 minutes']
    ];
    App.qs('#military-content').innerHTML = `<div class="military-timed-grid">${tests.map(([id,title,details]) => `<button class="timed-card glass" data-paper="${id}"><strong>${title}</strong><span>${details}</span><em>Start test →</em></button>`).join('')}</div>`;
    App.qsAll('.timed-card').forEach((card) => card.addEventListener('click', () => { window.location.href = `test.html?paper=${card.dataset.paper}&timed=1`; }));
  }
  function renderRevision() {
    App.qs('#military-content').innerHTML = `
      <section class="military-panel glass"><div class="revision-controls"><input id="military-search" type="search" placeholder="Search formation, motto, war cry or role"><select id="military-filter"><option value="All">All categories</option><option>Armed Forces</option><option>CAPF</option><option>Regiment</option><option>Special Force</option><option>Army Corps</option></select></div><div id="military-results"></div></section>`;
    const search = App.qs('#military-search');
    const filter = App.qs('#military-filter');
    const render = () => {
      const term = search.value.trim().toLowerCase();
      const category = filter.value;
      const entries = data.entries.filter((entry) => (category === 'All' || entry.category === category) && JSON.stringify(entry).toLowerCase().includes(term));
      App.qs('#military-results').innerHTML = `<div class="revision-table-wrap"><table class="revision-table"><thead><tr><th>Formation</th><th>Category</th><th>Motto</th><th>Meaning</th><th>War Cry</th><th>Status</th><th>Source</th></tr></thead><tbody>${entries.map((entry) => `<tr><td>${entry.name}</td><td>${entry.category}</td><td>${entry.motto || '—'}</td><td>${entry.meaning || '—'}</td><td>${entry.warCry || '—'}</td><td>${entry.verificationStatus}</td><td><a href="${entry.sourceUrl}" target="_blank" rel="noopener noreferrer">Official source</a></td></tr>`).join('')}</tbody></table></div>`;
    };
    search.addEventListener('input', render);
    filter.addEventListener('change', render);
    render();
  }
  function renderWeak() {
    const weak = Object.entries(progress.entries).filter(([, meta]) => meta.status === 'revision').map(([id]) => data.entries.find((entry) => entry.id === id)).filter(Boolean);
    const unattempted = data.entries.filter((entry) => entry.motto && !progress.entries[entry.id]).slice(0, 12);
    App.qs('#military-content').innerHTML = `
      <div class="military-weak-grid"><section class="weak-card glass"><h2>Weak Mottos &amp; War Cries</h2><p>${weak.length ? 'Facts currently flagged for revision.' : 'No incorrect facts yet. Start instant learning to build weak-topic data.'}</p><div class="weak-chip-list">${weak.length ? weak.map((entry) => `<span>${entry.name}</span>`).join('') : '<span>No weak facts</span>'}</div></section>
      <section class="weak-card glass"><h2>Unattempted Categories</h2><p>Suggested spaced review intervals: 1, 3, 7, 14 and 30 days.</p><div class="weak-chip-list">${unattempted.map((entry) => `<span>${entry.name}</span>`).join('')}</div><a class="btn btn-primary btn-sm" href="revision.html?module=military-mottos-war-cries-revision">Open Revision Notes</a></section></div>`;
  }
  init();
})();
