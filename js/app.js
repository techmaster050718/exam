/**
 * js/app.js
 * Shared helpers: storage, scoring, paper loading, theme, utilities.
 * Uses a simple IIFE module pattern exposed on window.App.
 */
(function () {
  'use strict';

  const startupSplash = document.getElementById('startup-splash');
  const startupStartedAt = performance.now();
  const startupMinimumDuration = 780;
  let startupFinished = false;
  let startupFallbackTimer;

  if (startupSplash) {
    startupSplash.querySelectorAll('img').forEach((image) => {
      image.addEventListener('error', () => {
        image.hidden = true;
        console.warn(`Startup splash asset failed to load: ${image.getAttribute('src')}`);
      }, { once: true });
    });
    startupFallbackTimer = window.setTimeout(finishStartup, 4500);
  }

  function finishStartup() {
    if (!startupSplash || startupFinished) return;
    startupFinished = true;
    window.clearTimeout(startupFallbackTimer);
    const remaining = Math.max(0, startupMinimumDuration - (performance.now() - startupStartedAt));
    window.setTimeout(() => {
      document.body.classList.remove('startup-pending');
      startupSplash.classList.add('is-dismissed');
      window.setTimeout(() => startupSplash.remove(), 520);
    }, remaining);
  }

  /* ── Storage Key ────────────────────────────────────────── */
  const STORAGE_KEY = 'ibps_mocktest_v1';
  const THEME_KEY   = 'ibps_mocktest_theme';
  const LANGUAGE_MODE_KEY = 'ibps_mocktest_language_mode';
  const LANGUAGE_MODE_EVENT = 'app:language-mode-change';
  const LANGUAGE_MODES = ['hi', 'en', 'both'];

  /* ── Storage Helpers ────────────────────────────────────── */
  function loadStore() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      return raw ? JSON.parse(raw) : {};
    } catch {
      return {};
    }
  }

  function saveStore(store) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
    } catch (e) {
      console.warn('localStorage write failed:', e);
    }
  }

  function getPaperState(paperId) {
    const store = loadStore();
    return store[paperId] || null;
  }

  function savePaperState(paperId, state) {
    const store = loadStore();
    store[paperId] = state;
    saveStore(store);
  }

  function clearPaperState(paperId) {
    const store = loadStore();
    delete store[paperId];
    saveStore(store);
  }

  function resetAll() {
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem(THEME_KEY);
    localStorage.removeItem(LANGUAGE_MODE_KEY);
  }

  /* ── Paper Loader ───────────────────────────────────────── */
  async function loadPapersList() {
    return await fetchJSON('data/papers.json');
  }

  async function loadSubjects() { return await fetchJSON('data/subjects.json'); }
  async function loadAnswerKey(filePath) { return await fetchJSON(filePath); }

  function mergeAnswerKey(paperData, answerKey) {
    if (!answerKey || !Array.isArray(answerKey.answers) || !paperData?.sections) return;
    const byId = new Map(answerKey.answers.map((entry) => [entry.id, entry]));
    paperData.sections.forEach((section) => {
      section.questions.forEach((question) => {
        const entry = byId.get(question.id);
        if (!entry) return;
        const optionIndex = { A: 0, B: 1, C: 2, D: 3, E: 4 }[entry.correct_answer];
        question.answer = optionIndex;
        question.explanation = entry.explanation;
      });
    });
  }
  async function loadSite() { return await fetchJSON('data/site.json'); }

  async function applyBranding() {
    const site = await loadSite();
    document.querySelectorAll('[data-site-name]').forEach((el) => { el.textContent = site.name; });
    document.querySelectorAll('[data-site-tagline]').forEach((el) => { el.textContent = site.tagline; });
    document.querySelectorAll('[data-site-footer]').forEach((el) => { el.textContent = site.footer; });
    const prefix = document.body.dataset.pageTitle;
    document.title = prefix ? `${prefix} – ${site.name}` : site.name;
    return site;
  }

  function normaliseSubjects(subjects, papers) {
    const listed = Array.isArray(subjects) ? subjects : [];
    const ids = new Set(listed.map((s) => s.id));
    if (papers.some((p) => !p.subject || !ids.has(p.subject))) {
      listed.push({ id: 'general', title: 'General', description: 'General practice papers', icon: '📚' });
    }
    return listed;
  }

  function subjectIdFor(paper, subjects) {
    return paper.subject && subjects.some((s) => s.id === paper.subject) ? paper.subject : 'general';
  }

  async function loadPaper(filePath) {
    return await fetchJSON(filePath);
  }

  async function fetchJSON(url) {
    let response;
    try {
      const separator = url.includes('?') ? '&' : '?';
      response = await fetch(`${url}${separator}v=${Date.now()}`, { cache: 'no-store' });
    } catch (err) {
      throw new FetchError(
        `Could not load "${url}".\n\nThis site uses fetch() which requires a local server on file:// URLs.\n\nPlease open this project with VS Code Live Server or run:\n  python -m http.server\nthen visit http://localhost:8000`,
        err
      );
    }
    if (!response.ok) {
      throw new FetchError(`HTTP ${response.status} loading "${url}"`, null);
    }
    return response.json();
  }

  class FetchError extends Error {
    constructor(msg, cause) {
      super(msg);
      this.name = 'FetchError';
      this.cause = cause;
    }
  }

  /* ── Question Flattening ────────────────────────────────── */
  /**
   * Returns flat array of question objects each with extra fields:
   * { sectionName, sectionIndex, localIndex, globalIndex, q, options, answer }
   */
  function flattenQuestions(paperData) {
    const flat = [];
    let globalIdx = 0;
    paperData.sections.forEach((section, sectionIndex) => {
      section.questions.forEach((q, localIndex) => {
        flat.push({
          ...q,
          type: q.type || 'MCQ',
          sectionName: section.name,
          sectionIndex,
          localIndex,
          globalIndex: globalIdx++,
        });
      });
    });
    return flat;
  }

  function getQuestionSearchText(question, paperMeta = {}) {
    const values = [
      question.q,
      question.options,
      question.sectionName,
      question.exam,
      question.subject,
      question.topic,
      question.year,
      question.shift,
      question.sourceType,
      question.sourceName,
      question.abbreviation,
      question.fullForm,
      question.sector,
      question.subsector,
      question.difficulty,
      paperMeta.title,
      paperMeta.subtitle,
      paperMeta.subject,
    ];
    return values.flat(Infinity).flatMap((value) => {
      if (typeof value === 'string' || typeof value === 'number') return [String(value)];
      if (value && typeof value === 'object') return Object.values(value).filter((entry) => typeof entry === 'string');
      return [];
    }).join(' ').toLocaleLowerCase();
  }

  function questionVisibilityKey(question, paperMeta = {}) {
    function normalise(value) {
      if (typeof value === 'string') {
        return value.normalize('NFKC')
          .toLocaleLowerCase()
          .replace(/[‘’]/g, "'")
          .replace(/[“”]/g, '"')
          .replace(/[\u2010-\u2015]/g, '-')
          .replace(/\s*\((?:choose the correct option|सही विकल्प चुनिए)\)\s*$/i, '')
          .replace(/\s+([,.;:!?])/g, '$1')
          .replace(/[.?!]+$/g, '')
          .replace(/\s+/g, ' ')
          .trim();
      }
      if (Array.isArray(value)) return value.map(normalise);
      if (value && typeof value === 'object') {
        return Object.keys(value).sort().reduce((result, key) => {
          result[key] = normalise(value[key]);
          return result;
        }, {});
      }
      return value ?? null;
    }

    return JSON.stringify([
      paperMeta.subject || question.subject || '',
      normalise(question.q),
      normalise(question.options || []),
    ]);
  }

  function filterGeneralQuestionPool(indexedQuestions) {
    const pyqTypes = new Set([
      'OFFICIAL_PYQ',
      'MEMORY_BASED_PYQ',
      'MEMORY_BASED_PAPER',
      'PYQ',
      'REAL_PYQ',
    ]);
    const isPyq = ({ paper, question }) => [
      question.sourceType,
      question.source_type,
      question.sourceLabel,
      question.source_label,
      question.category,
      question.source?.type,
      question.source?.sourceType,
      question.source?.source_type,
      question.source?.label,
      question.source?.source_label,
      paper.paperType,
      paper.sourceType,
      paper.source_type,
      paper.sourceLabel,
      paper.source_label,
      paper.category,
      paper.source?.type,
      paper.source?.sourceType,
      paper.source?.source_type,
      paper.source?.label,
      paper.source?.source_label,
    ].some((type) => pyqTypes.has(String(type || '').trim().toUpperCase()));
    const pyqKeys = new Set(
      indexedQuestions
        .filter(isPyq)
        .map(({ paper, question }) => questionVisibilityKey(question, paper))
    );

    return indexedQuestions.filter(({ paper, question }) =>
      !isPyq({ paper, question }) &&
      !pyqKeys.has(questionVisibilityKey(question, paper))
    );
  }

  /* ── Scoring ────────────────────────────────────────────── */
  function isAnswerCorrect(question, chosen) {
    if (chosen === undefined || chosen === null || chosen === '') return false;
    if (question.answer === undefined || question.answer === null) return false;
    const type = question.type || 'MCQ';

    if (type === 'MSQ') {
      if (!Array.isArray(chosen) || !Array.isArray(question.answer)) return false;
      const selected = [...new Set(chosen.map(Number))].sort((a, b) => a - b);
      const expected = [...new Set(question.answer.map(Number))].sort((a, b) => a - b);
      return selected.length === expected.length && selected.every((value, index) => value === expected[index]);
    }

    if (type === 'NAT') {
      const value = Number(String(chosen).trim());
      const expected = Number(question.answer);
      if (!Number.isFinite(value) || !Number.isFinite(expected)) return false;
      const tolerance = Number(question.tolerance ?? 0);
      return Math.abs(value - expected) <= Math.max(tolerance, Number.EPSILON * Math.max(1, Math.abs(expected)) * 4);
    }

    return Number(chosen) === Number(question.answer);
  }

  function hasAnswer(answer) {
    return Array.isArray(answer) ? answer.length > 0 : answer !== undefined && answer !== null && answer !== '';
  }

  function computeScore(questions, answers, paperMeta) {
    const correctMark  = paperMeta.correctMark  ?? 1;
    const negativeMark = paperMeta.negativeMark ?? 0.25;
    const totalMark    = questions.reduce((total, question) => total + (question.marks ?? correctMark), 0);

    let correct = 0, wrong = 0, unattempted = 0;
    let score = 0, penalty = 0;

    questions.forEach((q) => {
      const chosen = answers[q.globalIndex] ?? answers[String(q.globalIndex)];
      const marks = q.marks ?? correctMark;
      if (!hasAnswer(chosen) || q.answer === null || q.answer === undefined) {
        unattempted++;
      } else if (isAnswerCorrect(q, chosen)) {
        correct++;
        score += marks;
      } else {
        wrong++;
        if ((q.type || 'MCQ') === 'MCQ') {
          const deduction = q.negativeMark ?? negativeMark;
          score -= deduction;
          penalty += deduction;
        }
      }
    });

    score = Math.round(score * 100) / 100;
    penalty = Math.round(penalty * 100) / 100;
    const percentage  = totalMark > 0 ? Math.round((score / totalMark) * 10000) / 100 : 0;
    const attempted   = correct + wrong;
    const accuracy    = attempted > 0 ? Math.round((correct / attempted) * 10000) / 100 : 0;

    return { score, totalMark, percentage, correct, wrong, unattempted, penalty, accuracy, attempted };
  }

  function computeSectionStats(questions, answers, paperMeta) {
    const correctMark  = paperMeta.correctMark  ?? 1;
    const negativeMark = paperMeta.negativeMark ?? 0.25;
    const sections = {};

    questions.forEach((q) => {
      const name = q.sectionName;
      if (!sections[name]) {
        sections[name] = { name, total: 0, correct: 0, wrong: 0, unattempted: 0, marks: 0 };
      }
      const s = sections[name];
      s.total++;
      const chosen = answers[q.globalIndex] ?? answers[String(q.globalIndex)];
      const marks = q.marks ?? correctMark;
      if (!hasAnswer(chosen) || q.answer === null || q.answer === undefined) {
        s.unattempted++;
      } else if (isAnswerCorrect(q, chosen)) {
        s.correct++;
        s.marks += marks;
      } else {
        s.wrong++;
        if ((q.type || 'MCQ') === 'MCQ') s.marks -= q.negativeMark ?? negativeMark;
      }
    });

    return Object.values(sections).map((s) => {
      const totalMarks = questions.filter((question) => question.sectionName === s.name)
        .reduce((total, question) => total + (question.marks ?? correctMark), 0);
      return {
        ...s,
        marks:      Math.round(s.marks * 100) / 100,
        totalMarks,
        attempted:  s.correct + s.wrong,
        percentage: totalMarks > 0
          ? Math.round((Math.max(s.marks, 0) / totalMarks) * 10000) / 100
          : 0,
      };
    });
  }

  /* ── Time Helpers ───────────────────────────────────────── */
  function formatTime(totalSeconds) {
    const s = Math.max(0, Math.round(totalSeconds));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    if (h > 0) return `${pad(h)}:${pad(m)}:${pad(sec)}`;
    return `${pad(m)}:${pad(sec)}`;
  }

  function pad(n) { return String(n).padStart(2, '0'); }

  function formatDuration(totalSeconds) {
    const s = Math.max(0, Math.round(totalSeconds));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    const parts = [];
    if (h) parts.push(`${h}h`);
    if (m) parts.push(`${m}m`);
    if (sec || !parts.length) parts.push(`${sec}s`);
    return parts.join(' ');
  }

  function formatDate(isoString) {
    if (!isoString) return '—';
    const d = new Date(isoString);
    return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) +
      ' ' + d.toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' });
  }

  /* ── Text Sanitisation & Rendering ─────────────────────── */
  /**
   * Safely renders question text. Escapes HTML, then converts:
   *   ^x or ^10 or ^(expr)  ->  <sup>...</sup>
   */
  function renderText(raw) {
    if (!raw) return '';
    // Escape HTML special characters
    const escaped = String(raw)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
    // Convert superscripts: ^(expression) or ^alphanumeric
    return escaped
      .replace(/\^\(([^)]+)\)/g, '<sup>$1</sup>')
      .replace(/\^([A-Za-z0-9]+)/g, '<sup>$1</sup>');
  }

  /* ── DOM Helpers ────────────────────────────────────────── */
  function qs(selector, parent = document) { return parent.querySelector(selector); }
  function qsa(selector, parent = document) { return [...parent.querySelectorAll(selector)]; }

  function el(tag, attrs = {}, ...children) {
    const elem = document.createElement(tag);
    Object.entries(attrs).forEach(([k, v]) => {
      if (k === 'className') elem.className = v;
      else if (k === 'dataset') Object.assign(elem.dataset, v);
      else if (k === 'style') Object.assign(elem.style, v);
      else if (k.startsWith('on')) elem.addEventListener(k.slice(2).toLowerCase(), v);
      else elem.setAttribute(k, v);
    });
    children.forEach((c) => {
      if (c === null || c === undefined) return;
      if (typeof c === 'string' || typeof c === 'number') {
        elem.appendChild(document.createTextNode(String(c)));
      } else {
        elem.appendChild(c);
      }
    });
    return elem;
  }

  function renderBilingualText(raw) {
    const wrapper = el('span', { className: 'bilingual-text' });
    if (typeof raw === 'string') {
      const source = el('span', { className: 'bilingual-line' },
        el('span', { className: 'bilingual-label' }, 'Source'),
        el('span', { className: 'bilingual-value' })
      );
      source.querySelector('.bilingual-value').innerHTML = renderText(raw);
      wrapper.classList.add('translation-pending');
      wrapper.append(
        source,
        el('span', { className: 'translation-status', role: 'note' }, 'Hindi + English translation pending')
      );
      return wrapper;
    }

    const hindi = typeof raw?.hi === 'string' && raw.hi.trim() ? raw.hi : null;
    const english = typeof raw?.en === 'string' && raw.en.trim() ? raw.en : null;
    const mode = getLanguageMode();
    const makeLine = (language, value, missing) => {
      const label = language === 'hi' ? 'हिंदी' : language === 'en' ? 'English' : 'Source';
      const line = el('span', { className: `bilingual-line${language === 'source' ? '' : ` language-${language}`}` },
        el('span', { className: 'bilingual-label' }, label),
        el('span', { className: value ? 'bilingual-value' : 'bilingual-value translation-missing' })
      );
      line.querySelector('.bilingual-value').innerHTML = renderText(value || missing);
      return line;
    };

    if (mode !== 'both') {
      const preferred = mode === 'hi' ? hindi : english;
      const fallbackLanguage = mode === 'hi' ? 'en' : 'hi';
      const fallback = fallbackLanguage === 'hi' ? hindi : english;
      const language = preferred ? mode : fallback ? fallbackLanguage : mode;
      const value = preferred || fallback;
      wrapper.appendChild(
        makeLine(language, value, mode === 'hi' ? 'हिंदी अनुवाद उपलब्ध नहीं' : 'English translation unavailable')
      );
      if (!preferred && value) wrapper.classList.add('language-fallback');
      if (!value) wrapper.classList.add('translation-pending');
      return wrapper;
    }

    [
      ['hi', hindi, 'हिंदी अनुवाद उपलब्ध नहीं'],
      ['en', english, 'English translation unavailable'],
    ].forEach(([language, value, missing]) => wrapper.appendChild(makeLine(language, value, missing)));
    if (!hindi || !english) wrapper.classList.add('translation-pending');
    return wrapper;
  }

  function showError(container, title, message, extra = '') {
    container.innerHTML = `
      <div class="error-screen">
        <div class="error-icon">⚠️</div>
        <div class="error-title">${title}</div>
        <div class="error-message">${message}</div>
        ${extra ? `<pre class="error-code">${extra}</pre>` : ''}
        <a href="index.html" class="btn btn-primary">← Back to Home</a>
      </div>`;
  }

  function showLoading(container, message = 'Loading…') {
    container.innerHTML = `
      <div class="loading-screen">
        <div class="spinner" role="status" aria-label="Loading"></div>
        <div class="loading-text">${message}</div>
      </div>`;
  }

  /* ── Toast ──────────────────────────────────────────────── */
  let toastContainer = null;
  function ensureToastContainer() {
    if (!toastContainer) {
      toastContainer = el('div', { className: 'toast-container', 'aria-live': 'polite' });
      document.body.appendChild(toastContainer);
    }
  }

  function showToast(message, type = '', duration = 2800) {
    ensureToastContainer();
    const t = el('div', { className: `toast ${type ? 'toast-' + type : ''}` });
    t.textContent = message;
    toastContainer.appendChild(t);
    setTimeout(() => {
      t.classList.add('toast-out');
      t.addEventListener('animationend', () => t.remove(), { once: true });
    }, duration);
  }

  /* ── Theme ──────────────────────────────────────────────── */
  function initTheme() {
    const saved = localStorage.getItem(THEME_KEY);
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const theme = saved || (prefersDark ? 'dark' : 'light');
    document.documentElement.dataset.theme = theme;
    return theme;
  }

  function toggleTheme() {
    const current = document.documentElement.dataset.theme;
    const next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    localStorage.setItem(THEME_KEY, next);
    return next;
  }

  function getTheme() { return document.documentElement.dataset.theme || 'light'; }

  function getLanguageMode() {
    const saved = localStorage.getItem(LANGUAGE_MODE_KEY);
    return LANGUAGE_MODES.includes(saved) ? saved : 'both';
  }

  function initLanguageMode() {
    const mode = getLanguageMode();
    document.documentElement.dataset.languageMode = mode;
    const selector = qs('#language-mode');
    if (!selector) return mode;
    selector.value = mode;
    selector.addEventListener('change', () => {
      const next = selector.value;
      if (!LANGUAGE_MODES.includes(next)) {
        selector.value = getLanguageMode();
        return;
      }
      localStorage.setItem(LANGUAGE_MODE_KEY, next);
      document.documentElement.dataset.languageMode = next;
      window.dispatchEvent(new CustomEvent(LANGUAGE_MODE_EVENT, { detail: { mode: next } }));
    });
    return mode;
  }

  /* ── URL Helpers ────────────────────────────────────────── */
  function getParam(name) {
    return new URLSearchParams(window.location.search).get(name);
  }

  /* ── Progress Calculations ──────────────────────────────── */
  function getOverallProgress(papersList) {
    const store = loadStore();
    const practicePapers = papersList.filter((paper) => paper.contentMode !== 'EXTERNAL_SOURCE' && paper.file);
    let completed = 0, totalPct = 0, bestPaper = null, bestPct = -Infinity;

    practicePapers.forEach((p) => {
      const state = store[p.id];
      if (state && state.status === 'submitted') {
        completed++;
        totalPct += state.percentage || 0;
        if ((state.percentage || 0) > bestPct) {
          bestPct = state.percentage || 0;
          bestPaper = { title: p.title, pct: state.percentage };
        }
      }
    });

    const avg = completed > 0 ? Math.round((totalPct / completed) * 10) / 10 : 0;
    return { completed, total: practicePapers.length, avg, bestPaper };
  }

  /* ── Expose ─────────────────────────────────────────────── */
  window.App = {
    // Storage
    loadStore, saveStore, getPaperState, savePaperState, clearPaperState,
    resetAll,
    // Data
    loadPapersList, loadPaper, loadSubjects, loadSite, loadAnswerKey, mergeAnswerKey, applyBranding, normaliseSubjects, subjectIdFor, flattenQuestions, getQuestionSearchText, questionVisibilityKey, filterGeneralQuestionPool,
    // Scoring
    computeScore, computeSectionStats, isAnswerCorrect,
    // Time
    formatTime, formatDuration, formatDate, pad,
    // Text
    renderText, renderBilingualText, getLanguageMode, initLanguageMode,
    // DOM
    qs, qsa, el, showError, showLoading,
    finishStartup,
    // Toast
    showToast,
    // Theme
    initTheme, toggleTheme, getTheme,
    LANGUAGE_MODE_EVENT,
    // URL
    getParam,
    // Progress
    getOverallProgress,
    // Errors
    FetchError,
  };
})();
