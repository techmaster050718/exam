/**
 * js/test.js
 * Exam screen logic: timer, question navigation, palette,
 * keyboard shortcuts, auto-save, submit.
 */
(function () {
  'use strict';

  const { App } = window;
  const QUESTION_TIMER_DURATION_MS = 120_000;
  const MATH_TOPIC_PATTERN = /\b(?:math(?:ematics|s)?|geometry|mensuration|arithmetic|quantitative aptitude|numerical ability|simplification|number system|number theory|algebra|trigonometry|probability|statistics|permutation|combination|data interpretation|percentage|profit|interest|ratio|proportion|time and work|time, speed|speed and distance|area and perimeter)\b/i;
  const themeToggle = App.qs('#theme-toggle');
  App.initTheme();
  App.initLanguageMode();
  if (themeToggle) {
    themeToggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    themeToggle.addEventListener('click', () => {
      themeToggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    });
  }

  /* ── State ──────────────────────────────────────────────── */
  let paperMeta    = null;
  let paperData    = null;
  let questions    = [];   // flat array
  let paperStateKey = null;
  let practiceParams = null;
  let timedMode = false;
  let state        = null; // from localStorage
  let timerID      = null;
  let questionTimerIntervalID = null;
  let questionTimerAdvanceTimeoutID = null;
  let autoSubmitTimeoutID = null;
  let activeQuestionTimerIndex = null;
  let renderedQuestionIndex = null;
  let currentIdx   = 0;
  let isSubmitted  = false;
  let timerFiveMinuteWarningPlayed = false;
  let timerOneMinuteWarningPlayed = false;

  /* ── Boot ───────────────────────────────────────────────── */
  document.addEventListener('DOMContentLoaded', async () => {
    App.applyBranding().catch(() => {});

    const paperId = App.getParam('paper');
    if (!paperId) { window.location.href = 'index.html'; return; }

    const mainEl = App.qs('#test-main');
    // Keep the pre-rendered exam controls in the DOM; replacing this container
    // with a loading screen would remove every element buildUI needs to wire up.
    App.qs('#q-text').textContent = 'Loading exam…';

    try {
      const papers = await App.loadPapersList();
      paperMeta = App.getPaperState(paperId)?.grammar || papers.find((p) => p.id === paperId);
      if (!paperMeta) throw new Error(`Paper "${paperId}" not found in papers.json`);

      paperData = await App.loadPaper(paperMeta.file);
      if (paperMeta.answerKey) {
        const answerKey = await App.loadAnswerKey(paperMeta.answerKey);
        App.mergeAnswerKey(paperData, answerKey);
      }
      if (paperMeta.id === 'ssb-oir-practice-100') {
        const sectionParam = App.getParam('oir-section');
        const topicParam = App.getParam('oir-topic');
        const sectionIndex = sectionParam === null ? null : Number(sectionParam);
        timedMode = App.getParam('timed') === '1';
        paperStateKey = App.getPracticeStateKey(paperId, sectionIndex, topicParam, timedMode);
        practiceParams = new URLSearchParams();
        if (sectionIndex !== null) practiceParams.set('oir-section', String(sectionIndex));
        if (topicParam) practiceParams.set('oir-topic', topicParam);
        if (timedMode) practiceParams.set('timed', '1');
        paperData = App.filterQuestionSections(paperData, sectionIndex, topicParam);
        if (!paperData.sections.length) throw new Error('No questions match the selected OIR practice filter.');
      } else if (paperMeta.id === 'cgcat-topic-bank') {
        const sectionParam = App.getParam('cgcat-section');
        const topicParam = App.getParam('cgcat-topic');
        const subtopicParam = App.getParam('cgcat-subtopic');
        timedMode = App.getParam('timed') === '1';
        paperStateKey = `${paperId}::cgcat::${sectionParam || 'all'}::${topicParam || 'all'}::${subtopicParam || 'all'}::${timedMode ? 'timed' : 'practice'}`;
        practiceParams = new URLSearchParams();
        if (sectionParam) practiceParams.set('cgcat-section', sectionParam);
        if (topicParam) practiceParams.set('cgcat-topic', topicParam);
        if (subtopicParam) practiceParams.set('cgcat-subtopic', subtopicParam);
        if (timedMode) practiceParams.set('timed', '1');
        paperData = {
          ...paperData,
          sections: paperData.sections.map((section) => ({
            ...section,
            questions: section.questions.filter((question) =>
              (!sectionParam || section.name === sectionParam) &&
              (!topicParam || question.topic === topicParam) &&
              (!subtopicParam || question.subtopic === subtopicParam)
            ),
          })).filter((section) => section.questions.length),
        };
        if (!paperData.sections.length) throw new Error('No CGCAT questions match the selected topic filters.');
          if (timedMode) paperMeta.durationMin = Math.max(10, Math.ceil(paperData.sections.reduce((n, section) => n + section.questions.length, 0) / 2));
      } else if (paperMeta.sscCpo) {
        document.body.classList.add('cpo-test');
        timedMode = true;
        const cpoSectionParam = paperId.endsWith('subject-practice') ? App.getParam('cpo-section') : null;
        practiceParams = new URLSearchParams();
        if (timedMode) practiceParams.set('timed', '1');
        if (cpoSectionParam) practiceParams.set('cpo-section', cpoSectionParam);
        if (cpoSectionParam) {
          paperData = {
            ...paperData,
            sections: paperData.sections.filter((section) => section.name === cpoSectionParam),
          };
        }
        if (cpoSectionParam && paperData.sections.length) {
          paperMeta.durationMin = Math.ceil(paperData.sections[0].questions.length * 0.6);
        }
        if (paperData.sections.some(section => section.questions.some(q => q.reviewRequired))) {
          throw new Error('This set is unavailable while flagged questions are reviewed.');
        }
        if (!paperData.sections.length) throw new Error('No SSC CPO questions match the selected section.');
        paperStateKey = `${paperId}::ssc-cpo-v2::${cpoSectionParam || 'all'}::${timedMode ? 'timed' : 'practice'}`;
      } else if (paperMeta.id === 'master-aptitude-reasoning-science') {
        const filters = {
          category: App.getParam('master-category'),
          topic: App.getParam('master-topic'),
          difficulty: App.getParam('master-difficulty'),
          exam: App.getParam('master-exam'),
          format: App.getParam('master-format'),
        };
        timedMode = App.getParam('timed') === '1';
        paperStateKey = `${paperId}::master::${JSON.stringify(filters)}::${timedMode ? 'timed' : 'practice'}`;
        paperData = {
          ...paperData,
          sections: paperData.sections.map((section) => ({
            ...section,
            questions: section.questions.filter((question) =>
              (!filters.category || (question.category || section.name) === filters.category) &&
              (!filters.topic || question.topic === filters.topic) &&
              (!filters.difficulty || question.difficulty === filters.difficulty) &&
              (!filters.exam || (Array.isArray(question.examTags) && question.examTags.includes(filters.exam))) &&
              (!filters.format || (question.questionType || question.formatTag) === filters.format)
            ),
          })).filter((section) => section.questions.length),
        };
        if (!paperData.sections.length) throw new Error('No questions match the selected Master Practice filters.');
      } else if (paperMeta.militaryTest) {
        timedMode = true;
        const categoryParam = App.getParam('military-category');
        let filtered = App.flattenQuestions(paperData);
        if (categoryParam && categoryParam !== 'Mixed') {
          filtered = filtered.filter((question) => question.category === categoryParam);
        }
        if (paperId === 'military-mottos-quick') {
          filtered = filtered.slice(0, 15);
        } else if (paperId === 'military-mottos-war-cries') {
          filtered = filtered.filter((question) => question.category === 'War Cries').slice(0, 25);
        } else if (paperId === 'military-mottos-armed-capf') {
          filtered = filtered.filter((question) => ['Armed Forces','CAPF','Special Force'].includes(question.category)).slice(0, 25);
        } else if (paperId === 'military-mottos-regiments') {
          filtered = filtered.filter((question) => question.category === 'Regiment').slice(0, 25);
        } else if (paperId === 'military-mottos-special-corps') {
          filtered = filtered.filter((question) => ['Special Force','Army Corps','Special Formation'].includes(question.category)).slice(0, 25);
        } else if (paperId === 'military-mottos-advanced') {
          filtered = filtered.filter((question) => question.category === 'Advanced Statement and Matching').slice(0, 30);
        } else if (paperId === 'military-mottos-mixed') {
          filtered = filtered.slice(0, 50);
        } else if (paperId === 'military-mottos-master') {
          filtered = filtered.slice(0, 100);
        }
        if (!filtered.length) throw new Error('No military knowledge questions match this test.');
        paperData = { sections: [{ name: 'Military Mottos & War Cries', questions: filtered }] };
        paperMeta.durationMin = Number(paperMeta.durationMin) || 30;
        paperStateKey = `${paperId}::military::${categoryParam || 'mixed'}::timed`;
      } else {
        paperStateKey = paperId;
      }
      if (paperMeta.imd) {
        document.body.classList.add('imd-test');
        timedMode = true;
        App.qs('#btn-next').textContent = 'Save & Next →';
        App.qs('#btn-next-sticky').textContent = 'Save & Next';
        App.qs('#btn-clear').textContent = 'Clear Response';
      }
      questions = App.flattenQuestions(paperData);

      state = App.getPaperState(paperStateKey);

      // If not yet started, initialize fresh state for this paper
      if (!state) {
        state = {
          status: 'in_progress',
          answers: {},
          marked: [],
          visited: [],
          currentQuestion: 0,
          startedAt: new Date().toISOString(),
          totalQuestions: questions.length,
          attempts: [],
        };
        App.savePaperState(paperStateKey, state);
      }

      // If already submitted, redirect to result
      if (state.status === 'submitted') {
        const questionParam = App.getParam('question');
        const questionQuery = questionParam === null ? '' : `&question=${encodeURIComponent(questionParam)}`;
        const practiceQuery = practiceParams?.toString();
        window.location.href = `result.html?paper=${paperId}${questionQuery}${practiceQuery ? `&${practiceQuery}` : ''}`;
        return;
      }

      isSubmitted = false;
      const savedCurrentIdx = Number.isInteger(Number(state.currentQuestion))
        ? Number(state.currentQuestion)
        : 0;
      const requestedQuestion = App.getParam('question');
      const requestedIndex = requestedQuestion === null ? NaN : Number(requestedQuestion);
      currentIdx = Number.isInteger(requestedIndex) && requestedIndex >= 0 && requestedIndex < questions.length
        ? requestedIndex
        : savedCurrentIdx;

      // Ensure required state arrays exist (for older/migrated states)
      if (!state.visited) state.visited = [];
      if (!state.marked)  state.marked  = [];
      if (!state.answers) state.answers = {};
      if (!state.attempts) state.attempts = [];
      if (!state.questionTimers) state.questionTimers = {};
      if (!state.questionStatuses) state.questionStatuses = {};

      if (currentIdx !== savedCurrentIdx) pausePersistedQuestionTimer(savedCurrentIdx);

      // Update total questions in state (in case it changed)
      state.totalQuestions = questions.length;
      App.savePaperState(paperStateKey, state);

      buildUI();
      startTimer();
      App.Sound?.play('timerStart');
      renderPalette();
      renderQuestion(currentIdx);
      updateCounters();
      window.addEventListener(App.LANGUAGE_MODE_EVENT, () => renderQuestion(currentIdx));
      document.addEventListener('visibilitychange', handleQuestionTimerVisibility);

      // Keyboard shortcuts
      document.addEventListener('keydown', handleKeyDown);

      // Warn before unload
      window.addEventListener('beforeunload', (e) => {
        if (!isSubmitted) {
          e.preventDefault();
          e.returnValue = 'Your test is in progress. Are you sure you want to leave?';
        }
      });

    } catch (err) {
      App.showError(mainEl, 'Failed to load paper', err.message.replace(/\n/g, '<br>'), err.stack || '');
    }
    App.finishStartup();
  });

  /* ── UI Builder ─────────────────────────────────────────── */
  function bindClick(selector, handler) {
    const element = App.qs(selector);
    if (!element) {
      console.warn(`test.js: missing UI element ${selector}`);
      return;
    }
    element.addEventListener('click', handler);
  }

  function buildUI() {
    // Set title
    App.qs('#test-title').textContent = paperMeta.title;

    // Section tabs
    const tabsEl = App.qs('#section-tabs');
    tabsEl.innerHTML = '';
    paperData.sections.forEach((sec, si) => {
      const btn = App.el('button', { className: 'section-tab', dataset: { sectionIndex: si } }, sec.name);
      btn.addEventListener('click', () => jumpToSection(si));
      tabsEl.appendChild(btn);
    });

    // Palette toggle (mobile)
    bindClick('#palette-toggle-btn', openPalette);
    bindClick('#palette-overlay', closePalette);
    bindClick('#palette-close-btn', closePalette);

    // Prev / Next / Clear / Mark buttons (desktop)
    bindClick('#btn-prev', () => navigate(-1));
    bindClick('#btn-next', () => navigate(1));
    bindClick('#btn-clear', clearSelection);
    bindClick('#btn-mark', toggleMark);

    // Sticky bottom nav (mobile)
    bindClick('#btn-prev-sticky', () => navigate(-1));
    bindClick('#btn-next-sticky', () => navigate(1));
    bindClick('#btn-mark-sticky', toggleMark);
    bindClick('#btn-palette-open', openPalette);
    const questionSearch = App.qs('#question-search');
    if (questionSearch) questionSearch.addEventListener('input', renderPalette);

    // Submit buttons
    bindClick('#btn-submit', openSubmitModal);
    bindClick('#btn-submit-sticky', openSubmitModal);
    bindClick('#btn-submit-sidebar', openSubmitModal);
    bindClick('#modal-cancel', closeSubmitModal);
    bindClick('#modal-confirm', confirmSubmit);

    // Click backdrop to close modal
    const submitModal = App.qs('#submit-modal');
    if (submitModal) {
      submitModal.addEventListener('click', (e) => {
        if (e.target === submitModal) closeSubmitModal();
      });
    } else {
      console.warn('test.js: missing UI element #submit-modal');
    }
  }

  /* ── Timer ──────────────────────────────────────────────── */
  // Derive deadlines from the saved start so background tabs cannot extend a section.
  function currentCpoSlot() {
    if (!paperMeta.sscCpo || paperMeta.id.endsWith('subject-practice')) return null;
    let elapsed = Math.max(0, Math.floor((Date.now() - Date.parse(state.startedAt)) / 1000));
    let first = 0;
    for (const [index, section] of paperData.sections.entries()) {
      const duration = section.durationMin * 60;
      if (elapsed < duration) return { index, first, remaining: duration - elapsed };
      elapsed -= duration;
      first += section.questions.length;
    }
    return { index: -1, remaining: 0 };
  }

  function cpoLocked() {
    const slot = currentCpoSlot();
    return slot && questions[currentIdx]?.sectionIndex !== slot.index;
  }

  function startTimer() {
    if (paperMeta.groups && !paperMeta.durationMin) return updateTimerDisplayText('Untimed practice');
    if ((paperMeta.id === 'ssb-oir-practice-100' || paperMeta.id === 'cgcat-topic-bank') && !timedMode) {
      updateTimerDisplayText('Untimed practice');
      return;
    }
    const durationSec = (paperMeta.durationMin || 60) * 60;
    const initialRemaining = getRemainingSeconds(durationSec);
    if (initialRemaining <= 0) {
      updateTimerDisplay(0);
      autoSubmit();
      return;
    }
    updateTimerDisplay(initialRemaining);

    timerID = setInterval(() => {
      const remaining = getRemainingSeconds(durationSec);
      updateTimerDisplay(remaining);
      const slot = currentCpoSlot();
      if (slot && remaining > 0) {
        if (questions[currentIdx].sectionIndex !== slot.index) renderQuestion(slot.first);
        const timer = App.qs('#timer');
        timer.textContent = `Total ${App.formatTime(remaining)} · Part ${App.formatTime(slot.remaining)}`;
        timer.setAttribute('aria-label', timer.textContent);
      }
      if (remaining <= 0) {
        clearInterval(timerID);
        autoSubmit();
      }
    }, 500);
  }

  function updateTimerDisplayText(text) {
    const timer = App.qs('#timer');
    timer.textContent = `⏱ ${text}`;
    timer.setAttribute('aria-label', text);
    timer.classList.remove('warning', 'danger');
  }

  function getRemainingSeconds(durationSec) {
    const startedAt = new Date(state.startedAt).getTime();
    const elapsed   = Math.floor((Date.now() - startedAt) / 1000);
    return Math.max(0, durationSec - elapsed);
  }

  function updateTimerDisplay(remaining) {
    const el   = App.qs('#timer');
    const text = App.formatTime(remaining);
    el.textContent = '⏱ ' + text;
    el.setAttribute('aria-label', 'Time remaining: ' + text);

    el.classList.remove('warning', 'danger');
    if (remaining <= 60) {
      el.classList.add('danger');
      if (!timerOneMinuteWarningPlayed) {
        timerOneMinuteWarningPlayed = true;
        App.Sound?.play('timer1', 'high');
      }
    } else if (remaining <= 300) {
      el.classList.add('warning');
      if (!timerFiveMinuteWarningPlayed) {
        timerFiveMinuteWarningPlayed = true;
        App.Sound?.play('timer5', 'high');
      }
    }
  }

  function isTimedMathQuestion(question) {
    if (paperMeta.groups) return false;
    if (paperMeta.id === 'ssb-oir-practice-100' && !timedMode) return false;
    if (paperMeta.sscCpo || paperMeta.imd) return false;
    if (paperMeta.subject === 'geometry') return true;
    const classifiedTopics = [question.topic, question.subtopic].filter(Boolean);
    if (classifiedTopics.length) {
      return classifiedTopics.some((topic) => MATH_TOPIC_PATTERN.test(String(topic)));
    }
    return MATH_TOPIC_PATTERN.test(String(question.sectionName || ''));
  }

  function isQuestionExpired(idx) {
    if (state.questionStatuses?.[idx] === 'TIME_EXPIRED') return true;
    const timer = state.questionTimers?.[idx];
    if (timer?.status === 'expired') return true;
    if (timer?.status === 'running' && Number.isFinite(timer.deadlineAt) && timer.deadlineAt <= Date.now()) {
      expireQuestion(idx);
      return true;
    }
    return false;
  }

  function pausePersistedQuestionTimer(idx) {
    const timer = state.questionTimers[idx];
    if (!timer || timer.status !== 'running' || !Number.isFinite(timer.deadlineAt)) return;
    const remainingMs = timer.deadlineAt - Date.now();
    delete timer.deadlineAt;
    if (remainingMs <= 0) {
      timer.status = 'expired';
      timer.remainingMs = 0;
      timer.expiredAt = Date.now();
      state.questionStatuses[idx] = 'TIME_EXPIRED';
    } else {
      timer.status = 'paused';
      timer.remainingMs = Math.min(QUESTION_TIMER_DURATION_MS, remainingMs);
    }
    App.savePaperState(paperStateKey, state);
  }

  function formatQuestionTime(seconds) {
    const minutes = Math.floor(seconds / 60);
    const remainder = seconds % 60;
    return `${String(minutes).padStart(2, '0')}:${String(remainder).padStart(2, '0')}`;
  }

  function updateQuestionTimerDisplay(seconds, expired = false) {
    const timer = App.qs('#question-countdown');
    const label = App.qs('#question-countdown-text');
    const progress = App.qs('#question-countdown-progress');
    if (!timer || !label || !progress) return;

    label.textContent = formatQuestionTime(seconds);
    timer.setAttribute('aria-label', expired ? 'Question time expired' : `${formatQuestionTime(seconds)} remaining for this question`);
    timer.classList.toggle('warning', !expired && seconds <= 30 && seconds > 10);
    timer.classList.toggle('danger', !expired && seconds <= 10);
    timer.classList.toggle('expired', expired);
    const circumference = 100.53;
    const fraction = Math.max(0, Math.min(1, seconds / (QUESTION_TIMER_DURATION_MS / 1000)));
    progress.style.strokeDashoffset = String(circumference * (1 - fraction));
  }

  function hideQuestionTimer() {
    const timer = App.qs('#question-countdown');
    if (timer) {
      timer.hidden = true;
      timer.classList.remove('warning', 'danger', 'expired');
    }
  }

  function disableExpiredQuestionInputs(idx) {
    if (idx !== currentIdx) return;
    const input = App.qs('#nat-answer');
    if (input) input.disabled = true;
    App.qsa('#options-list .option-item').forEach((option) => {
      option.setAttribute('aria-disabled', 'true');
      option.setAttribute('tabindex', '-1');
    });
    const clearButton = App.qs('#btn-clear');
    if (clearButton) clearButton.disabled = true;
  }

  function scheduleQuestionTimerAdvance(idx) {
    if (idx !== currentIdx || questionTimerAdvanceTimeoutID !== null) return;
    questionTimerAdvanceTimeoutID = window.setTimeout(() => {
      questionTimerAdvanceTimeoutID = null;
      if (isSubmitted || currentIdx !== idx) return;
      const nextIdx = findNextUnexpiredQuestion(idx + 1);
      if (nextIdx === -1) autoSubmit();
      else renderQuestion(nextIdx);
    }, 650);
  }

  function expireQuestion(idx) {
    if (state.questionStatuses?.[idx] === 'TIME_EXPIRED') {
      scheduleQuestionTimerAdvance(idx);
      return;
    }

    const timer = state.questionTimers[idx] || {};
    timer.status = 'expired';
    timer.remainingMs = 0;
    timer.expiredAt = Date.now();
    delete timer.deadlineAt;
    state.questionTimers[idx] = timer;
    state.questionStatuses[idx] = 'TIME_EXPIRED';

    if (activeQuestionTimerIndex === idx) {
      window.clearInterval(questionTimerIntervalID);
      questionTimerIntervalID = null;
      activeQuestionTimerIndex = null;
    }

    saveState();
    if (idx !== currentIdx) return;
    updateQuestionTimerDisplay(0, true);
    disableExpiredQuestionInputs(idx);
    scheduleQuestionTimerAdvance(idx);
  }

  function findNextUnexpiredQuestion(startIdx) {
    for (let idx = startIdx; idx < questions.length; idx += 1) {
      if (!isQuestionExpired(idx)) return idx;
    }
    return -1;
  }

  function pauseQuestionTimer(idx) {
    if (activeQuestionTimerIndex !== idx) return;
    window.clearInterval(questionTimerIntervalID);
    questionTimerIntervalID = null;
    activeQuestionTimerIndex = null;

    const timer = state.questionTimers[idx];
    if (!timer || timer.status !== 'running') return;
    const remainingMs = timer.deadlineAt - Date.now();
    if (remainingMs <= 0) {
      expireQuestion(idx);
      return;
    }
    timer.status = 'paused';
    timer.remainingMs = Math.min(QUESTION_TIMER_DURATION_MS, remainingMs);
    delete timer.deadlineAt;
    saveState();
  }

  function activateQuestionTimer(idx) {
    const timerElement = App.qs('#question-countdown');
    if (!isTimedMathQuestion(questions[idx])) {
      hideQuestionTimer();
      return;
    }
    timerElement.hidden = false;

    if (isQuestionExpired(idx)) {
      updateQuestionTimerDisplay(0, true);
      disableExpiredQuestionInputs(idx);
      scheduleQuestionTimerAdvance(idx);
      return;
    }
    if (activeQuestionTimerIndex === idx && questionTimerIntervalID !== null) {
      updateQuestionCountdown();
      return;
    }

    const now = Date.now();
    const timer = state.questionTimers[idx];
    if (!timer) {
      state.questionTimers[idx] = {
        status: 'running',
        remainingMs: QUESTION_TIMER_DURATION_MS,
        deadlineAt: now + QUESTION_TIMER_DURATION_MS,
      };
    } else if (timer.status === 'paused' && Number.isFinite(timer.remainingMs)) {
      timer.remainingMs = Math.max(0, Math.min(QUESTION_TIMER_DURATION_MS, timer.remainingMs));
      timer.status = 'running';
      timer.deadlineAt = now + timer.remainingMs;
    } else if (timer.status === 'running' && Number.isFinite(timer.deadlineAt)) {
      timer.deadlineAt = Math.min(timer.deadlineAt, now + QUESTION_TIMER_DURATION_MS);
      if (timer.deadlineAt <= now) {
        expireQuestion(idx);
        return;
      }
    } else {
      console.warn(`Invalid question timer state for question ${idx + 1}; expiring it to prevent a timer reset.`);
      expireQuestion(idx);
      return;
    }

    activeQuestionTimerIndex = idx;
    updateQuestionCountdown();
    if (activeQuestionTimerIndex === idx) {
      questionTimerIntervalID = window.setInterval(updateQuestionCountdown, 250);
    }
    saveState();
  }

  function updateQuestionCountdown() {
    const idx = activeQuestionTimerIndex;
    if (idx === null || isSubmitted) return;
    const timer = state.questionTimers[idx];
    if (!timer || timer.status !== 'running' || !Number.isFinite(timer.deadlineAt)) {
      console.warn(`Question timer stopped for question ${idx + 1} because its deadline is unavailable.`);
      expireQuestion(idx);
      return;
    }
    const remainingMs = timer.deadlineAt - Date.now();
    if (remainingMs <= 0) {
      expireQuestion(idx);
      return;
    }
    updateQuestionTimerDisplay(Math.ceil(remainingMs / 1000));
  }

  function handleQuestionTimerVisibility() {
    if (!document.hidden) updateQuestionCountdown();
  }

  /* ── Render Question ────────────────────────────────────── */
  function renderQuestion(idx) {
    if (idx < 0 || idx >= questions.length) return;
    const slot = currentCpoSlot();
    if (slot && questions[idx].sectionIndex !== slot.index) {
      if (slot.index < 0 || questions[currentIdx]?.sectionIndex === slot.index && renderedQuestionIndex !== null) return;
      idx = slot.first;
    }
    if (renderedQuestionIndex !== null && renderedQuestionIndex !== idx) {
      pauseQuestionTimer(renderedQuestionIndex);
      if (questionTimerAdvanceTimeoutID !== null) {
        window.clearTimeout(questionTimerAdvanceTimeoutID);
        questionTimerAdvanceTimeoutID = null;
      }
    }
    currentIdx = idx;
    renderedQuestionIndex = idx;

    const q = questions[idx];
    const questionExpired = isQuestionExpired(idx);

    // Update question number label
    const marks = q.marks ?? paperMeta.correctMark ?? 1;
    App.qs('#q-num').textContent = `Question ${idx + 1} of ${questions.length} · ${q.type || 'MCQ'} · ${marks} mark${marks === 1 ? '' : 's'}`;

    // Section context
    const sectorText = q.sector
      ? `Sector: ${q.sector}${q.subsector ? ` · Subsector: ${q.subsector}` : ''}`
      : q.topic
        ? `Topic: ${q.topic}${q.subtopic ? ` · Subtopic: ${q.subtopic}` : ''}`
        : q.sectionName;
    App.qs('#q-section').textContent = state.grammar ? q.topic + ' · ' + q.difficulty : sectorText;

    // Question text (safe render)
    App.qs('.cgcat-passage')?.remove();
    if (q.passage) {
      const passageBlock = App.el('section', { className: 'cgcat-passage', 'aria-label': 'Reading passage' },
        App.el('h3', {}, q.passageTitle || 'Reading Passage'),
        App.renderBilingualText(q.passage)
      );
      if (state.grammar && q.blank) {
        const marker = '(' + q.blank + ') ___';
        const [before, after] = q.passage.split(marker);
        passageBlock.lastElementChild.replaceChildren(before, App.el('mark', {}, marker), after);
      }
      App.qs('#q-text').insertAdjacentElement('beforebegin', passageBlock);
    }
    App.qs('#q-text').replaceChildren(paperMeta.imd && q.language
      ? App.el('pre', { className: 'imd-code' }, q.q)
      : App.renderBilingualText(q.q));
    const questionImage = App.qs('#q-image');
    if (q.img) {
      questionImage.src = q.img;
      questionImage.alt = q.imgAlt || `Illustration for question ${idx + 1}`;
      questionImage.hidden = false;
    } else {
      questionImage.hidden = true;
      questionImage.removeAttribute('src');
    }
    App.qs('.oir-visual')?.remove();
    const oirVisual = App.renderOirVisual(q);
    if (oirVisual) questionImage.insertAdjacentElement('afterend', oirVisual);

    // Options
    const optList = App.qs('#options-list');
    const answerEntry = App.qs('#answer-entry');
    optList.innerHTML = '';
    answerEntry.replaceChildren();
    const keys = ['A', 'B', 'C', 'D', 'E'];
    const rawSelected = state.answers[idx] ?? state.answers[String(idx)];
    const selectedOptions = Array.isArray(rawSelected) ? rawSelected.map(Number) : [];
    const questionType = q.type || 'MCQ';

    if (questionType === 'NAT') {
      optList.hidden = true;
      const input = App.el('input', {
        type: 'text',
        inputMode: 'decimal',
        className: 'nat-answer-input',
        id: 'nat-answer',
        value: rawSelected ?? '',
        autocomplete: 'off',
        'aria-label': 'Numerical answer',
      });
      input.disabled = questionExpired;
      input.addEventListener('input', () => {
        if (isQuestionExpired(idx)) return;
        if (input.value.trim()) state.answers[idx] = input.value;
        else {
          delete state.answers[idx];
          delete state.answers[String(idx)];
        }
        saveState();
        App.Sound?.play('change');
        updatePaletteBtn(idx);
        updateCounters();
      });
      answerEntry.append(
        App.el('label', { htmlFor: 'nat-answer' }, 'Enter numerical answer'),
        input
      );
    } else if (questionType === 'DESCRIPTIVE') {
      optList.hidden = true;
      const textarea = App.el('textarea', {
        className: 'upsc-descriptive-answer',
        id: 'descriptive-answer',
        rows: '10',
        value: rawSelected ?? '',
        placeholder: 'Write your structured answer here…',
        autocomplete: 'off',
        'aria-label': 'Descriptive answer',
      });
      textarea.disabled = questionExpired;
      textarea.addEventListener('input', () => {
        if (isQuestionExpired(idx)) return;
        if (textarea.value.trim()) state.answers[idx] = textarea.value;
        else {
          delete state.answers[idx];
          delete state.answers[String(idx)];
        }
        saveState();
        updatePaletteBtn(idx);
        updateCounters();
      });
      answerEntry.append(
        App.el('label', { htmlFor: 'descriptive-answer' }, 'Answer in your own words'),
        textarea,
        App.el('p', { className: 'text-muted upsc-answer-guidance' }, q.answerFramework || 'Use the syllabus dimensions and include definitions, examples and a balanced conclusion.')
      );
    } else {
      optList.hidden = false;
      optList.setAttribute('role', questionType === 'MSQ' ? 'group' : 'radiogroup');
      optList.setAttribute('aria-label', questionType === 'MSQ' ? 'Select all correct options' : 'Answer options');
      if (questionType === 'MSQ') {
        answerEntry.appendChild(App.el('p', { className: 'question-type-hint' }, 'Select all correct options.'));
      }

      (q.options || []).forEach((optText, oi) => {
        const isSelected = questionType === 'MSQ'
          ? selectedOptions.includes(oi)
          : Number(rawSelected) === oi;
        const li = App.el('li', {
          className: `option-item${isSelected ? ' selected' : ''}`,
          role: questionType === 'MSQ' ? 'checkbox' : 'radio',
          'aria-checked': isSelected ? 'true' : 'false',
          'aria-disabled': questionExpired ? 'true' : 'false',
          tabindex: questionExpired ? '-1' : '0',
          dataset: { optIndex: oi }
        },
          App.el('span', { className: 'option-key' }, keys[oi]),
          App.el('span', { className: 'option-text' })
        );
        li.querySelector('.option-text').appendChild(App.renderBilingualText(optText));
        if (Array.isArray(q.optionImgs) && q.optionImgs[oi]) {
          const image = App.el('img', { className: 'option-image', src: q.optionImgs[oi], alt: `Option ${keys[oi]}` });
          li.querySelector('.option-text').appendChild(image);
        }

        li.addEventListener('click', () => selectOption(oi));
        li.addEventListener('keydown', (e) => {
          if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); selectOption(oi); }
        });
        optList.appendChild(li);
      });
    }

    // Mark button state
    const isMarked = (state.marked || []).includes(idx);
    App.qs('#btn-mark').classList.toggle('active', isMarked);
    App.qs('#btn-mark-sticky').classList.toggle('active', isMarked);
    App.qs('#btn-mark').textContent = isMarked ? '🔵 Marked' : '🔵 Mark';

    // Prev/Next disabled states
    App.qs('#btn-prev').disabled = idx === 0;
    App.qs('#btn-next').disabled = idx === questions.length - 1;
    App.qs('#btn-prev-sticky').disabled = idx === 0;
    App.qs('#btn-next-sticky').disabled = idx === questions.length - 1;
    App.qs('#btn-clear').disabled = questionExpired;

    if (slot) {
      for (const suffix of ['', '-sticky']) {
        App.qs('#btn-prev' + suffix).disabled = idx === slot.first;
        App.qs('#btn-next' + suffix).disabled = questions[idx + 1]?.sectionIndex !== slot.index;
      }
      App.qsa('.palette-btn').forEach(button => {
        button.disabled = questions[Number(button.dataset.qIdx)].sectionIndex !== slot.index;
      });
    }
    // Active section tab
    App.qsa('.section-tab').forEach((t) => {
      if (slot) t.disabled = Number(t.dataset.sectionIndex) !== slot.index;
      t.classList.toggle('active', Number(t.dataset.sectionIndex) === q.sectionIndex);
    });

    // Mark as "visited" (not-answered state if not answered)
    // We use the fact that a qn in answers[] means answered.
    // We just need to track visited — but our palette states handle it implicitly.

    // Save current question index
    state.currentQuestion = idx;
    saveState();

    // Highlight palette button
    App.qsa('.palette-btn').forEach((b) => {
      b.classList.toggle('current', Number(b.dataset.qIdx) === idx);
    });
    // Scroll palette to current
    const curBtn = App.qs(`.palette-btn[data-q-idx="${idx}"]`);
    if (curBtn) curBtn.scrollIntoView({ block: 'nearest' });
    activateQuestionTimer(idx);
  }

  /* ── Option Selection ───────────────────────────────────── */
  function selectOption(optIdx) {
    if (isSubmitted || cpoLocked() || isQuestionExpired(currentIdx)) return;
    const rawPrev = state.answers[currentIdx] ?? state.answers[String(currentIdx)];
    const hadAnswer = rawPrev !== undefined && rawPrev !== null && rawPrev !== '';
    if (questions[currentIdx].type === 'MSQ') {
      const selected = Array.isArray(rawPrev) ? rawPrev.map(Number) : [];
      const updated = selected.includes(optIdx)
        ? selected.filter((value) => value !== optIdx)
        : [...selected, optIdx].sort((a, b) => a - b);
      if (updated.length) state.answers[currentIdx] = updated;
      else {
        delete state.answers[currentIdx];
        delete state.answers[String(currentIdx)];
      }
      saveState();
      App.Sound?.play(hadAnswer ? 'change' : 'answer');
      renderQuestion(currentIdx);
      updatePaletteBtn(currentIdx);
      updateCounters();
      return;
    }
    const prev = (rawPrev !== undefined && rawPrev !== null) ? Number(rawPrev) : null;

    if (prev === optIdx) {
      // Deselect (unattempt)
      delete state.answers[currentIdx];
      delete state.answers[String(currentIdx)];
      App.Sound?.play('unmark');
    } else {
      state.answers[currentIdx] = optIdx;
      App.Sound?.play(prev === null ? 'answer' : 'change');
    }

    saveState();
    renderQuestion(currentIdx);
    updatePaletteBtn(currentIdx);
    updateCounters();
  }

  function clearSelection() {
    if (isSubmitted || cpoLocked() || isQuestionExpired(currentIdx)) return;
    App.Sound?.play('reset');
    delete state.answers[currentIdx];
    delete state.answers[String(currentIdx)];
    saveState();
    renderQuestion(currentIdx);
    updatePaletteBtn(currentIdx);
    updateCounters();
  }

  /* ── Marking ────────────────────────────────────────────── */
  function toggleMark() {
    if (isSubmitted || cpoLocked()) return;
    const marked = state.marked || [];
    const pos = marked.indexOf(currentIdx);
    if (pos === -1) {
      marked.push(currentIdx);
      App.Sound?.play('mark');
    } else {
      marked.splice(pos, 1);
      App.Sound?.play('unmark');
    }
    state.marked = marked;
    saveState();
    renderQuestion(currentIdx);
    updatePaletteBtn(currentIdx);
    updateCounters();
  }

  /* ── Navigation ─────────────────────────────────────────── */
  function navigate(delta) {
    const next = currentIdx + delta;
    if (next >= 0 && next < questions.length) {
      App.Sound?.play(delta > 0 ? 'next' : 'previous');
      renderQuestion(next);
    }
  }

  function jumpToSection(sectionIndex) {
    const q = questions.find((q) => q.sectionIndex === sectionIndex);
    if (q) { App.Sound?.play('navigation'); renderQuestion(q.globalIndex); closePalette(); }
  }

  function jumpToQuestion(idx) {
    App.Sound?.play('navigation');
    renderQuestion(idx);
    closePalette();
  }

  /* ── Palette ────────────────────────────────────────────── */
  function renderPalette() {
    const grid = App.qs('#palette-grid');
    grid.innerHTML = '';
    const query = App.qs('#question-search')?.value.trim().toLocaleLowerCase() || '';
    const matches = questions.filter((q) => !query || getSearchableText(q).includes(query));
    const count = App.qs('#question-search-count');
    if (count) count.textContent = `${matches.length} of ${questions.length} questions`;
    const slot = currentCpoSlot();
    matches.forEach((q) => {
      const idx = q.globalIndex;
      const btn = App.el('button', {
        className: `palette-btn ${getPaletteState(idx)}`,
        dataset: { qIdx: idx },
        'aria-label': `Question ${idx + 1}`,
        tabindex: '-1',
      }, String(idx + 1));
      if (slot) btn.disabled = q.sectionIndex !== slot.index;
      btn.addEventListener('click', () => jumpToQuestion(idx));
      if (idx === currentIdx) btn.classList.add('current');
      grid.appendChild(btn);
    });
    if (matches.length === 0) {
      grid.appendChild(App.el('div', { className: 'palette-search-empty', role: 'status' }, 'No matching questions.'));
    }
  }

  function getSearchableText(question) {
    return App.getQuestionSearchText(question, paperMeta);
  }

  function updatePaletteBtn(idx) {
    const btn = App.qs(`.palette-btn[data-q-idx="${idx}"]`);
    if (!btn) return;
    btn.className = `palette-btn ${getPaletteState(idx)}`;
    if (idx === currentIdx) btn.classList.add('current');
  }

  function getPaletteState(idx) {
    const answered = state.answers[idx] !== undefined;
    const marked   = (state.marked || []).includes(idx);
    // We track "visited" via currentQuestion history — simplify:
    // Any question the user has been to but not answered = not-answered (red)
    // Not-visited = never navigated to
    // We use a visited set stored in state
    const visited  = (state.visited || []).includes(idx);

    if (marked && answered) return 'state-marked-answered';
    if (marked)             return 'state-marked';
    if (answered)           return 'state-answered';
    if (visited)            return 'state-not-answered';
    return 'state-not-visited';
  }

  /* ── Counters ───────────────────────────────────────────── */
  function updateCounters() {
    const answered    = Object.values(state.answers || {}).filter(v => v !== undefined && v !== null && v !== '').length;
    const unanswered  = questions.length - answered;
    const marked      = (state.marked || []).length;

    App.qs('#counter-answered').textContent    = `✓ ${answered}`;
    App.qs('#counter-unanswered').textContent  = `✗ ${unanswered}`;
    App.qs('#counter-marked').textContent      = `◉ ${marked}`;
  }

  /* ── State Persistence ──────────────────────────────────── */
  function saveState() {
    // Track visited questions
    const visited = new Set(state.visited || []);
    visited.add(currentIdx);
    state.visited = [...visited];
    App.savePaperState(paperStateKey, state);
  }

  /* ── Submit Flow ────────────────────────────────────────── */
  function openSubmitModal() {
    const answered   = Object.values(state.answers || {}).filter(v => v !== undefined && v !== null && v !== '').length;
    const unanswered = questions.length - answered;
    const marked     = (state.marked || []).length;

    App.qs('#modal-stat-answered').textContent   = answered;
    App.qs('#modal-stat-unanswered').textContent = unanswered;
    App.qs('#modal-stat-marked').textContent     = marked;

    App.qs('#submit-modal').classList.add('show');
    App.Sound?.play('modalOpen');
    App.qs('#modal-confirm').focus();
  }

  function closeSubmitModal() {
    App.qs('#submit-modal').classList.remove('show');
    App.Sound?.play('modalClose');
  }

  function autoSubmit() {
    if (isSubmitted || autoSubmitTimeoutID !== null) return;
    App.Sound?.play('expired', 'high');
    App.showToast('⏰ Time is up! Submitting your paper…', 'error', 3000);
    autoSubmitTimeoutID = window.setTimeout(() => {
      autoSubmitTimeoutID = null;
      submitPaper();
    }, 1200);
  }

  function confirmSubmit() {
    closeSubmitModal();
    submitPaper();
  }

  function submitPaper() {
    if (isSubmitted) return;
    if (activeQuestionTimerIndex !== null) pauseQuestionTimer(activeQuestionTimerIndex);
    isSubmitted = true;
    clearInterval(timerID);
    clearInterval(questionTimerIntervalID);
    questionTimerIntervalID = null;
    activeQuestionTimerIndex = null;
    window.clearTimeout(questionTimerAdvanceTimeoutID);
    questionTimerAdvanceTimeoutID = null;
    window.clearTimeout(autoSubmitTimeoutID);
    autoSubmitTimeoutID = null;

    // Calculate time taken
    const startedAt    = new Date(state.startedAt).getTime();
    const elapsedSec = Math.round((Date.now() - startedAt) / 1000);
    const timeTakenSec = (paperMeta.sscCpo || paperMeta.imd || (paperMeta.groups && paperMeta.durationMin)) ? Math.min(elapsedSec, paperMeta.durationMin * 60) : elapsedSec;

    // Score
    const scoreResult  = App.computeScore(questions, state.answers, paperMeta);
    const sectionStats = App.computeSectionStats(questions, state.answers, paperMeta);
    const topicTotals = {};
    if (paperMeta.groups || paperMeta.sscCpo || paperMeta.imd) {
      for (const question of questions) {
        const answer = state.answers[question.globalIndex];
        if (answer == null || answer === '') continue;
        const topic = question.topic || question.sectionName;
        const totals = topicTotals[topic] ||= { correct: 0, wrong: 0 };
        totals[App.isAnswerCorrect(question, answer) ? 'correct' : 'wrong']++;
      }
    }

    // Build history entry
    const histEntry = {
      ...((paperMeta.sscCpo || paperMeta.imd) ? { topicTotals } : {}),
      date:       new Date().toISOString(),
      score:      scoreResult.score,
      totalMark:  scoreResult.totalMark,
      percentage: scoreResult.percentage,
      timeTakenSec,
      correct:    scoreResult.correct,
      wrong:      scoreResult.wrong,
      unattempted: scoreResult.unattempted,
      penalty:    scoreResult.penalty,
      accuracy:   scoreResult.accuracy,
      sectionStats,
    };

    const attempts = [...(state.attempts || []), histEntry];

    // Save final state
    const finalState = {
      ...state,
      ...(paperMeta.groups ? {topicTotals} : {}),
      status:      'submitted',
      submittedAt: new Date().toISOString(),
      timeTakenSec,
      score:       scoreResult.score,
      totalMark:   scoreResult.totalMark,
      percentage:  scoreResult.percentage,
      correct:     scoreResult.correct,
      wrong:       scoreResult.wrong,
      unattempted: scoreResult.unattempted,
      penalty:     scoreResult.penalty,
      accuracy:    scoreResult.accuracy,
      sectionStats,
      attempts,
    };

    App.savePaperState(paperStateKey, finalState);
    App.Sound?.play('submitSuccess', 'high');
    App.showToast('✅ Paper submitted! Redirecting…', 'success');
    setTimeout(() => {
      const practiceQuery = practiceParams?.toString();
      window.location.href = `result.html?paper=${paperMeta.id}${practiceQuery ? `&${practiceQuery}` : ''}`;
    }, 1000);
  }

  /* ── Keyboard Shortcuts ─────────────────────────────────── */
  function handleKeyDown(e) {
    if (isSubmitted) return;
    // Don't fire if inside an input/textarea
    if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;

    const keyMap = { '1': 0, 'a': 0, '2': 1, 'b': 1, '3': 2, 'c': 2, '4': 3, 'd': 3 };
    const lk = e.key.toLowerCase();

    if (lk in keyMap) {
      e.preventDefault();
      selectOption(keyMap[lk]);
    } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
      e.preventDefault(); navigate(-1);
    } else if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {
      e.preventDefault(); navigate(1);
    } else if (lk === 'm') {
      e.preventDefault(); toggleMark();
    } else if (lk === 'x' || e.key === 'Escape') {
      clearSelection();
    }
  }

  /* ── Palette Drawer (mobile) ────────────────────────────── */
  function openPalette() {
    App.qs('#palette-sidebar').classList.add('open');
    App.qs('#palette-overlay').classList.add('show');
    document.body.style.overflow = 'hidden';
    App.Sound?.play('paletteOpen');
  }

  function closePalette() {
    App.qs('#palette-sidebar').classList.remove('open');
    App.qs('#palette-overlay').classList.remove('show');
    document.body.style.overflow = '';
    App.Sound?.play('paletteClose');
  }
})();
