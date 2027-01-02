/**
 * LAKSHYA — Current Affairs 2026 Practice Hub
 * Modes: Instant Practice, Topic-Wise, Month-Wise, Year-Wise, Mixed Challenge (10/25/50/100),
 * Custom Test, Weak Topic Practice & Mistake Notebook.
 * Default internal practice marking: +1 correct, -1/3 incorrect, 0 unattempted.
 */
(function () {
  'use strict';

  const { App } = window;
  const ROOT = document.getElementById('ca-app');
  const PROGRESS_KEY = 'lakshya_ca_progress_v1';
  const PAPER_ID = 'current-affairs-2026-pdf-master';
  const DEFAULT_NEG = 1 / 3;

  const state = {
    tab: 'instant',
    questions: [],
    verifiedExtras: [],
    categories: [],
    months: [],
    years: [],
    session: null,
    timerId: null,
    progress: loadProgress(),
  };

  function loadProgress() {
    try {
      const raw = JSON.parse(localStorage.getItem(PROGRESS_KEY) || '{}');
      return {
        attempted: raw.attempted && typeof raw.attempted === 'object' ? raw.attempted : {},
        mistakes: raw.mistakes && typeof raw.mistakes === 'object' ? raw.mistakes : {},
        history: Array.isArray(raw.history) ? raw.history : [],
      };
    } catch (_) {
      return { attempted: {}, mistakes: {}, history: [] };
    }
  }

  function saveProgress() {
    try {
      localStorage.setItem(PROGRESS_KEY, JSON.stringify(state.progress));
    } catch (_) {
      // Ignore quota errors
    }
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function escapeHtml(str) {
    return String(str || '').replace(/[&<>"']/g, (c) => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;',
    })[c]);
  }

  function formatTime(sec) {
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
  }

  function clearTimer() {
    if (state.timerId) {
      clearInterval(state.timerId);
      state.timerId = null;
    }
  }

  function getUniquePool(list) {
    const seen = new Set();
    return list.filter((q) => {
      const key = q.canonicalRefId || q.id;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });
  }

  async function init() {
    if (App && App.initTheme) App.initTheme();
    const toggle = document.getElementById('theme-toggle');
    if (toggle && App) {
      toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
      toggle.addEventListener('click', () => {
        toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
      });
    }
    try {
      if (App && App.applyBranding) await App.applyBranding();
      const res = await fetch('data/current-affairs-2026-pdf-master.json');
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const bank = await res.json();
      const allQs = (bank.sections || []).flatMap((sec) => sec.questions || []);
      state.questions = allQs;

      // Categories
      state.categories = (bank.sections || []).map((sec) => ({
        name: sec.name,
        count: (sec.questions || []).length,
      }));

      // Months (ONLY actual reliable month-dated entries — no fabricated months!)
      const mMap = new Map();
      allQs.forEach((q) => {
        if (q.event_month) {
          const prev = mMap.get(q.event_month) || { key: q.event_month, label: q.event_month_label || q.event_month, count: 0 };
          prev.count++;
          mMap.set(q.event_month, prev);
        }
      });
      state.months = Array.from(mMap.values()).sort((a, b) => a.key.localeCompare(b.key));

      // Years
      const yMap = new Map();
      allQs.forEach((q) => {
        if (q.event_year) {
          yMap.set(q.event_year, (yMap.get(q.event_year) || 0) + 1);
        }
      });
      state.years = Array.from(yMap.entries())
        .map(([year, count]) => ({ year, count }))
        .sort((a, b) => b.year - a.year);

      renderHub();
    } catch (err) {
      ROOT.innerHTML = `<div class="section-box glass"><h2>Could not load Current Affairs database</h2><p>${escapeHtml(err.message)}</p></div>`;
    }
  }

  function statsSummary() {
    const attemptedIds = Object.keys(state.progress.attempted);
    const correctCount = attemptedIds.filter((id) => state.progress.attempted[id] === true).length;
    const mistakeIds = Object.keys(state.progress.mistakes);
    const verifiedCount = state.questions.filter((q) => q.verificationStatus === 'PRIMARY_SOURCE_VERIFIED').length;
    return {
      total: state.questions.length,
      verified: verifiedCount,
      attempted: attemptedIds.length,
      correct: correctCount,
      mistakes: mistakeIds.length,
      accuracy: attemptedIds.length ? Math.round((correctCount / attemptedIds.length) * 100) : 0,
    };
  }

  function renderHub() {
    clearTimer();
    state.session = null;
    const s = statsSummary();
    const tabs = [
      ['instant', '⚡ Instant Practice'],
      ['topics', `📚 Topic-Wise (${state.categories.length})`],
      ['months', `📅 Month-Wise (${state.months.length})`],
      ['years', `🗓️ Year-Wise (${state.years.length})`],
      ['mixed', '🎯 Mixed Challenge'],
      ['custom', '⚙️ Custom Test'],
      ['weak', `🩹 Weak Topics (${s.mistakes})`],
    ];

    ROOT.innerHTML = `
      <section class="section-box glass ca-hero">
        <div>
          <p style="margin:0; font-size:0.8rem; font-weight:700; letter-spacing:0.06em; opacity:0.8;">GENERAL AWARENESS &amp; CURRENT AFFAIRS</p>
          <h1>📰 Current Affairs 2026 Practice Hub</h1>
          <p style="margin:0; opacity:0.88;">Internal practice marking: <strong>+1</strong> Correct · <strong>−1/3</strong> Incorrect · <strong>0</strong> Unattempted <em>(not an official recruitment exam marking scheme)</em></p>
          <div class="ca-badge-row">
            <span class="ca-pill">📦 ${s.total} Extracted MCQs</span>
            <span class="ca-pill">✅ ${s.verified} Primary-Verified</span>
            <span class="ca-pill">🎯 ${s.attempted} Attempted (${s.accuracy}% acc.)</span>
            <span class="ca-pill">📓 ${s.mistakes} Mistake Notebook</span>
          </div>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <a class="btn btn-primary" href="test.html?paper=${encodeURIComponent(PAPER_ID)}">Open in Full Exam Engine →</a>
          <a class="btn btn-outline" href="test.html?paper=current-affairs-2026-verified">30 Verified Set</a>
        </div>
      </section>

      <nav class="ca-tabs" aria-label="Practice Modes">
        ${tabs.map(([id, label]) => `<button type="button" class="ca-tab${state.tab === id ? ' active' : ''}" data-tab="${id}">${label}</button>`).join('')}
      </nav>

      <section id="ca-panel" class="section-box glass"></section>
    `;

    ROOT.querySelectorAll('.ca-tab').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.tab = btn.dataset.tab;
        renderHub();
      });
    });

    const panel = document.getElementById('ca-panel');
    if (state.tab === 'instant') renderInstantPanel(panel);
    else if (state.tab === 'topics') renderTopicsPanel(panel);
    else if (state.tab === 'months') renderMonthsPanel(panel);
    else if (state.tab === 'years') renderYearsPanel(panel);
    else if (state.tab === 'mixed') renderMixedPanel(panel);
    else if (state.tab === 'custom') renderCustomPanel(panel);
    else if (state.tab === 'weak') renderWeakPanel(panel);
  }

  function renderInstantPanel(panel) {
    panel.innerHTML = `
      <h2 style="margin-top:0;">⚡ Instant Practice (Untimed)</h2>
      <p>One MCQ at a time with immediate answer feedback, explanation, event date, and source reference where verified. No timer.</p>
      <div style="display:flex; flex-wrap:wrap; gap:10px; margin-top:1rem;">
        <button class="btn btn-primary" id="ca-start-instant-all">Start All (${state.questions.length} Qs · Random)</button>
        <button class="btn btn-outline" id="ca-start-instant-verified">Primary-Verified Only (${state.questions.filter((q) => q.verificationStatus === 'PRIMARY_SOURCE_VERIFIED').length} Qs)</button>
        <button class="btn btn-outline" id="ca-start-instant-seq">Sequential (Q1 → Q528)</button>
      </div>
    `;
    panel.querySelector('#ca-start-instant-all').addEventListener('click', () => {
      startSession({ title: 'Instant Practice — All Current Affairs 2026', questions: shuffle(getUniquePool(state.questions)), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
    });
    panel.querySelector('#ca-start-instant-verified').addEventListener('click', () => {
      const qs = state.questions.filter((q) => q.verificationStatus === 'PRIMARY_SOURCE_VERIFIED');
      startSession({ title: 'Instant Practice — Primary-Source Verified', questions: shuffle(qs), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
    });
    panel.querySelector('#ca-start-instant-seq').addEventListener('click', () => {
      startSession({ title: 'Instant Practice — Sequential (Q1–Q528)', questions: state.questions.slice(), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
    });
  }

  function renderTopicsPanel(panel) {
    panel.innerHTML = `
      <h2 style="margin-top:0;">📚 Topic-Wise Practice (${state.categories.length} Categories)</h2>
      <div class="ca-grid">
        ${state.categories.map((c) => `
          <div class="ca-card">
            <h3>${escapeHtml(c.name)}</h3>
            <p>${c.count} question${c.count === 1 ? '' : 's'}</p>
            <div style="display:flex; gap:6px; margin-top:auto; flex-wrap:wrap;">
              <button class="btn btn-primary btn-sm" data-topic-instant="${escapeHtml(c.name)}">Instant</button>
              <button class="btn btn-outline btn-sm" data-topic-timed="${escapeHtml(c.name)}">Timed</button>
            </div>
          </div>
        `).join('')}
      </div>
    `;
    panel.querySelectorAll('[data-topic-instant]').forEach((b) => {
      b.addEventListener('click', () => {
        const name = b.dataset.topicInstant;
        const qs = state.questions.filter((q) => q.topic === name);
        startSession({ title: `${name} — Instant Practice`, questions: shuffle(qs), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
      });
    });
    panel.querySelectorAll('[data-topic-timed]').forEach((b) => {
      b.addEventListener('click', () => {
        const name = b.dataset.topicTimed;
        const qs = shuffle(state.questions.filter((q) => q.topic === name));
        const mins = Math.max(5, Math.ceil(qs.length * 0.6));
        startSession({ title: `${name} — Timed Practice`, questions: qs, mode: 'test', durationMin: mins, negativeMark: DEFAULT_NEG });
      });
    });
  }

  function renderMonthsPanel(panel) {
    const undated = state.questions.filter((q) => !q.event_month).length;
    panel.innerHTML = `
      <h2 style="margin-top:0;">📅 Month-Wise Practice</h2>
      <p>Only questions with reliable event months are grouped here. <strong>${undated}</strong> year-only questions are excluded from month buckets to avoid fabricated months.</p>
      <div class="ca-grid">
        ${state.months.map((m) => `
          <div class="ca-card">
            <h3>${escapeHtml(m.label)}</h3>
            <p>${m.count} dated question${m.count === 1 ? '' : 's'}</p>
            <div style="display:flex; gap:6px; margin-top:auto;">
              <button class="btn btn-primary btn-sm" data-month="${escapeHtml(m.key)}">Practice</button>
            </div>
          </div>
        `).join('')}
      </div>
    `;
    panel.querySelectorAll('[data-month]').forEach((b) => {
      b.addEventListener('click', () => {
        const key = b.dataset.month;
        const m = state.months.find((x) => x.key === key);
        const qs = state.questions.filter((q) => q.event_month === key);
        startSession({ title: `${m ? m.label : key} — Current Affairs`, questions: shuffle(qs), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
      });
    });
  }

  function renderYearsPanel(panel) {
    panel.innerHTML = `
      <h2 style="margin-top:0;">🗓️ Year-Wise Practice</h2>
      <p>Grouped strictly by each question's actual event year (preserving historical context).</p>
      <div class="ca-grid">
        ${state.years.map((y) => `
          <div class="ca-card">
            <h3>Year ${y.year}</h3>
            <p>${y.count} question${y.count === 1 ? '' : 's'}</p>
            <div style="display:flex; gap:6px; margin-top:auto;">
              <button class="btn btn-primary btn-sm" data-year="${y.year}">Instant Practice</button>
            </div>
          </div>
        `).join('')}
      </div>
    `;
    panel.querySelectorAll('[data-year]').forEach((b) => {
      b.addEventListener('click', () => {
        const yr = Number(b.dataset.year);
        const qs = state.questions.filter((q) => q.event_year === yr);
        startSession({ title: `Current Affairs — ${yr}`, questions: shuffle(qs), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
      });
    });
  }

  function renderMixedPanel(panel) {
    const presets = [
      [10, 5, 'Quick Warm-Up'],
      [25, 15, 'Standard Drill'],
      [50, 30, 'Half-Century Mock'],
      [100, 60, 'Full Challenge'],
    ];
    panel.innerHTML = `
      <h2 style="margin-top:0;">🎯 Mixed Current Affairs Challenge</h2>
      <p>Uses only unique questions. Default internal practice marking: <strong>+1</strong> Correct, <strong>−1/3</strong> Incorrect, <strong>0</strong> Unattempted.</p>
      <div class="ca-grid">
        ${presets.map(([count, mins, label]) => `
          <div class="ca-card">
            <h3>${count} Questions · ${mins} min</h3>
            <p>${label}</p>
            <button class="btn btn-primary btn-sm" style="margin-top:auto;" data-mixed="${count}" data-mins="${mins}">Start Challenge →</button>
          </div>
        `).join('')}
      </div>
    `;
    panel.querySelectorAll('[data-mixed]').forEach((b) => {
      b.addEventListener('click', () => {
        const count = Number(b.dataset.mixed);
        const mins = Number(b.dataset.mins);
        const pool = shuffle(getUniquePool(state.questions)).slice(0, count);
        startSession({ title: `Mixed Current Affairs Challenge (${pool.length} Qs)`, questions: pool, mode: 'test', durationMin: mins, negativeMark: DEFAULT_NEG });
      });
    });
  }

  function renderCustomPanel(panel) {
    panel.innerHTML = `
      <h2 style="margin-top:0;">⚙️ Custom Test Builder</h2>
      <div class="ca-form-grid">
        <div class="ca-field">
          <label for="ca-topic">Topic</label>
          <select id="ca-topic">
            <option value="ALL">All Categories (${state.questions.length})</option>
            ${state.categories.map((c) => `<option value="${escapeHtml(c.name)}">${escapeHtml(c.name)} (${c.count})</option>`).join('')}
          </select>
        </div>
        <div class="ca-field">
          <label for="ca-year">Event Year</label>
          <select id="ca-year">
            <option value="ALL">All Years</option>
            ${state.years.map((y) => `<option value="${y.year}">${y.year} (${y.count})</option>`).join('')}
          </select>
        </div>
        <div class="ca-field">
          <label for="ca-month">Event Month</label>
          <select id="ca-month">
            <option value="ALL">All Months / Any</option>
            ${state.months.map((m) => `<option value="${escapeHtml(m.key)}">${escapeHtml(m.label)} (${m.count})</option>`).join('')}
          </select>
        </div>
        <div class="ca-field">
          <label for="ca-diff">Difficulty</label>
          <select id="ca-diff">
            <option value="ALL">All Levels</option>
            <option value="EASY">Easy</option>
            <option value="MODERATE">Moderate</option>
            <option value="DIFFICULT">Difficult</option>
          </select>
        </div>
        <div class="ca-field">
          <label for="ca-count">Question Count</label>
          <input id="ca-count" type="number" min="1" max="528" value="25" />
        </div>
        <div class="ca-field">
          <label for="ca-timer">Timer (minutes, 0 = untimed)</label>
          <input id="ca-timer" type="number" min="0" max="300" value="15" />
        </div>
        <div class="ca-field">
          <label for="ca-neg">Negative Marking</label>
          <select id="ca-neg">
            <option value="0.3333">−1/3 (Default Practice)</option>
            <option value="0.25">−0.25</option>
            <option value="0.5">−0.50</option>
            <option value="0">0 (No negative)</option>
          </select>
        </div>
        <div class="ca-field">
          <label for="ca-mode">Feedback Mode</label>
          <select id="ca-mode">
            <option value="test">Timed Test (feedback at end)</option>
            <option value="instant">Instant Feedback</option>
          </select>
        </div>
      </div>
      <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
        <button class="btn btn-primary" id="ca-start-custom">Launch Custom Test →</button>
        <span id="ca-custom-msg" class="text-muted"></span>
      </div>
    `;

    panel.querySelector('#ca-start-custom').addEventListener('click', () => {
      const topic = panel.querySelector('#ca-topic').value;
      const year = panel.querySelector('#ca-year').value;
      const month = panel.querySelector('#ca-month').value;
      const diff = panel.querySelector('#ca-diff').value;
      const count = Math.max(1, Number(panel.querySelector('#ca-count').value) || 10);
      const mins = Math.max(0, Number(panel.querySelector('#ca-timer').value) || 0);
      const neg = Number(panel.querySelector('#ca-neg').value);
      const mode = panel.querySelector('#ca-mode').value;

      let pool = state.questions.slice();
      if (topic !== 'ALL') pool = pool.filter((q) => q.topic === topic);
      if (year !== 'ALL') pool = pool.filter((q) => String(q.event_year) === year);
      if (month !== 'ALL') pool = pool.filter((q) => q.event_month === month);
      if (diff !== 'ALL') pool = pool.filter((q) => q.difficulty === diff);
      pool = shuffle(getUniquePool(pool)).slice(0, count);

      if (!pool.length) {
        panel.querySelector('#ca-custom-msg').textContent = 'No questions match the selected filters.';
        return;
      }
      startSession({ title: `Custom Test (${pool.length} Qs)`, questions: pool, mode, durationMin: mins, negativeMark: neg });
    });
  }

  function renderWeakPanel(panel) {
    const mistakeEntries = Object.keys(state.progress.mistakes)
      .map((id) => state.questions.find((q) => q.id === id))
      .filter(Boolean);

    if (!mistakeEntries.length) {
      panel.innerHTML = `
        <h2 style="margin-top:0;">🩹 Weak Topic Practice &amp; Mistake Notebook</h2>
        <p class="text-muted">No incorrect answers recorded yet. Attempt any Instant Practice or Mixed Challenge to build your personal mistake notebook.</p>
      `;
      return;
    }

    const topicCounts = {};
    mistakeEntries.forEach((q) => {
      topicCounts[q.topic] = (topicCounts[q.topic] || 0) + 1;
    });

    panel.innerHTML = `
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px; margin-bottom:1rem;">
        <div>
          <h2 style="margin:0;">🩹 Weak Topic Practice &amp; Mistake Notebook (${mistakeEntries.length})</h2>
          <p style="margin:0.2rem 0 0; opacity:0.85;">Top weak categories: ${Object.entries(topicCounts).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([t, c]) => `${escapeHtml(t)} (${c})`).join(' · ')}</p>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn btn-primary btn-sm" id="ca-practice-weak">Practice All Mistakes (${mistakeEntries.length})</button>
          <button class="btn btn-outline btn-sm" id="ca-clear-mistakes">Clear Notebook</button>
        </div>
      </div>
      ${mistakeEntries.map((q) => `
        <div class="ca-mistake-item">
          <div style="font-size:0.8rem; opacity:0.75; margin-bottom:0.35rem;">${escapeHtml(q.topic)} · ${escapeHtml(q.event_date)} · PDF Q${q.pdf_qnum}</div>
          <div style="margin-bottom:0.45rem;">${q.q}</div>
          <div style="font-size:0.9rem;"><strong>Correct Answer:</strong> ${escapeHtml(q.options[q.answer])}</div>
          <div style="font-size:0.85rem; opacity:0.85; margin-top:0.25rem;">${escapeHtml(q.explanation)}</div>
        </div>
      `).join('')}
    `;

    panel.querySelector('#ca-practice-weak').addEventListener('click', () => {
      startSession({ title: 'Weak Topic Practice — Mistake Notebook', questions: shuffle(mistakeEntries), mode: 'instant', durationMin: 0, negativeMark: DEFAULT_NEG });
    });
    panel.querySelector('#ca-clear-mistakes').addEventListener('click', () => {
      if (confirm('Clear your Current Affairs mistake notebook?')) {
        state.progress.mistakes = {};
        saveProgress();
        renderHub();
      }
    });
  }

  function startSession({ title, questions, mode, durationMin, negativeMark }) {
    clearTimer();
    state.session = {
      title,
      questions,
      mode,
      index: 0,
      answers: {},
      remainingSec: durationMin > 0 ? durationMin * 60 : 0,
      negativeMark: Number.isFinite(negativeMark) ? negativeMark : DEFAULT_NEG,
      finished: false,
      startedAt: Date.now(),
    };

    if (state.session.remainingSec > 0) {
      state.timerId = setInterval(() => {
        if (!state.session || state.session.finished) return clearTimer();
        state.session.remainingSec--;
        const timerEl = document.getElementById('ca-timer-el');
        if (timerEl) timerEl.textContent = `⏱ ${formatTime(state.session.remainingSec)}`;
        if (state.session.remainingSec <= 0) finishSession();
      }, 1000);
    }

    renderQuestion();
  }

  function renderQuestion() {
    const s = state.session;
    if (!s) return renderHub();
    const q = s.questions[s.index];
    const picked = s.answers[q.id];
    const showFeedback = s.mode === 'instant' && picked !== undefined;
    const letter = ['A', 'B', 'C', 'D'];

    ROOT.innerHTML = `
      <div class="section-box glass ca-runner">
        <div class="ca-runner-bar">
          <div>
            <strong>${escapeHtml(s.title)}</strong>
            <div style="font-size:0.82rem; opacity:0.8;">Question ${s.index + 1} of ${s.questions.length} · ${escapeHtml(q.topic)} · ${escapeHtml(q.event_date)}</div>
          </div>
          <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
            ${s.remainingSec > 0 ? `<span class="ca-timer" id="ca-timer-el">⏱ ${formatTime(s.remainingSec)}</span>` : ''}
            <button class="btn btn-outline btn-sm" id="ca-exit-btn">← Back to Hub</button>
          </div>
        </div>

        <div class="ca-badge-row" style="margin-top:0;">
          <span class="ca-pill">${escapeHtml(q.subtopic)}</span>
          <span class="ca-pill">${escapeHtml(q.difficulty)}</span>
          <span class="ca-pill">PDF p.${q.pdf_page} · Q${q.pdf_qnum}</span>
          ${q.verificationStatus === 'PRIMARY_SOURCE_VERIFIED' ? '<span class="ca-pill">✅ Primary-Verified</span>' : (q.verificationStatus === 'SECONDARY_VERIFIED' ? '<span class="ca-pill">🔎 Cross-Checked</span>' : '<span class="ca-pill">📄 PDF Key</span>')}
        </div>

        <div class="ca-question-box">${q.q}</div>

        <div class="ca-options">
          ${q.options.map((opt, idx) => {
            let cls = 'ca-option';
            if (showFeedback) {
              if (idx === q.answer) cls += ' correct';
              else if (idx === picked) cls += ' wrong';
            } else if (idx === picked) {
              cls += ' selected';
            }
            return `<button type="button" class="${cls}" data-opt="${idx}"><strong>(${letter[idx]})</strong> ${escapeHtml(opt)}</button>`;
          }).join('')}
        </div>

        ${showFeedback ? `
          <div class="ca-explanation">
            <strong>${picked === q.answer ? '✅ Correct!' : `❌ Incorrect — Correct Answer: (${letter[q.answer]}) ${escapeHtml(q.options[q.answer])}`}</strong><br />
            ${escapeHtml(q.explanation)}
            ${q.source_url ? `<br /><a href="${escapeHtml(q.source_url)}" target="_blank" rel="noopener noreferrer">Official source reference ↗</a>` : ''}
          </div>
        ` : ''}

        <div class="ca-actions">
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn btn-outline" id="ca-prev-btn" ${s.index === 0 ? 'disabled' : ''}>← Previous</button>
            <button class="btn btn-outline" id="ca-clear-btn" ${picked === undefined || s.mode === 'instant' ? 'disabled' : ''}>Clear</button>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            ${s.index < s.questions.length - 1
              ? `<button class="btn btn-primary" id="ca-next-btn">Next →</button>`
              : `<button class="btn btn-primary" id="ca-submit-btn">Finish &amp; View Result ✓</button>`}
            ${s.mode === 'test' ? `<button class="btn btn-outline" id="ca-submit-early">Submit Test</button>` : ''}
          </div>
        </div>
      </div>
    `;

    ROOT.querySelectorAll('[data-opt]').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (s.mode === 'instant' && s.answers[q.id] !== undefined) return;
        const idx = Number(btn.dataset.opt);
        s.answers[q.id] = idx;
        if (s.mode === 'instant') {
          const isOk = idx === q.answer;
          state.progress.attempted[q.id] = isOk;
          if (!isOk) state.progress.mistakes[q.id] = Date.now();
          else delete state.progress.mistakes[q.id];
          saveProgress();
        }
        renderQuestion();
      });
    });

    ROOT.querySelector('#ca-exit-btn').addEventListener('click', () => renderHub());
    ROOT.querySelector('#ca-prev-btn')?.addEventListener('click', () => { s.index--; renderQuestion(); });
    ROOT.querySelector('#ca-next-btn')?.addEventListener('click', () => { s.index++; renderQuestion(); });
    ROOT.querySelector('#ca-clear-btn')?.addEventListener('click', () => { delete s.answers[q.id]; renderQuestion(); });
    ROOT.querySelector('#ca-submit-btn')?.addEventListener('click', finishSession);
    ROOT.querySelector('#ca-submit-early')?.addEventListener('click', finishSession);
  }

  function finishSession() {
    const s = state.session;
    if (!s) return;
    clearTimer();
    s.finished = true;

    let correct = 0;
    let wrong = 0;
    let unattempted = 0;
    const topicStats = {};

    s.questions.forEach((q) => {
      const picked = s.answers[q.id];
      const ts = topicStats[q.topic] || { correct: 0, wrong: 0, total: 0 };
      ts.total++;
      if (picked === undefined) {
        unattempted++;
      } else if (picked === q.answer) {
        correct++;
        ts.correct++;
        state.progress.attempted[q.id] = true;
        delete state.progress.mistakes[q.id];
      } else {
        wrong++;
        ts.wrong++;
        state.progress.attempted[q.id] = false;
        state.progress.mistakes[q.id] = Date.now();
      }
      topicStats[q.topic] = ts;
    });

    const total = s.questions.length;
    const score = Math.round((correct - wrong * s.negativeMark) * 100) / 100;
    const pct = total ? Math.round((correct / total) * 1000) / 10 : 0;

    state.progress.history.push({
      title: s.title,
      date: new Date().toISOString(),
      total,
      correct,
      wrong,
      unattempted,
      score,
      percentage: pct,
    });
    if (state.progress.history.length > 50) state.progress.history = state.progress.history.slice(-50);
    saveProgress();

    // Sync summary with LAKSHYA global store for Overview & Download PDF report
    if (App && App.savePaperState) {
      try {
        App.savePaperState(PAPER_ID, {
          status: 'submitted',
          score,
          maxScore: total,
          percentage: pct,
          correct,
          incorrect: wrong,
          unattempted,
          submittedAt: new Date().toISOString(),
          answers: s.answers,
        });
      } catch (_) {
        // Ignore if store incompatible
      }
    }

    ROOT.innerHTML = `
      <div class="section-box glass ca-runner">
        <h2 style="margin-top:0;">🏁 ${escapeHtml(s.title)} — Result</h2>
        <p class="text-muted" style="margin-top:0;">Internal practice marking: +1 Correct, −${s.negativeMark.toFixed(2)} Incorrect, 0 Unattempted. No official recruitment cutoff applies.</p>
        <div class="ca-result-stats">
          <div class="ca-stat"><strong>${score} / ${total}</strong><span>Net Score</span></div>
          <div class="ca-stat"><strong>${pct}%</strong><span>Accuracy</span></div>
          <div class="ca-stat"><strong>${correct}</strong><span>Correct</span></div>
          <div class="ca-stat"><strong>${wrong}</strong><span>Incorrect</span></div>
          <div class="ca-stat"><strong>${unattempted}</strong><span>Unattempted</span></div>
        </div>
        <h3>Topic Breakdown</h3>
        <div class="ca-grid" style="margin-bottom:1rem;">
          ${Object.entries(topicStats).map(([t, st]) => `
            <div class="ca-card">
              <h3>${escapeHtml(t)}</h3>
              <p>${st.correct}/${st.total} correct · ${st.wrong} wrong</p>
            </div>
          `).join('')}
        </div>
        <div style="display:flex; gap:10px; flex-wrap:wrap;">
          <button class="btn btn-primary" id="ca-back-hub">← Back to Practice Hub</button>
          <a class="btn btn-outline" href="performance-overview.html">📊 Detailed Overview</a>
          <a class="btn btn-outline" href="download-result.html">📄 Download Result PDF</a>
        </div>
      </div>
    `;
    ROOT.querySelector('#ca-back-hub').addEventListener('click', () => renderHub());
  }

  document.addEventListener('DOMContentLoaded', init);
})();
