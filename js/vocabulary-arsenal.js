(function () {
  'use strict';

  const { App } = window;
  const STORAGE_KEY = 'lakshya_vocabulary_arsenal_v1';
  let entries = [];
  let questions = [];
  let progress = loadProgress();
  let activeTab = 'instant';
  let instantIndex = Number(progress.instantIndex || 0);
  let instantOrder = [];
  let instantAnswered = false;
  let timed = null;

  function defaultProgress() {
    return {
      words: {},
      practised: 0,
      correct: 0,
      incorrect: 0,
      instantIndex: 0,
      testHistory: [],
      daily: {},
      streak: 0,
      bookmarks: []
    };
  }

  function loadProgress() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
      return saved ? { ...defaultProgress(), ...saved } : defaultProgress();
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

  function todayKey() {
    return new Date().toISOString().slice(0, 10);
  }

  function recordAttempt(wordId, correct, skipped = false) {
    const meta = progress.words[wordId] || { recalls: 0, seen: 0, correct: 0, incorrect: 0, status: 'unseen', nextReview: null };
    meta.seen += skipped ? 0 : 1;
    if (correct) {
      meta.correct += 1;
      meta.recalls = (meta.recalls || 0) + 1;
      meta.status = meta.recalls >= 3 ? 'mastered' : 'learning';
      const days = [1, 3, 7, 14, 30][Math.min(meta.recalls - 1, 4)];
      meta.nextReview = new Date(Date.now() + days * 86400000).toISOString();
    } else if (!skipped) {
      meta.incorrect += 1;
      meta.status = 'revision';
      meta.nextReview = new Date(Date.now() + 1 * 86400000).toISOString();
    }
    progress.words[wordId] = meta;
    if (!skipped) {
      progress.practised += 1;
      progress.correct += correct ? 1 : 0;
      progress.incorrect += correct ? 0 : 1;
    }
    progress.daily[todayKey()] = (progress.daily[todayKey()] || 0) + (skipped ? 0 : 1);
    saveProgress();
  }

  function getEntryById(id) {
    return entries.find((entry) => entry.id === id);
  }

  function makeDistractors(entry, count = 3) {
    const pool = shuffle(entries.filter((item) => item.id !== entry.id));
    return pool.slice(0, count).map((item) => item.word);
  }

  function buildQuestions() {
    const bank = [];
    entries.forEach((entry, index) => {
      const difficulty = entry.difficulty;
      const reverseOptions = shuffle([entry.meaning, ...shuffle(entries.filter((item) => item.id !== entry.id).slice(index % 100, index % 100 + 20).map((item) => item.meaning)).filter(Boolean).slice(0, 3)]);
      bank.push({
        id: `${entry.id}-reverse`,
        entryId: entry.id,
        type: 'Reverse Vocabulary',
        difficulty,
        category: entry.category,
        question: `Which meaning is correct for “${entry.word}”?`,
        options: reverseOptions,
        answer: reverseOptions.indexOf(entry.meaning),
        explanation: `“${entry.word}” means ${entry.meaning}.`,
        word: entry.word
      });
      const synonymOptions = shuffle([entry.synonyms[0] || entry.word, ...makeDistractors(entry, 3)]);
      bank.push({
        id: `${entry.id}-synonym`,
        entryId: entry.id,
        type: entry.synonyms[0] ? 'Synonym Identification' : 'Definition-Based',
        difficulty,
        category: entry.category,
        question: entry.synonyms[0]
          ? `Choose the word nearest in meaning to “${entry.synonyms[0]}”.`
          : `Choose the word that matches: ${entry.meaning}.`,
        options: synonymOptions,
        answer: synonymOptions.indexOf(entry.synonyms[0] || entry.word),
        explanation: `The most appropriate choice is “${entry.word}”: ${entry.meaning}.`,
        word: entry.word
      });
    });
    return bank;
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
      const data = await fetch('data/vocabulary-arsenal.json').then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json();
      });
      entries = data.entries;
      questions = buildQuestions();
      instantOrder = shuffle(questions.filter((q) => q.type === 'Reverse Vocabulary'));
      instantIndex = Math.min(instantIndex, Math.max(0, instantOrder.length - 1));
      renderHero();
      bindTabs();
      renderActiveTab();
    } catch (error) {
      App.showError(App.qs('#vocab-content'), 'Could not load Vocabulary Arsenal', error.message);
    }
    App.finishStartup();
  }

  function renderHero() {
    const encountered = Object.keys(progress.words).length;
    const mastered = Object.values(progress.words).filter((word) => word.status === 'mastered').length;
    const accuracy = progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0;
    App.qs('#vocab-hero-stats').innerHTML = `
      <div><strong>${entries.length}</strong><span>Verified words</span></div>
      <div><strong>${encountered}</strong><span>Encountered</span></div>
      <div><strong>${mastered}</strong><span>Mastered</span></div>
      <div><strong>${accuracy}%</strong><span>Accuracy</span></div>`;
  }

  function bindTabs() {
    App.qsAll('.vocab-tab').forEach((tab) => {
      tab.addEventListener('click', () => {
        App.qsAll('.vocab-tab').forEach((item) => item.classList.remove('active'));
        tab.classList.add('active');
        activeTab = tab.dataset.tab;
        renderActiveTab();
      });
    });
  }

  function renderActiveTab() {
    if (activeTab === 'instant') renderInstant();
    if (activeTab === 'timed') renderTimedSetup();
    if (activeTab === 'dictionary') renderDictionary();
    if (activeTab === 'revision') renderRevision();
  }

  function renderInstant() {
    const root = App.qs('#vocab-content');
    if (!instantOrder.length) {
      root.innerHTML = '<div class="vocab-empty glass">No learning questions are available.</div>';
      return;
    }
    instantAnswered = false;
    const question = instantOrder[instantIndex];
    const entry = getEntryById(question.entryId);
    const meta = progress.words[entry.id] || { correct: 0, incorrect: 0, status: 'unseen' };
    root.innerHTML = `
      <div class="instant-layout">
        <aside class="learning-sidebar glass">
          <h2>Live Learning</h2>
          <div class="learning-progress"><span style="width:${Math.round((instantIndex + 1) / instantOrder.length * 100)}%"></span></div>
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
            <button class="bookmark-btn ${progress.bookmarks.includes(entry.id) ? 'bookmarked' : ''}" id="bookmark-word" aria-label="Bookmark word">${progress.bookmarks.includes(entry.id) ? '★' : '☆'} Bookmark</button>
          </div>
          <p class="question-type">${question.type}</p>
          <h2>${question.question}</h2>
          <div class="option-grid" id="instant-options">
            ${question.options.map((option, index) => `
              <button class="learning-option" data-index="${index}">
                <span class="option-letter">${String.fromCharCode(65 + index)}</span>
                <span>${option}</span>
              </button>`).join('')}
          </div>
          <div id="answer-feedback" class="answer-feedback" hidden></div>
          <div class="learning-actions">
            <button class="btn btn-secondary" id="instant-prev" ${instantIndex === 0 ? 'disabled' : ''}>← Previous</button>
            <button class="btn btn-ghost" id="instant-skip">Skip</button>
            <button class="btn btn-primary" id="instant-next" disabled>Next Question →</button>
          </div>
        </article>
      </div>`;

    App.qsAll('#instant-options .learning-option').forEach((button) => {
      button.addEventListener('click', () => answerInstant(Number(button.dataset.index), question, entry));
    });
    App.qs('#bookmark-word').addEventListener('click', () => toggleBookmark(entry.id));
    App.qs('#instant-prev').addEventListener('click', () => moveInstant(-1));
    App.qs('#instant-next').addEventListener('click', () => moveInstant(1));
    App.qs('#instant-skip').addEventListener('click', () => {
      recordAttempt(entry.id, false, true);
      moveInstant(1);
    });
  }

  function answerInstant(selectedIndex, question, entry) {
    if (instantAnswered) return;
    instantAnswered = true;
    const correct = selectedIndex === question.answer;
    App.qsAll('#instant-options .learning-option').forEach((button, index) => {
      button.disabled = true;
      if (index === question.answer) button.classList.add('correct');
      if (index === selectedIndex && !correct) button.classList.add('incorrect');
    });
    recordAttempt(entry.id, correct);
    renderHero();
    if (App.Sound && App.Sound.play) App.Sound.play(correct ? 'correct' : 'incorrect');
    const remainingOptions = question.options.map((option, index) => index === question.answer ? '' : `<li><strong>${option}:</strong> ${index === selectedIndex ? 'This does not fit the meaning in this context.' : 'A different meaning or context.'}</li>`).join('');
    const feedback = App.qs('#answer-feedback');
    feedback.hidden = false;
    feedback.className = `answer-feedback ${correct ? 'is-correct' : 'is-incorrect'}`;
    feedback.innerHTML = `
      <strong>${correct ? 'Correct!' : 'Not quite.'}</strong>
      <p><b>${entry.word}</b> means <b>${entry.meaning}</b>.<br><span class="hindi-line">${entry.hindiMeaning}</span></p>
      <p>${question.explanation}</p>
      <p><b>Contextual example:</b> ${entry.examples[0]}</p>
      <p><b>Synonyms:</b> ${entry.synonyms.join(', ') || '—'} &nbsp; <b>Antonyms:</b> ${entry.antonyms.join(', ') || '—'}</p>
      <ul>${remainingOptions}</ul>`;
    App.qs('#instant-next').disabled = false;
  }

  function moveInstant(delta) {
    instantIndex = Math.max(0, Math.min(instantOrder.length - 1, instantIndex + delta));
    progress.instantIndex = instantIndex;
    saveProgress();
    renderInstant();
  }

  function toggleBookmark(entryId) {
    if (progress.bookmarks.includes(entryId)) progress.bookmarks = progress.bookmarks.filter((id) => id !== entryId);
    else progress.bookmarks.push(entryId);
    saveProgress();
    renderInstant();
  }

  function renderTimedSetup() {
    const configs = [
      ['Quick Challenge', 20, 10],
      ['Vocabulary Sprint', 25, 10],
      ['Standard Challenge', 50, 25],
      ['Advanced Challenge', 100, 50],
      ['Master Challenge', 200, 100]
    ];
    const history = progress.testHistory.slice(-5).reverse();
    App.qs('#vocab-content').innerHTML = `
      <div class="timed-layout">
        <section>
          <h2 class="panel-heading">Timed Vocabulary Challenge</h2>
          <div class="challenge-grid">
            ${configs.map(([name, count, minutes]) => `
              <button class="challenge-card glass" data-count="${count}" data-minutes="${minutes}">
                <span class="challenge-icon">⚔️</span>
                <strong>${name}</strong>
                <span>${count} questions · ${minutes} minutes</span>
                <em>Start Challenge →</em>
              </button>`).join('')}
          </div>
          <div class="custom-test glass">
            <h3>Custom Challenge</h3>
            <div class="custom-grid">
              <label>Questions<select id="custom-count"><option>20</option><option>50</option><option>100</option><option>200</option></select></label>
              <label>Difficulty<select id="custom-difficulty"><option value="">Mixed</option><option>Easy</option><option>Moderate</option><option>Difficult</option><option>Very Difficult</option></select></label>
              <label>Category<select id="custom-category"><option value="">Mixed vocabulary</option>${[...new Set(entries.map((entry) => entry.category))].sort().map((category) => `<option>${category}</option>`).join('')}</select></label>
              <label>Time limit<select id="custom-minutes"><option value="10">10 minutes</option><option value="25">25 minutes</option><option value="50">50 minutes</option><option value="100">100 minutes</option></select></label>
            </div>
            <button class="btn btn-primary" id="custom-start">Start Custom Challenge</button>
          </div>
        </section>
        <aside class="glass test-history">
          <h3>Test History</h3>
          ${history.length ? history.map((test) => `<div><strong>${test.title}</strong><span>${test.score}/${test.maxMarks} · ${test.accuracy}% accuracy</span></div>`).join('') : '<p>No timed tests completed yet.</p>'}
        </aside>
      </div>`;
    App.qsAll('.challenge-card').forEach((card) => card.addEventListener('click', () => {
      startTimed(Number(card.dataset.count), Number(card.dataset.minutes), 'Vocabulary Challenge');
    }));
    App.qs('#custom-start').addEventListener('click', () => startTimed(
      Number(App.qs('#custom-count').value),
      Number(App.qs('#custom-minutes').value),
      'Custom Vocabulary Challenge',
      App.qs('#custom-difficulty').value,
      App.qs('#custom-category').value
    ));
  }

  function startTimed(count, minutes, title, difficulty = '', category = '') {
    let pool = [...questions];
    if (difficulty) pool = pool.filter((question) => question.difficulty === difficulty);
    if (category) pool = pool.filter((question) => question.category === category);
    const weakIds = new Set(Object.entries(progress.words).filter(([, meta]) => meta.status === 'revision').map(([id]) => id));
    const weakPool = pool.filter((question) => weakIds.has(question.entryId));
    pool = weakPool.length >= count ? weakPool : pool;
    pool = shuffle(pool).slice(0, count);
    timed = {
      title, questions: pool, answers: {}, marked: [], current: 0, startedAt: Date.now(),
      secondsLeft: minutes * 60, timerId: null
    };
    renderTimedTest();
    timed.timerId = setInterval(() => {
      timed.secondsLeft -= 1;
      const timer = App.qs('#vocab-timer');
      if (timer) timer.textContent = `${String(Math.floor(timed.secondsLeft / 60)).padStart(2, '0')}:${String(timed.secondsLeft % 60).padStart(2, '0')}`;
      if (timed.secondsLeft <= 0) submitTimed(true);
    }, 1000);
  }

  function renderTimedTest() {
    const root = App.qs('#vocab-content');
    const question = timed.questions[timed.current];
    root.innerHTML = `
      <div class="test-shell">
        <header class="test-header">
          <div><strong>${timed.title}</strong><span>${timed.current + 1}/${timed.questions.length}</span></div>
          <div id="vocab-timer" class="vocab-timer">${String(Math.floor(timed.secondsLeft / 60)).padStart(2, '0')}:${String(timed.secondsLeft % 60).padStart(2, '0')}</div>
        </header>
        <div class="test-body">
          <article class="timed-question glass">
            <p class="question-type">${question.type} · ${question.difficulty}</p>
            <h2>${question.question}</h2>
            <div class="option-grid" id="timed-options">
              ${question.options.map((option, index) => `<button class="learning-option ${timed.answers[timed.current] === index ? 'selected' : ''}" data-index="${index}"><span class="option-letter">${String.fromCharCode(65 + index)}</span><span>${option}</span></button>`).join('')}
            </div>
            <div class="timed-actions">
              <button class="btn btn-secondary" id="timed-prev">← Previous</button>
              <button class="btn btn-ghost" id="timed-clear">Clear</button>
              <button class="btn btn-mark" id="timed-mark">${timed.marked.includes(timed.current) ? '◆ Marked' : '◇ Mark for Review'}</button>
              <button class="btn btn-primary" id="timed-next">${timed.current === timed.questions.length - 1 ? 'Submit Test' : 'Save & Next →'}</button>
            </div>
          </article>
          <aside class="timed-palette glass">
            <h3>Question Palette</h3>
            <div class="palette-grid">${timed.questions.map((_, index) => `<button class="${timed.answers[index] !== undefined ? 'answered' : ''} ${timed.marked.includes(index) ? 'marked' : ''} ${index === timed.current ? 'active' : ''}" data-palette="${index}">${index + 1}</button>`).join('')}</div>
          </aside>
        </div>
      </div>`;
    App.qsAll('#timed-options .learning-option').forEach((button) => button.addEventListener('click', () => {
      timed.answers[timed.current] = Number(button.dataset.index);
      renderTimedTest();
    }));
    App.qsAll('[data-palette]').forEach((button) => button.addEventListener('click', () => {
      timed.current = Number(button.dataset.palette);
      renderTimedTest();
    }));
    App.qs('#timed-prev').addEventListener('click', () => { timed.current = Math.max(0, timed.current - 1); renderTimedTest(); });
    App.qs('#timed-clear').addEventListener('click', () => { delete timed.answers[timed.current]; renderTimedTest(); });
    App.qs('#timed-mark').addEventListener('click', () => {
      const pos = timed.marked.indexOf(timed.current);
      if (pos >= 0) timed.marked.splice(pos, 1); else timed.marked.push(timed.current);
      renderTimedTest();
    });
    App.qs('#timed-next').addEventListener('click', () => {
      if (timed.current === timed.questions.length - 1) {
        if (confirm('Submit this vocabulary challenge?')) submitTimed(false);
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
    timed.questions.forEach((question, index) => {
      const selected = timed.answers[index];
      if (selected === undefined) unattempted += 1;
      else if (selected === question.answer) correct += 1;
      else incorrect += 1;
      const entry = getEntryById(question.entryId);
      recordAttempt(entry.id, selected !== undefined && selected === question.answer, selected === undefined);
      review.push({ question, selected, entry });
    });
    const score = correct - (incorrect / 3);
    const maxMarks = timed.questions.length;
    const accuracy = (correct + incorrect) ? Math.round(correct / (correct + incorrect) * 100) : 0;
    const result = {
      title: timed.title,
      score: Math.round(score * 100) / 100,
      maxMarks,
      accuracy,
      correct,
      incorrect,
      unattempted,
      totalTime: Math.floor((Date.now() - timed.startedAt) / 1000)
    };
    progress.testHistory.push(result);
    saveProgress();
    renderHero();
    renderTimedResults(result, review, auto);
  }

  function renderTimedResults(result, review, auto) {
    clearInterval(timed.timerId);
    const root = App.qs('#vocab-content');
    root.innerHTML = `
      <div class="results-layout">
        <article class="glass results-summary">
          <p class="question-type">${auto ? 'Time expired — ' : ''}Challenge submitted</p>
          <h2>${timed.title}</h2>
          <div class="results-grid">
            <div><strong>${result.score}</strong><span>Total score</span></div>
            <div><strong>${result.maxMarks}</strong><span>Maximum marks</span></div>
            <div><strong>${Math.round(result.score / result.maxMarks * 100)}%</strong><span>Percentage</span></div>
            <div><strong>${result.accuracy}%</strong><span>Accuracy</span></div>
            <div><strong>${result.correct}</strong><span>Correct</span></div>
            <div><strong>${result.incorrect}</strong><span>Incorrect</span></div>
            <div><strong>${result.unattempted}</strong><span>Unattempted</span></div>
            <div><strong>${Math.round(result.incorrect / 3 * 100) / 100}</strong><span>Negative marks lost</span></div>
          </div>
          <button class="btn btn-primary" id="incorrect-practice">Practise Incorrect Words</button>
          <button class="btn btn-secondary" id="back-challenges">Back to Challenges</button>
        </article>
        <article class="glass detailed-review">
          <h3>Detailed Question Review</h3>
          ${review.map((item, index) => {
            const selected = item.selected === undefined ? 'Unattempted' : item.question.options[item.selected];
            return `<section class="review-item ${item.selected === item.question.answer ? 'correct' : 'incorrect'}">
              <strong>${index + 1}. ${item.question.question}</strong>
              <p><b>Your answer:</b> ${selected}</p>
              <p><b>Correct answer:</b> ${item.question.options[item.question.answer]}</p>
              <p>${item.question.explanation}</p>
              <p><b>हिंदी अर्थ:</b> ${item.entry.hindiMeaning}</p>
              <p><b>Examples:</b> ${item.entry.examples.join(' ')}</p>
              <p><b>Synonyms:</b> ${item.entry.synonyms.join(', ') || '—'} · <b>Antonyms:</b> ${item.entry.antonyms.join(', ') || '—'}</p>
            </section>`;
          }).join('')}
        </article>
      </div>`;
    App.qs('#back-challenges').addEventListener('click', renderTimedSetup);
    App.qs('#incorrect-practice').addEventListener('click', () => {
      const incorrectIds = new Set(review.filter((item) => item.selected !== undefined && item.selected !== item.question.answer).map((item) => item.entry.id));
      instantOrder = shuffle(questions.filter((question) => incorrectIds.has(question.entryId)));
      instantIndex = 0;
      activateTab('instant');
    });
  }

  function activateTab(tabName) {
    activeTab = tabName;
    App.qsAll('.vocab-tab').forEach((tab) => tab.classList.toggle('active', tab.dataset.tab === tabName));
    renderActiveTab();
  }

  function renderDictionary() {
    App.qs('#vocab-content').innerHTML = `
      <section class="dictionary-panel glass">
        <div class="dictionary-controls">
          <input id="dictionary-search" type="search" placeholder="Search English or Hindi meaning…" aria-label="Search vocabulary">
          <select id="dictionary-category"><option value="">All categories</option>${[...new Set(entries.map((entry) => entry.category))].sort().map((category) => `<option>${category}</option>`).join('')}</select>
        </div>
        <div class="alphabet-nav" id="alphabet-nav">${'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map((letter) => `<button data-letter="${letter}">${letter}</button>`).join('')}<button data-letter="">All</button></div>
        <div class="dictionary-count" id="dictionary-count"></div>
        <div class="dictionary-list" id="dictionary-list"></div>
      </section>`;
    let letter = '';
    const filterAndRender = () => {
      const query = App.qs('#dictionary-search').value.trim().toLowerCase();
      const category = App.qs('#dictionary-category').value;
      const filtered = entries.filter((entry) =>
        (!letter || entry.word[0].toLowerCase() === letter.toLowerCase()) &&
        (!category || entry.category === category) &&
        (!query || `${entry.word} ${entry.meaning} ${entry.hindiMeaning} ${entry.synonyms.join(' ')}`.toLowerCase().includes(query))
      );
      App.qs('#dictionary-count').textContent = `${filtered.length} vocabulary entries`;
      App.qs('#dictionary-list').innerHTML = filtered.slice(0, 250).map((entry) => `
        <article class="dictionary-card">
          <div class="dictionary-word-row">
            <div><h3>${entry.word}</h3><span>${entry.partOfSpeech}</span></div>
            <button class="pronounce-btn" data-pronounce="${entry.word}" aria-label="Pronounce ${entry.word}">🔊</button>
          </div>
          <p><b>English:</b> ${entry.meaning}</p>
          <p><b>हिंदी:</b> ${entry.hindiMeaning}</p>
          <p><b>Synonyms:</b> ${entry.synonyms.join(', ') || '—'} &nbsp; <b>Antonyms:</b> ${entry.antonyms.join(', ') || '—'}</p>
          <p><b>Examples:</b> ${entry.examples.join(' ')}</p>
          <p><b>Collocations:</b> ${entry.collocations.join(' · ')}</p>
          <p><b>Category:</b> ${entry.category}</p>
        </article>`).join('');
      App.qsAll('[data-pronounce]').forEach((button) => button.addEventListener('click', () => {
        if ('speechSynthesis' in window) {
          speechSynthesis.cancel();
          speechSynthesis.speak(new SpeechSynthesisUtterance(button.dataset.pronounce));
        }
      }));
    };
    App.qs('#dictionary-search').addEventListener('input', filterAndRender);
    App.qs('#dictionary-category').addEventListener('change', filterAndRender);
    App.qsAll('[data-letter]').forEach((button) => button.addEventListener('click', () => {
      letter = button.dataset.letter;
      App.qsAll('[data-letter]').forEach((item) => item.classList.remove('active'));
      button.classList.add('active');
      filterAndRender();
    }));
    filterAndRender();
  }

  function renderRevision() {
    const metaEntries = Object.entries(progress.words);
    const revisionIds = metaEntries.filter(([, meta]) => meta.status === 'revision').map(([id]) => id);
    const bookmarkIds = progress.bookmarks;
    const masteredIds = metaEntries.filter(([, meta]) => meta.status === 'mastered').map(([id]) => id);
    const learningIds = metaEntries.filter(([, meta]) => meta.status === 'learning').map(([id]) => id);
    const unseenIds = entries.filter((entry) => !progress.words[entry.id]).map((entry) => entry.id);
    const now = Date.now();
    const dueIds = metaEntries.filter(([, meta]) => meta.nextReview && new Date(meta.nextReview).getTime() <= now).map(([id]) => id);
    const groups = [
      ['Due for revision', dueIds],
      ['Revision words', revisionIds],
      ['Bookmarked', bookmarkIds],
      ['Learning', learningIds],
      ['Mastered', masteredIds],
      ['Unseen', unseenIds]
    ];
    App.qs('#vocab-content').innerHTML = `
      <section class="revision-panel">
        <div class="revision-head glass">
          <div><p class="question-type">SMART REVISION</p><h2>Weak Words & Spaced Repetition</h2></div>
          <button class="btn btn-primary" id="revise-weak">Revise Weak Words</button>
        </div>
        <div class="revision-grid">
          ${groups.map(([title, ids]) => `<article class="glass revision-card"><div><strong>${ids.length}</strong><h3>${title}</h3></div><div class="word-chips">${ids.slice(0, 12).map((id) => `<button data-word-id="${id}">${getEntryById(id)?.word || 'Unknown'}</button>`).join('')}${ids.length > 12 ? `<span>+${ids.length - 12} more</span>` : ''}</div></article>`).join('')}
        </div>
      </section>`;
    App.qs('#revise-weak').addEventListener('click', () => {
      const targets = [...new Set([...revisionIds, ...dueIds, ...bookmarkIds])];
      instantOrder = shuffle(questions.filter((question) => targets.includes(question.entryId)));
      if (!instantOrder.length) instantOrder = shuffle(questions).slice(0, 20);
      instantIndex = 0;
      activateTab('instant');
    });
  }

  document.addEventListener('DOMContentLoaded', init);
})();
