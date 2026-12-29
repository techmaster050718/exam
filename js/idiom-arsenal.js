(function () {
  'use strict';

  const STORAGE_KEY = 'lakshya_idiom_arsenal_v1';
  const { App } = window;
  let entries = [];
  let questions = [];
  let progress = loadProgress();
  let activeTab = 'instant';
  let categoryFilter = '';
  let instantOrder = [];
  let instantIndex = 0;
  let instantLocked = false;
  let timed = null;

  function defaultProgress() {
    return { words: {}, practised: 0, correct: 0, incorrect: 0, instantIndex: 0, bookmarks: [], testHistory: [], daily: {} };
  }

  function loadProgress() {
    try {
      return { ...defaultProgress(), ...JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') };
    } catch {
      return defaultProgress();
    }
  }

  function saveProgress() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  }

  function shuffle(items) {
    const copy = [...items];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function today() {
    return new Date().toISOString().slice(0, 10);
  }

  function recordAttempt(entryId, correct, skipped = false) {
    const meta = progress.words[entryId] || { recalls: 0, seen: 0, correct: 0, incorrect: 0, status: 'unseen', nextReview: null };
    if (!skipped) meta.seen += 1;
    if (correct) {
      meta.correct += 1;
      meta.recalls += 1;
      meta.status = meta.recalls >= 3 ? 'mastered' : 'learning';
      const days = [1, 3, 7, 14, 30][Math.min(meta.recalls - 1, 4)];
      meta.nextReview = new Date(Date.now() + days * 86400000).toISOString();
    } else if (!skipped) {
      meta.incorrect += 1;
      meta.status = 'revision';
      meta.nextReview = new Date(Date.now() + 86400000).toISOString();
    }
    progress.words[entryId] = meta;
    if (!skipped) {
      progress.practised += 1;
      progress.correct += correct ? 1 : 0;
      progress.incorrect += correct ? 0 : 1;
      progress.daily[today()] = (progress.daily[today()] || 0) + 1;
    }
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
      const [dictionary, bank] = await Promise.all([
        fetch('data/idiom-arsenal.json').then((response) => response.ok ? response.json() : Promise.reject(new Error(`HTTP ${response.status}`))),
        fetch('data/idiom-arsenal-questions.json').then((response) => response.ok ? response.json() : Promise.reject(new Error(`HTTP ${response.status}`))),
      ]);
      entries = dictionary.entries;
      questions = bank.questions;
      instantOrder = shuffle(questions.filter((question) => question.format === 'Direct Meaning' || question.format === 'Contextual Application' || question.format === 'Expression Recall'));
      instantIndex = Math.min(Number(progress.instantIndex || 0), Math.max(0, instantOrder.length - 1));
      renderHero();
      bindTabs();
      renderActive();
    } catch (error) {
      App.showError(App.qs('#idiom-content'), 'Could not load Idiom Arsenal', error.message);
    }
    App.finishStartup();
  }

  function getEntry(id) {
    return entries.find((entry) => entry.id === id);
  }

  function renderHero() {
    const encountered = Object.keys(progress.words).length;
    const mastered = Object.values(progress.words).filter((word) => word.status === 'mastered').length;
    const revision = Object.values(progress.words).filter((word) => word.status === 'revision').length;
    const accuracy = progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0;
    App.qs('#idiom-hero-stats').innerHTML = `
      <div><strong>${entries.length}</strong><span>Expressions</span></div>
      <div><strong>${encountered}</strong><span>Encountered</span></div>
      <div><strong>${mastered}</strong><span>Mastered</span></div>
      <div><strong>${accuracy}%</strong><span>Accuracy</span></div>
      <div><strong>${revision}</strong><span>Revision</span></div>`;
  }

  function bindTabs() {
    App.qsAll('#idiom-tabs .vocab-tab').forEach((tab) => {
      tab.addEventListener('click', () => activateTab(tab.dataset.tab));
    });
  }

  function activateTab(name) {
    activeTab = name;
    App.qsAll('#idiom-tabs .vocab-tab').forEach((tab) => tab.classList.toggle('active', tab.dataset.tab === name));
    renderActive();
  }

  function renderActive() {
    if (activeTab === 'instant') renderInstant();
    if (activeTab === 'timed') renderTimedSetup();
    if (activeTab === 'dictionary') renderDictionary();
    if (activeTab === 'revision') renderRevision();
  }

  function entryMatchesCategory(entry, category) {
    if (!category) return true;
    return entry.category === category || (Array.isArray(entry.categoryTags) && entry.categoryTags.includes(category));
  }

  function getAllCategories() {
    const set = new Set();
    entries.forEach((entry) => {
      if (entry.category) set.add(entry.category);
      if (Array.isArray(entry.categoryTags)) entry.categoryTags.forEach((tag) => set.add(tag));
    });
    return [...set];
  }

  function renderCategoryCards() {
    const categories = getAllCategories();
    return `<div class="idiom-category-grid">${categories.map((category) => {
      const count = entries.filter((entry) => entryMatchesCategory(entry, category)).length;
      return `<button class="idiom-category-card ${categoryFilter === category ? 'active' : ''}" data-category="${category}"><strong>${category}</strong><span>${count} expressions</span></button>`;
    }).join('')}</div>`;
  }

  function renderInstant() {
    let available = instantOrder;
    if (categoryFilter) {
      available = available.filter((question) => {
        if (question.category === categoryFilter) return true;
        const matched = getEntry(question.entryId);
        return matched ? entryMatchesCategory(matched, categoryFilter) : false;
      });
    }
    if (!available.length) available = instantOrder;
    if (!available.length) {
      App.qs('#idiom-content').innerHTML = '<div class="vocab-empty glass">No learning questions are available.</div>';
      return;
    }
    instantIndex = Math.min(instantIndex, available.length - 1);
    const question = available[instantIndex];
    const entry = getEntry(question.entryId);
    instantLocked = false;
    App.qs('#idiom-content').innerHTML = `
      ${renderCategoryCards()}
      <div class="instant-layout">
        <aside class="learning-sidebar glass">
          <h2>Live Learning</h2>
          <div class="learning-progress"><span style="width:${Math.round((instantIndex + 1) / available.length * 100)}%"></span></div>
          <div class="learning-stat-grid">
            <div><strong>${progress.practised}</strong><span>Practised</span></div>
            <div><strong>${progress.correct}</strong><span>Correct</span></div>
            <div><strong>${progress.incorrect}</strong><span>Incorrect</span></div>
            <div><strong>${progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0}%</strong><span>Accuracy</span></div>
            <div><strong>${Object.values(progress.words).filter((v) => v.status === 'mastered').length}</strong><span>Mastered</span></div>
            <div><strong>${Object.values(progress.words).filter((v) => v.status === 'revision').length}</strong><span>Revision</span></div>
          </div>
          <div class="coverage-line"><span>Coverage</span><strong>${Math.round(Object.keys(progress.words).length / entries.length * 100)}%</strong></div>
        </aside>
        <article class="learning-card glass">
          <div class="learning-card-head">
            <span class="difficulty-chip">${question.difficulty}</span>
            <button class="bookmark-btn ${progress.bookmarks.includes(entry.id) ? 'bookmarked' : ''}" id="idiom-bookmark">${progress.bookmarks.includes(entry.id) ? '★' : '☆'} Bookmark</button>
          </div>
          <p class="question-type">${entry.category} · ${question.format}</p>
          <h2>${question.question}</h2>
          <div class="option-grid" id="idiom-options">
            ${question.options.map((option, index) => `<button class="learning-option idiom-answer-option" data-index="${index}"><span class="option-letter">${String.fromCharCode(65 + index)}</span><span>${option}</span></button>`).join('')}
          </div>
          <div id="idiom-feedback" hidden></div>
          <div class="learning-actions">
            <button class="btn btn-secondary" id="idiom-prev" ${instantIndex === 0 ? 'disabled' : ''}>← Previous</button>
            <button class="btn btn-ghost" id="idiom-skip">Skip</button>
            <button class="btn btn-primary" id="idiom-next" disabled>Next Question →</button>
          </div>
        </article>
      </div>`;

    App.qsAll('[data-category]').forEach((button) => button.addEventListener('click', () => {
      categoryFilter = categoryFilter === button.dataset.category ? '' : button.dataset.category;
      instantIndex = 0;
      renderInstant();
    }));
    App.qsAll('#idiom-options .idiom-answer-option').forEach((button) => {
      button.addEventListener('click', () => answerInstant(Number(button.dataset.index), question, entry));
    });
    App.qs('#idiom-bookmark').addEventListener('click', () => {
      progress.bookmarks = progress.bookmarks.includes(entry.id)
        ? progress.bookmarks.filter((id) => id !== entry.id)
        : [...progress.bookmarks, entry.id];
      saveProgress();
      renderInstant();
    });
    App.qs('#idiom-prev').addEventListener('click', () => { instantIndex = Math.max(0, instantIndex - 1); renderInstant(); });
    App.qs('#idiom-skip').addEventListener('click', () => { recordAttempt(entry.id, false, true); instantIndex = (instantIndex + 1) % available.length; renderInstant(); });
    App.qs('#idiom-next').addEventListener('click', () => { progress.instantIndex = instantIndex + 1; instantIndex = (instantIndex + 1) % available.length; saveProgress(); renderInstant(); });
  }

  function answerInstant(selected, question, entry) {
    if (instantLocked) return;
    instantLocked = true;
    const correct = selected === question.answer;
    App.qsAll('#idiom-options .idiom-answer-option').forEach((button, index) => {
      button.disabled = true;
      if (index === question.answer) button.classList.add('correct');
      if (index === selected && !correct) button.classList.add('incorrect');
    });
    recordAttempt(entry.id, correct);
    renderHero();
    if (App.Sound?.play) App.Sound.play(correct ? 'correct' : 'incorrect');
    const feedback = App.qs('#idiom-feedback');
    feedback.hidden = false;
    feedback.className = `idiom-answer-feedback ${correct ? '' : 'wrong'}`;
    feedback.innerHTML = `
      <strong>${correct ? 'Correct!' : 'Not quite.'}</strong>
      <p><b>${entry.expression}</b> means <b>${entry.englishMeaning}</b></p>
      <p><span class="hindi-line">${entry.hindiMeaning}</span></p>
      <p>${question.explanation}</p>
      <p><b>Context 1:</b> ${entry.examples[0]}</p>
      <p><b>Context 2:</b> ${entry.examples[1]}</p>
      <p><b>Usage note:</b> ${entry.usageNote}</p>`;
    App.qs('#idiom-next').disabled = false;
  }

  function renderTimedSetup() {
    const configs = [
      ['Quick Challenge', 15, 5],
      ['Idiom Sprint', 25, 10],
      ['Standard Challenge', 50, 20],
      ['Advanced Challenge', 100, 40],
      ['Master Challenge', 150, 60],
      ['Grand Challenge', Math.min(250, questions.length), 90],
    ];
    const categories = getAllCategories();
    App.qs('#idiom-content').innerHTML = `
      <div class="timed-layout">
        <section>
          <h2 class="panel-heading">Timed Idiom Challenge</h2>
          <div class="challenge-grid">
            ${configs.map(([name, count, minutes]) => `<button class="challenge-card glass" data-count="${count}" data-minutes="${minutes}"><span class="challenge-icon">🗣️</span><strong>${name}</strong><span>${count} questions · ${minutes} minutes</span><em>Start Challenge →</em></button>`).join('')}
          </div>
          <div class="custom-test glass">
            <h3>Custom Challenge</h3>
            <div class="custom-grid">
              <label>Questions<select id="idiom-custom-count"><option>15</option><option>25</option><option>50</option><option>100</option><option>150</option><option>250</option><option value="${questions.length}">All (${questions.length})</option></select></label>
              <label>Time limit<select id="idiom-custom-time"><option value="5">5 minutes</option><option value="10">10 minutes</option><option value="20">20 minutes</option><option value="40">40 minutes</option><option value="60">60 minutes</option></select></label>
              <label>Category<select id="idiom-custom-category"><option value="">Mixed categories</option>${categories.map((category) => `<option>${category}</option>`).join('')}</select></label>
              <label>Difficulty<select id="idiom-custom-difficulty"><option value="">Mixed difficulty</option><option>Easy</option><option>Moderate</option><option>Difficult</option><option>Very Difficult</option></select></label>
            </div>
            <button class="btn btn-primary" id="idiom-custom-start">Start Custom Challenge</button>
          </div>
        </section>
        <aside class="glass test-history"><h3>Test History</h3>${progress.testHistory.length
          ? progress.testHistory.slice(-5).reverse().map((test) => `<div><strong>${test.title}</strong><span>${test.score}/${test.maxMarks} · ${test.accuracy}% accuracy</span></div>`).join('')
          : '<p>No timed tests completed yet.</p>'}</aside>
      </div>`;
    App.qsAll('.challenge-card').forEach((card) => card.addEventListener('click', () => startTimed(Number(card.dataset.count), Number(card.dataset.minutes), 'Idiom Challenge')));
    App.qs('#idiom-custom-start').addEventListener('click', () => startTimed(
      Number(App.qs('#idiom-custom-count').value),
      Number(App.qs('#idiom-custom-time').value),
      'Custom Idiom Challenge',
      App.qs('#idiom-custom-category').value,
      App.qs('#idiom-custom-difficulty').value
    ));
  }

  function startTimed(count, minutes, title, category = '', difficulty = '') {
    let pool = [...questions];
    if (category) {
      pool = pool.filter((question) => {
        if (question.category === category) return true;
        const matched = getEntry(question.entryId);
        return matched ? entryMatchesCategory(matched, category) : false;
      });
    }
    if (difficulty) pool = pool.filter((question) => question.difficulty === difficulty);
    pool = shuffle(pool).slice(0, Math.min(count, pool.length));
    timed = { title, questions: pool, answers: {}, marked: [], current: 0, secondsLeft: minutes * 60, timerId: null, startedAt: Date.now() };
    renderTimedTest();
    timed.timerId = setInterval(() => {
      timed.secondsLeft -= 1;
      const timer = App.qs('#idiom-timer');
      if (timer) timer.textContent = `${String(Math.floor(timed.secondsLeft / 60)).padStart(2, '0')}:${String(timed.secondsLeft % 60).padStart(2, '0')}`;
      if (timed.secondsLeft <= 0) submitTimed(true);
    }, 1000);
  }

  function renderTimedTest() {
    const question = timed.questions[timed.current];
    App.qs('#idiom-content').innerHTML = `
      <div class="test-shell">
        <header class="test-header"><div><strong>${timed.title}</strong><span>${timed.current + 1}/${timed.questions.length}</span></div><div id="idiom-timer" class="vocab-timer">${String(Math.floor(timed.secondsLeft / 60)).padStart(2, '0')}:${String(timed.secondsLeft % 60).padStart(2, '0')}</div></header>
        <div class="test-body">
          <article class="timed-question glass">
            <p class="question-type">${question.category} · ${question.format} · ${question.difficulty}</p>
            <h2>${question.question}</h2>
            <div class="option-grid" id="idiom-timed-options">${question.options.map((option, index) => `<button class="learning-option ${timed.answers[timed.current] === index ? 'selected' : ''}" data-index="${index}"><span class="option-letter">${String.fromCharCode(65 + index)}</span><span>${option}</span></button>`).join('')}</div>
            <div class="timed-actions">
              <button class="btn btn-secondary" id="idiom-timed-prev">← Previous</button>
              <button class="btn btn-ghost" id="idiom-timed-clear">Clear</button>
              <button class="btn btn-mark" id="idiom-timed-mark">${timed.marked.includes(timed.current) ? '◆ Marked' : '◇ Mark for Review'}</button>
              <button class="btn btn-primary" id="idiom-timed-next">${timed.current === timed.questions.length - 1 ? 'Submit Test' : 'Save & Next →'}</button>
            </div>
          </article>
          <aside class="timed-palette glass"><h3>Question Palette</h3><div class="palette-grid">${timed.questions.map((_, index) => `<button class="${timed.answers[index] !== undefined ? 'answered' : ''} ${timed.marked.includes(index) ? 'marked' : ''} ${index === timed.current ? 'active' : ''}" data-palette="${index}">${index + 1}</button>`).join('')}</div></aside>
        </div>
      </div>`;
    App.qsAll('#idiom-timed-options .learning-option').forEach((button) => button.addEventListener('click', () => { timed.answers[timed.current] = Number(button.dataset.index); renderTimedTest(); }));
    App.qsAll('[data-palette]').forEach((button) => button.addEventListener('click', () => { timed.current = Number(button.dataset.palette); renderTimedTest(); }));
    App.qs('#idiom-timed-prev').addEventListener('click', () => { timed.current = Math.max(0, timed.current - 1); renderTimedTest(); });
    App.qs('#idiom-timed-clear').addEventListener('click', () => { delete timed.answers[timed.current]; renderTimedTest(); });
    App.qs('#idiom-timed-mark').addEventListener('click', () => {
      const position = timed.marked.indexOf(timed.current);
      if (position >= 0) timed.marked.splice(position, 1); else timed.marked.push(timed.current);
      renderTimedTest();
    });
    App.qs('#idiom-timed-next').addEventListener('click', () => {
      if (timed.current === timed.questions.length - 1) {
        if (confirm('Submit this idiom challenge?')) submitTimed(false);
      } else {
        timed.current += 1;
        renderTimedTest();
      }
    });
  }

  function submitTimed(auto) {
    if (!timed) return;
    clearInterval(timed.timerId);
    let correct = 0;
    let incorrect = 0;
    let unattempted = 0;
    const review = [];
    const categoryPerformance = {};
    timed.questions.forEach((question, index) => {
      const selected = timed.answers[index];
      const isCorrect = selected !== undefined && selected === question.answer;
      if (selected === undefined) unattempted += 1;
      else if (isCorrect) correct += 1;
      else incorrect += 1;
      if (!categoryPerformance[question.category]) categoryPerformance[question.category] = { correct: 0, total: 0 };
      categoryPerformance[question.category].total += 1;
      if (isCorrect) categoryPerformance[question.category].correct += 1;
      recordAttempt(question.entryId, isCorrect, selected === undefined);
      review.push({ question, selected, entry: getEntry(question.entryId) });
    });
    const score = correct - incorrect / 3;
    const result = { title: timed.title, score: Math.round(score * 100) / 100, maxMarks: timed.questions.length, accuracy: correct + incorrect ? Math.round(correct / (correct + incorrect) * 100) : 0, correct, incorrect, unattempted, totalTime: Math.floor((Date.now() - timed.startedAt) / 1000) };
    progress.testHistory.push(result);
    saveProgress();
    renderHero();
    renderTimedResults(result, review, categoryPerformance, auto);
  }

  function renderTimedResults(result, review, categoryPerformance, auto) {
    App.qs('#idiom-content').innerHTML = `
      <div class="results-layout">
        <article class="glass results-summary">
          <p class="question-type">${auto ? 'Time expired — ' : ''}Challenge submitted</p><h2>${timed.title}</h2>
          <div class="idiom-results-grid">
            <div><strong>${result.score}</strong><span>Total score</span></div><div><strong>${result.maxMarks}</strong><span>Maximum marks</span></div><div><strong>${Math.round(result.score / result.maxMarks * 100)}%</strong><span>Percentage</span></div><div><strong>${result.accuracy}%</strong><span>Accuracy</span></div><div><strong>${result.correct}</strong><span>Correct</span></div><div><strong>${result.incorrect}</strong><span>Incorrect</span></div><div><strong>${result.unattempted}</strong><span>Unattempted</span></div><div><strong>${Math.round(result.incorrect / 3 * 100) / 100}</strong><span>Negative marks lost</span></div><div><strong>${result.totalTime}s</strong><span>Total time</span></div><div><strong>${Math.round(result.totalTime / result.maxMarks)}s</strong><span>Average per question</span></div>
          </div>
          <h3>Category Performance</h3>
          <div class="idiom-category-performance">${Object.entries(categoryPerformance).map(([category, value]) => `<div><strong>${category}</strong><span>${value.correct}/${value.total} correct</span></div>`).join('')}</div>
          <button class="btn btn-primary" id="idiom-practice-wrong">Practise Incorrect Expressions</button>
          <button class="btn btn-secondary" id="idiom-back-challenges">Back to Challenges</button>
        </article>
        <article class="glass detailed-review"><h3>Detailed Answer Review</h3>${review.map((item, index) => {
          const chosen = item.selected === undefined ? 'Unattempted' : item.question.options[item.selected];
          return `<section class="review-item ${item.selected === item.question.answer ? 'correct' : 'incorrect'}"><strong>${index + 1}. ${item.question.question}</strong><p><b>Your answer:</b> ${chosen}</p><p><b>Correct answer:</b> ${item.question.options[item.question.answer]}</p><p>${item.question.explanation}</p><p><b>हिंदी अर्थ:</b> ${item.entry.hindiMeaning}</p><p><b>Examples:</b> ${item.entry.examples.join(' ')}</p></section>`;
        }).join('')}</article>
      </div>`;
    App.qs('#idiom-back-challenges').addEventListener('click', renderTimedSetup);
    App.qs('#idiom-practice-wrong').addEventListener('click', () => {
      const ids = new Set(review.filter((item) => item.selected !== undefined && item.selected !== item.question.answer).map((item) => item.entry.id));
      instantOrder = shuffle(questions.filter((question) => ids.has(question.entryId)));
      instantIndex = 0;
      categoryFilter = '';
      activateTab('instant');
    });
  }

  function renderDictionary() {
    App.qs('#idiom-content').innerHTML = `
      <section class="dictionary-panel glass">
        <div class="dictionary-controls">
          <input id="idiom-search" type="search" placeholder="Search English, variant, or Hindi meaning…">
          <select id="idiom-category"><option value="">All categories</option>${getAllCategories().map((category) => `<option>${category}</option>`).join('')}</select>
        </div>
        <div class="alphabet-nav">${'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map((letter) => `<button data-letter="${letter}">${letter}</button>`).join('')}<button data-letter="">All</button></div>
        <div class="dictionary-count" id="idiom-dictionary-count"></div>
        <div class="idiom-dictionary" id="idiom-dictionary-list"></div>
      </section>`;
    let letter = '';
    const render = () => {
      const query = App.qs('#idiom-search').value.trim().toLowerCase();
      const category = App.qs('#idiom-category').value;
      const filtered = entries.filter((entry) =>
        (!letter || entry.expression[0].toLowerCase() === letter.toLowerCase()) &&
        entryMatchesCategory(entry, category) &&
        (!query || `${entry.expression} ${(entry.variants || []).join(' ')} ${(entry.categoryTags || []).join(' ')} ${entry.englishMeaning} ${entry.hindiMeaning} ${entry.type} ${entry.register || ''}`.toLowerCase().includes(query))
      );
      App.qs('#idiom-dictionary-count').textContent = `${filtered.length} expressions`;
      App.qs('#idiom-dictionary-list').innerHTML = filtered.map((entry) => {
        const variantsLine = entry.variants && entry.variants.length ? `<p><b>Variants:</b> ${entry.variants.join(', ')}</p>` : '';
        const mistakesLine = entry.mistakes && entry.mistakes.length ? `<p><b>Avoid:</b> ${entry.mistakes[0]}</p>` : '';
        return `
        <article class="idiom-card">
          <div class="dictionary-word-row"><div><h3>${entry.expression}</h3><span class="idiom-card-meta">${entry.category} · ${entry.type} · ${entry.difficulty || 'Moderate'} · ${entry.register || 'Neutral'}</span></div><button class="pronounce-btn" data-pronounce="${entry.expression}" aria-label="Pronounce expression">🔊</button></div>
          ${variantsLine}
          <p><b>English:</b> ${entry.englishMeaning}</p><p><b>हिंदी:</b> ${entry.hindiMeaning}</p>
          <p><b>Examples:</b> ${entry.examples.join(' ')}</p><p><b>Usage:</b> ${entry.usageNote}</p>
          ${mistakesLine}
          <p class="idiom-source-note">Source: ${entry.source || 'PRIMARY_SOURCE_DATASET'} · ${entry.verificationStatus}</p>
        </article>`;
      }).join('');
      App.qsAll('[data-pronounce]').forEach((button) => button.addEventListener('click', () => {
        if ('speechSynthesis' in window) {
          speechSynthesis.cancel();
          speechSynthesis.speak(new SpeechSynthesisUtterance(button.dataset.pronounce));
        }
      }));
    };
    App.qs('#idiom-search').addEventListener('input', render);
    App.qs('#idiom-category').addEventListener('change', render);
    App.qsAll('[data-letter]').forEach((button) => button.addEventListener('click', () => {
      letter = button.dataset.letter;
      App.qsAll('[data-letter]').forEach((item) => item.classList.remove('active'));
      button.classList.add('active');
      render();
    }));
    render();
  }

  function renderRevision() {
    const metaEntries = Object.entries(progress.words);
    const revisionIds = metaEntries.filter(([, meta]) => meta.status === 'revision').map(([id]) => id);
    const masteredIds = metaEntries.filter(([, meta]) => meta.status === 'mastered').map(([id]) => id);
    const learningIds = metaEntries.filter(([, meta]) => meta.status === 'learning').map(([id]) => id);
    const unseenIds = entries.filter((entry) => !progress.words[entry.id]).map((entry) => entry.id);
    const dueIds = metaEntries.filter(([, meta]) => meta.nextReview && new Date(meta.nextReview).getTime() <= Date.now()).map(([id]) => id);
    const groups = [
      ['Due for revision', dueIds],
      ['Revision expressions', revisionIds],
      ['Bookmarked', progress.bookmarks],
      ['Learning', learningIds],
      ['Mastered', masteredIds],
      ['Unseen', unseenIds],
    ];
    App.qs('#idiom-content').innerHTML = `
      <section class="revision-panel">
        <div class="revision-head glass"><div><p class="question-type">SMART REVISION</p><h2>Weak Idioms & Spaced Repetition</h2></div><button class="btn btn-primary" id="idiom-revise-weak">Revise Weak Idioms</button></div>
        <div class="revision-grid">${groups.map(([title, ids]) => `<article class="glass revision-card"><div><strong>${ids.length}</strong><h3>${title}</h3></div><div class="word-chips">${ids.slice(0, 12).map((id) => `<button>${getEntry(id)?.expression || 'Unknown'}</button>`).join('')}${ids.length > 12 ? `<span>+${ids.length - 12} more</span>` : ''}</div></article>`).join('')}</div>
      </section>`;
    App.qs('#idiom-revise-weak').addEventListener('click', () => {
      const targets = new Set([...revisionIds, ...dueIds, ...progress.bookmarks]);
      instantOrder = shuffle(questions.filter((question) => targets.has(question.entryId)));
      if (!instantOrder.length) instantOrder = shuffle(questions).slice(0, 30);
      instantIndex = 0;
      categoryFilter = '';
      activateTab('instant');
    });
  }

  document.addEventListener('DOMContentLoaded', init);
})();
