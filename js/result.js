/**
 * js/result.js
 * Result page: score card, subject-wise analysis, answer review.
 */
(function () {
  'use strict';

  const { App } = window;
  let paperMeta = null;
  let paperData = null;
  let questions = [];
  let paperStateKey = null;
  let practiceQuery = '';
  let state     = null;
  let activeFilter = 'all';
  let subjectId = 'general';

  /* ── Boot ───────────────────────────────────────────────── */
  document.addEventListener('DOMContentLoaded', async () => {
    App.initTheme();
    App.initLanguageMode();
    App.applyBranding().catch(() => {});
    App.qs('#theme-toggle').addEventListener('click', () => {
      const t = App.toggleTheme();
      App.qs('#theme-toggle').textContent = t === 'dark' ? '☀️' : '🌙';
    });
    App.qs('#theme-toggle').textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';

    const paperId = App.getParam('paper');
    if (!paperId) { window.location.href = 'index.html'; return; }

    const root = App.qs('#result-root');
    App.showLoading(root, 'Loading results…');

    try {
      const [papers, subjects] = await Promise.all([App.loadPapersList(), App.loadSubjects()]);
      paperMeta = App.getPaperState(paperId)?.grammar || papers.find((p) => p.id === paperId);
      if (!paperMeta) throw new Error(`Paper "${paperId}" not found`);

      if (paperMeta.id === 'ssb-oir-practice-100') {
        const sectionParam = App.getParam('oir-section');
        const topicParam = App.getParam('oir-topic');
        const sectionIndex = sectionParam === null ? null : Number(sectionParam);
        const timedMode = App.getParam('timed') === '1';
        paperStateKey = App.getPracticeStateKey(paperId, sectionIndex, topicParam, timedMode);
        const params = new URLSearchParams();
        if (sectionIndex !== null) params.set('oir-section', String(sectionIndex));
        if (topicParam) params.set('oir-topic', topicParam);
        if (timedMode) params.set('timed', '1');
        practiceQuery = params.toString();
      } else if (paperMeta.id === 'cgcat-topic-bank') {
        const sectionParam = App.getParam('cgcat-section');
        const topicParam = App.getParam('cgcat-topic');
        const subtopicParam = App.getParam('cgcat-subtopic');
        const timedMode = App.getParam('timed') === '1';
        paperStateKey = `${paperId}::cgcat::${sectionParam || 'all'}::${topicParam || 'all'}::${subtopicParam || 'all'}::${timedMode ? 'timed' : 'practice'}`;
        const params = new URLSearchParams();
        if (sectionParam) params.set('cgcat-section', sectionParam);
        if (topicParam) params.set('cgcat-topic', topicParam);
        if (subtopicParam) params.set('cgcat-subtopic', subtopicParam);
        if (timedMode) params.set('timed', '1');
        practiceQuery = params.toString();
      } else if (paperMeta.sscCpo) {
        document.body.classList.add('cpo-result');
        const cpoSectionParam = paperId.endsWith('subject-practice') ? App.getParam('cpo-section') : null;
        const timedMode = true;
        paperStateKey = `${paperId}::ssc-cpo-v2::${cpoSectionParam || 'all'}::${timedMode ? 'timed' : 'practice'}`;
        const params = new URLSearchParams();
        if (timedMode) params.set('timed', '1');
        if (cpoSectionParam) params.set('cpo-section', cpoSectionParam);
        practiceQuery = params.toString();
      } else if (paperMeta.militaryTest) {
        paperStateKey = `${paperId}::military::mixed::timed`;
        practiceQuery = 'military=1';
      } else {
        paperStateKey = paperId;
      }
      state = App.getPaperState(paperStateKey);
      if (!state || state.status !== 'submitted') {
        // Not submitted — redirect home
        window.location.href = 'index.html';
        return;
      }

      if (paperMeta.imd) document.body.classList.add('imd-result');
      paperData = await App.loadPaper(paperMeta.file);
      if (paperMeta.answerKey) {
        const answerKey = await App.loadAnswerKey(paperMeta.answerKey);
        App.mergeAnswerKey(paperData, answerKey);
      }
      if (paperMeta.id === 'ssb-oir-practice-100') {
        paperData = App.filterQuestionSections(
          paperData,
          App.getParam('oir-section'),
          App.getParam('oir-topic')
        );
      } else if (paperMeta.id === 'cgcat-topic-bank') {
        const sectionParam = App.getParam('cgcat-section');
        const topicParam = App.getParam('cgcat-topic');
        const subtopicParam = App.getParam('cgcat-subtopic');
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
      } else if (paperMeta.sscCpo) {
        const cpoSectionParam = paperId.endsWith('subject-practice') ? App.getParam('cpo-section') : null;
        if (cpoSectionParam) {
          paperData = {
            ...paperData,
            sections: paperData.sections.filter((section) => section.name === cpoSectionParam),
          };
        }
      } else if (paperMeta.militaryTest) {
        let filtered = App.flattenQuestions(paperData);
        if (paperId === 'military-mottos-quick') filtered = filtered.slice(0, 15);
        else if (paperId === 'military-mottos-war-cries') filtered = filtered.filter((question) => question.category === 'War Cries').slice(0, 25);
        else if (paperId === 'military-mottos-armed-capf') filtered = filtered.filter((question) => ['Armed Forces','CAPF','Special Force'].includes(question.category)).slice(0, 25);
        else if (paperId === 'military-mottos-regiments') filtered = filtered.filter((question) => question.category === 'Regiment').slice(0, 25);
        else if (paperId === 'military-mottos-special-corps') filtered = filtered.filter((question) => ['Special Force','Army Corps','Special Formation'].includes(question.category)).slice(0, 25);
        else if (paperId === 'military-mottos-advanced') filtered = filtered.filter((question) => question.category === 'Advanced Statement and Matching').slice(0, 30);
        else if (paperId === 'military-mottos-mixed') filtered = filtered.slice(0, 50);
        else if (paperId === 'military-mottos-master') filtered = filtered.slice(0, 100);
        paperData = { sections: [{ name: 'Military Mottos & War Cries', questions: filtered }] };
      }
      questions = App.flattenQuestions(paperData);

      // Next unfinished paper stays within the current subject.
      const validSubjects = new Set(subjects.map((s) => s.id));
      subjectId = paperMeta.subject && validSubjects.has(paperMeta.subject) ? paperMeta.subject : 'general';
      const paperSubject = (p) => p.subject && validSubjects.has(p.subject) ? p.subject : 'general';
      const nextP = papers.find((p) => p.file && paperSubject(p) === subjectId && (!paperMeta.imd || p.imdTrack === paperMeta.imdTrack) && p.id !== paperId && App.getPaperState(p.id)?.status !== 'submitted') || null;

      render(root, nextP, papers);
      App.Sound?.playResult(Number(state.percentage) || 0);
      window.addEventListener(App.LANGUAGE_MODE_EVENT, () => render(root, nextP, papers));
      const questionParam = App.getParam('question');
      const questionIndex = questionParam === null ? NaN : Number(questionParam);
      if (Number.isInteger(questionIndex) && questionIndex >= 0 && questionIndex < questions.length) {
        App.qs(`#review-question-${questionIndex}`)?.scrollIntoView({ block: 'center' });
      }

    } catch (err) {
      App.showError(root, 'Failed to load result', err.message.replace(/\n/g, '<br>'));
    }
    App.finishStartup();
  });

  /* ── Render ─────────────────────────────────────────────── */
  function render(root, nextPaper, allPapers) {
    root.innerHTML = '';

    root.appendChild(buildScoreHero());
    if (!paperMeta.groups) root.appendChild(buildCutoffAnalysis());
    else {
      const summary = App.el('section', {className:'section-box glass'}, App.el('h2', {}, 'Grammar review'));
      const grammarTests = Object.values(App.loadStore()).filter(s => s?.grammar && s.status === 'submitted');
      const prior = grammarTests.filter(s => s.grammar.title === paperMeta.title &&
        s.submittedAt < state.submittedAt).sort((a,b) => b.submittedAt.localeCompare(a.submittedAt))[0];
      if (prior) summary.append(App.el('p', {}, 'Accuracy change since last set · ' +
        (state.accuracy - prior.accuracy).toFixed(1) + ' percentage points'));
      for (const [topic, t] of Object.entries(state.topicTotals)) {
        summary.append(App.el('p', {}, topic + ' · ' + t.correct + '/' + (t.correct+t.wrong) +
          (t.wrong ? ' · Revise' : '')));
      }
      const missed = new Set();
      for (const previous of grammarTests.filter(s => s.submittedAt < state.submittedAt)) {
        const ids = previous.grammar.groups.flatMap(group => group.ids);
        for (const [index,answer] of Object.entries(previous.answers)) {
          const question = questions.find(q => q.id === ids[index]);
          if (question && answer != null && answer !== '' && !App.isAnswerCorrect(question,answer)) missed.add(question.id);
        }
      }
      const repeated = questions.filter(q => missed.has(q.id) && state.answers[q.globalIndex] != null &&
        !App.isAnswerCorrect(q, state.answers[q.globalIndex]));
      summary.append(App.el('p', {}, 'Repeated mistakes in scored tests · ' + repeated.length));
      summary.append(App.el('a', {href:'grammar.html#mistakes'}, 'Review repeated mistakes →'));
      root.append(summary);
    }
    if (paperMeta.imd) {
      const summary = App.el('section', { className: 'section-box glass' }, App.el('h2', {}, 'IMD analysis'));
      if (state.sectionStats.length > 1) {
        const sections = state.sectionStats;
        const general = sections.slice(0, -1).reduce((sum, section) => sum + section.marks, 0);
        summary.appendChild(App.el('p', {}, `General aptitude ${general}/100 · CS & IT ${sections.at(-1).marks}/100`));
      }
      const weak = Object.entries(state.attempts.at(-1).topicTotals || {})
        .filter(([, totals]) => totals.wrong).sort((a, b) => b[1].wrong - a[1].wrong).slice(0, 3);
      for (const [topic, totals] of weak) {
        summary.appendChild(App.el('p', {}, `Revise ${topic} · ${totals.correct}/${totals.correct + totals.wrong} correct`));
      }
      summary.appendChild(App.el('a', { href: 'revision.html?module=imd-scientific-assistant-revision' }, 'Revise IMD topics →'));
      root.appendChild(summary);
    }
    root.appendChild(buildSubjectTable());
    root.appendChild(buildAttemptHistory());
    root.appendChild(buildAnswerReview());
    root.appendChild(buildActions(nextPaper, allPapers));
  }

  /* ── Score Hero ─────────────────────────────────────────── */
  function buildScoreHero() {
    const wrap = App.el('div', { className: 'section-box glass score-hero' });

    // Label
    wrap.appendChild(App.el('div', { className: 'score-label' }, paperMeta.title));

    // Big score
    wrap.appendChild(App.el('div', { className: 'score-main', 'aria-live': 'polite' },
      String(state.score)
    ));
    wrap.appendChild(App.el('div', { className: 'score-total' },
      `out of ${state.totalMark} marks`
    ));

    // Percentage badge
    const pct = state.percentage;
    const pctClass = pct >= 60 ? 'pct-high' : pct >= 35 ? 'pct-mid' : 'pct-low';
    wrap.appendChild(App.el('div', { className: `score-pct ${pctClass}` },
      `${pct}%`
    ));

    // Stats grid
    const grid = App.el('div', { className: 'result-stats-grid' });
    const positiveMarks = Math.round((state.correct * (paperMeta.correctMark ?? 1)) * 100) / 100;
    const stats = [
      { cls: 'stat-correct',  val: questions.length,                    lbl: 'Total Questions' },
      ...(state.grammar ? [{cls: 'stat-correct', val: state.correct + state.wrong, lbl: 'Attempted'}] : []),
      { cls: 'stat-correct',  val: positiveMarks,                       lbl: 'Positive Marks' },
      { cls: 'stat-correct',  val: state.correct,                    lbl: 'Correct' },
      { cls: 'stat-wrong',    val: state.wrong,                      lbl: 'Wrong' },
      { cls: 'stat-unatt',    val: state.unattempted,                lbl: 'Unattempted' },
      { cls: 'stat-penalty',  val: `−${state.penalty}`,              lbl: 'Marks Lost' },
      { cls: 'stat-accuracy', val: `${state.accuracy}%`,             lbl: 'Accuracy' },
      { cls: 'stat-time',     val: App.formatDuration(state.timeTakenSec), lbl: 'Time Taken' },
    ];
    stats.forEach(({ cls, val, lbl }) => {
      grid.appendChild(App.el('div', { className: `result-stat ${cls}` },
        App.el('span', { className: 'result-stat-val' }, String(val)),
        App.el('span', { className: 'result-stat-lbl' }, lbl)
      ));
    });

    wrap.appendChild(grid);
    return wrap;
  }

  /* ── Qualification & Cutoff Analysis ────────────────────── */
  function buildCutoffAnalysis() {
    const wrap = App.el('section', { className: 'section-box glass', id: 'cutoff-analysis-panel' });
    wrap.appendChild(App.el('h2', { className: 'section-box-title' }, '🎯 Sectional & Overall Cutoff Analysis'));
    const body = App.el('div', { id: 'cutoff-analysis-body' }, 'Loading qualification rules…');
    wrap.appendChild(body);

    const evaluator = window.QualificationEvaluator;
    if (!evaluator) {
      body.textContent = 'Qualification evaluator unavailable.';
      return wrap;
    }

    const renderWithData = (rulesData, benchmarks) => {
      const savedCategory = (() => {
        try { return localStorage.getItem('lakshya_benchmark_category') || ''; }
        catch { return ''; }
      })();
      const sections = (state.sectionStats || App.computeSectionStats(questions, state.answers, paperMeta))
        .map((s) => ({ name: s.name, obtained: Number(s.marks || 0), maximum: Number(s.totalMarks || 0) }));

      const evaluation = evaluator.evaluateQualification({
        examId: paperMeta.examId || paperMeta.subject,
        paperId: paperMeta.id,
        paperMeta,
        stage: paperMeta.stage || null,
        cycle: paperMeta.year || null,
        category: savedCategory || 'General/UR',
        sections,
        overallObtained: Number(state.score || 0),
        overallMax: Number(state.totalMark || 0),
        benchmarks,
      }, rulesData);

      const fmt = (v) => (v === null || v === undefined ? '—' : String(evaluator.roundDisplay(v)));
      const fmtGap = (v) => {
        if (v === null || v === undefined) return '—';
        const r = evaluator.roundDisplay(v);
        return r > 0 ? `+${r}` : String(r);
      };

      const statusBadgeColor = (st) => {
        if (st === 'CLEARED') return 'var(--success)';
        if (st === 'NOT CLEARED') return 'var(--danger)';
        if (st === 'NOT APPLICABLE') return 'var(--text-muted)';
        return 'var(--warning, #b7791f)';
      };

      body.innerHTML = '';

      // Category selector (updates evaluation without altering original marks)
      const controls = App.el('div', { style: { display: 'flex', flexWrap: 'wrap', gap: '12px', alignItems: 'center', marginBottom: '12px' } });
      const label = App.el('label', { for: 'result-cutoff-category', style: { fontWeight: '600' } }, 'Category: ');
      const select = App.el('select', { id: 'result-cutoff-category', className: 'language-mode-select' });
      const cats = (rulesData && rulesData.categories) || ['General/UR', 'EWS', 'OBC-NCL', 'SC', 'ST', 'PwBD', 'Ex-servicemen'];
      cats.forEach((c) => {
        const opt = document.createElement('option');
        opt.value = c;
        opt.textContent = c;
        if (c === evaluation.category) opt.selected = true;
        select.appendChild(opt);
      });
      select.addEventListener('change', () => {
        try { localStorage.setItem('lakshya_benchmark_category', select.value); } catch {}
        renderWithData(rulesData, benchmarks);
      });
      controls.appendChild(label);
      controls.appendChild(select);
      controls.appendChild(App.el('span', { style: { fontSize: 'var(--text-xs)', color: 'var(--text-muted)' } }, `Source: ${evaluation.sourceRef || 'Unavailable'} (${evaluation.verificationStatus})`));
      body.appendChild(controls);

      // Prominent final mock assessment
      const verdictBox = App.el('div', {
        style: {
          padding: '12px 14px',
          borderRadius: '10px',
          marginBottom: '14px',
          borderLeft: `4px solid ${statusBadgeColor(evaluation.finalStatus)}`,
          background: 'rgba(128,128,128,0.08)',
        }
      },
        App.el('div', { style: { fontWeight: '800', color: statusBadgeColor(evaluation.finalStatus) } }, `MOCK ASSESSMENT: ${evaluation.finalStatus}`),
        App.el('p', { style: { margin: '4px 0 0' } }, evaluation.finalVerdict)
      );
      body.appendChild(verdictBox);

      // Sectional Cutoff Analysis table
      body.appendChild(App.el('h3', { style: { fontSize: 'var(--text-sm)', margin: '10px 0 6px' } }, 'SECTIONAL CUTOFF ANALYSIS'));
      const secTable = App.el('table', { className: 'subj-table' });
      secTable.appendChild(App.el('thead', {}, App.el('tr', {},
        App.el('th', {}, 'Section'),
        App.el('th', {}, 'Obtained'),
        App.el('th', {}, 'Maximum'),
        App.el('th', {}, 'Minimum Required'),
        App.el('th', {}, 'Historical Cutoff'),
        App.el('th', {}, 'Gap'),
        App.el('th', {}, 'Status')
      )));
      const secBody = App.el('tbody');
      evaluation.sections.forEach((s) => {
        secBody.appendChild(App.el('tr', {},
          App.el('td', {}, s.name),
          App.el('td', {}, fmt(s.obtained)),
          App.el('td', {}, fmt(s.maximum)),
          App.el('td', {}, fmt(s.minRequired)),
          App.el('td', {}, fmt(s.historicalCutoff)),
          App.el('td', {}, fmtGap(s.gap)),
          App.el('td', { style: { fontWeight: '700', color: statusBadgeColor(s.status) } }, s.status)
        ));
      });
      secTable.appendChild(secBody);
      const secWrap = App.el('div', { className: 'subj-table-wrap', style: { overflowX: 'auto', WebkitOverflowScrolling: 'touch', width: '100%' } });
      secWrap.appendChild(secTable);
      body.appendChild(secWrap);

      // Overall Cutoff Analysis table
      body.appendChild(App.el('h3', { style: { fontSize: 'var(--text-sm)', margin: '14px 0 6px' } }, 'OVERALL CUTOFF ANALYSIS'));
      const ov = evaluation.overall;
      const ovTable = App.el('table', { className: 'subj-table' });
      ovTable.appendChild(App.el('thead', {}, App.el('tr', {},
        App.el('th', {}, 'Metric'),
        App.el('th', {}, 'Value')
      )));
      const ovRows = [
        ['Obtained marks', fmt(ov.obtained)],
        ['Maximum marks', fmt(ov.maximum)],
        ['Minimum qualifying marks', fmt(ov.minRequired)],
        ['Historical selection cutoff', fmt(ov.historicalCutoff)],
        ['Category', evaluation.category],
        ['Cutoff year', evaluation.benchmarkYear ? String(evaluation.benchmarkYear) : 'Not verified'],
        ['Additional marks required', fmt(ov.additionalMarksRequired)],
        ['Mock status', evaluation.finalStatus],
      ];
      const ovBody = App.el('tbody');
      ovRows.forEach(([k, v]) => {
        ovBody.appendChild(App.el('tr', {},
          App.el('td', { style: { fontWeight: '600' } }, k),
          App.el('td', {}, v)
        ));
      });
      ovTable.appendChild(ovBody);
      const ovWrap = App.el('div', { className: 'subj-table-wrap', style: { overflowX: 'auto', WebkitOverflowScrolling: 'touch', width: '100%' } });
      ovWrap.appendChild(ovTable);
      body.appendChild(ovWrap);

      if (evaluation.warnings && evaluation.warnings.length) {
        const note = App.el('div', { style: { marginTop: '10px', fontSize: 'var(--text-xs)', color: 'var(--text-muted)' } });
        evaluation.warnings.forEach((w) => note.appendChild(App.el('p', { style: { margin: '2px 0' } }, `• ${w}`)));
        body.appendChild(note);
      }
      body.appendChild(App.el('p', { style: { marginTop: '8px', fontSize: 'var(--text-xs)', color: 'var(--text-muted)' } },
        'Disclaimer: Mock benchmark evaluations are for preparation tracking only and never represent official recruitment selection.'));
    };

    Promise.all([
      fetch('data/qualification-rules.json').then((r) => r.ok ? r.json() : null).catch(() => null),
      fetch('data/exam-benchmarks.json').then((r) => r.ok ? r.json() : { records: [] }).catch(() => ({ records: [] })),
    ]).then(([rulesData, bm]) => {
      renderWithData(rulesData, bm.records || bm.benchmarks || []);
    });

    return wrap;
  }

  /* ── Subject-wise Table ─────────────────────────────────── */
  function buildSubjectTable() {
    const wrap = App.el('div', { className: 'section-box glass' });
    wrap.appendChild(App.el('h2', { className: 'section-box-title' }, '📚 Subject-wise Performance'));

    const sections = state.sectionStats || App.computeSectionStats(questions, state.answers, paperMeta);

    // Identify best/worst when score variation exists
    const withPct = sections.map((s) => ({ ...s, _pct: s.marks / s.totalMarks }));
    let minPct = Infinity, maxPct = -Infinity;
    withPct.forEach((s) => {
      if (s._pct > maxPct) maxPct = s._pct;
      if (s._pct < minPct) minPct = s._pct;
    });
    const hasVariation = sections.length > 1 && maxPct > minPct;

    const table = App.el('table', { className: 'subj-table' });
    const thead = App.el('thead', {},
      App.el('tr', {},
        App.el('th', {}, 'Subject'),
        App.el('th', {}, 'Total'),
        App.el('th', {}, 'Attempted'),
        App.el('th', {}, 'Correct'),
        App.el('th', {}, 'Wrong'),
        App.el('th', {}, 'Marks'),
        App.el('th', {}, 'Score %'),
        App.el('th', {}, 'Bar')
      )
    );
    table.appendChild(thead);

    const tbody = App.el('tbody');
    sections.forEach((s, i) => {
      const pct = s.totalMarks > 0
        ? Math.round((Math.max(s.marks, 0) / s.totalMarks) * 10000) / 100
        : 0;
      const tr  = App.el('tr', {});
      const isBest  = hasVariation && withPct[i]._pct === maxPct;
      const isWorst = hasVariation && withPct[i]._pct === minPct && !isBest;
      if (isBest)  tr.classList.add('highlight-best');
      if (isWorst) tr.classList.add('highlight-worst');

      const barClass = pct >= 60 ? '' : pct >= 35 ? 'bar-warning' : 'bar-danger';
      const bar = App.el('div', { className: 'subj-bar-wrap' },
        App.el('div', { className: `subj-bar-fill ${barClass}`, style: { width: `${pct}%` } })
      );

      const badge = isBest ? ' 🏆 (Strongest)' : isWorst ? ' ⚠️ (Weakest)' : '';

      tr.appendChild(App.el('td', {}, s.name + badge));
      tr.appendChild(App.el('td', {}, String(s.total)));
      tr.appendChild(App.el('td', {}, String(s.attempted)));
      tr.appendChild(App.el('td', { style: { color: 'var(--success)' } }, String(s.correct)));
      tr.appendChild(App.el('td', { style: { color: 'var(--danger)' } },  String(s.wrong)));
      tr.appendChild(App.el('td', {}, String(s.marks)));
      tr.appendChild(App.el('td', {}, `${pct}%`));
      tr.appendChild(App.el('td', {}, bar));

      tbody.appendChild(tr);
    });
    table.appendChild(tbody);
    const tableWrap = App.el('div', { className: 'subj-table-wrap', style: { overflowX: 'auto', WebkitOverflowScrolling: 'touch', width: '100%', maxWidth: '100%' } });
    tableWrap.appendChild(table);
    wrap.appendChild(tableWrap);
    return wrap;
  }

  /* ── Attempt History ────────────────────────────────────── */
  function buildAttemptHistory() {
    const attempts = state.attempts || [];
    if (attempts.length === 0) return App.el('div');

    const details = document.createElement('details');
    details.className = 'collapsible mb-lg';
    if (attempts.length <= 3) details.open = true;

    const summ = document.createElement('summary');
    summ.innerHTML = `📋 Attempt History (${attempts.length})  <span style="font-size:var(--text-xs);color:var(--text-muted)">▼</span>`;
    details.appendChild(summ);

    const content = App.el('div', { className: 'collapsible-content' });
    const list = App.el('div', { className: 'attempt-history-list' });

    attempts.forEach((a, i) => {
      const isCurrent = i === attempts.length - 1;
      const row = App.el('div', { className: `attempt-row${isCurrent ? ' current-attempt' : ''}` },
        App.el('span', {}, `#${i + 1}  ${App.formatDate(a.date)}`),
        App.el('span', { style: { color: 'var(--accent)', fontWeight: '700' } },
          `${a.score}/${a.totalMark}  (${a.percentage}%)  — ${App.formatDuration(a.timeTakenSec)}`
        )
      );
      if (isCurrent) {
        row.appendChild(App.el('span', { className: 'status-badge badge-completed', style: { marginLeft: '8px' } }, '← This attempt'));
      }
      list.appendChild(row);
    });

    content.appendChild(list);
    details.appendChild(content);
    return details;
  }

  /* ── Answer Review ──────────────────────────────────────── */
  function buildAnswerReview() {
    const details = document.createElement('details');
    details.className = 'collapsible mb-lg';
    details.open = true;

    const summ = document.createElement('summary');
    summ.innerHTML = `📝 Full Answer Review  <span style="font-size:var(--text-xs);color:var(--text-muted)">▼</span>`;
    details.appendChild(summ);

    const content = App.el('div', { className: 'collapsible-content' });

    // Filter buttons
    const filters = App.el('div', { className: 'review-filters', role: 'group', 'aria-label': 'Filter questions' });
    const filterDefs = [
      { key: 'all',         label: 'All' },
      { key: 'correct',     label: '✓ Correct' },
      { key: 'wrong',       label: '✗ Wrong' },
      { key: 'unattempted', label: '— Unattempted' },
      { key: 'marked',      label: '◉ Marked' },
    ];
    filterDefs.forEach(({ key, label }) => {
      const btn = App.el('button', {
        className: `filter-btn${key === activeFilter ? ' active' : ''}`,
        'aria-pressed': key === activeFilter ? 'true' : 'false',
        dataset: { filter: key }
      }, label);
      btn.addEventListener('click', () => {
        activeFilter = key;
        App.qsa('.filter-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.filter === key);
          b.setAttribute('aria-pressed', b.dataset.filter === key ? 'true' : 'false');
        });
        renderReviewCards(reviewList);
      });
      filters.appendChild(btn);
    });
    content.appendChild(filters);

    // Review list
    const reviewList = App.el('div', { id: 'review-list' });
    renderReviewCards(reviewList);
    content.appendChild(reviewList);

    details.appendChild(content);
    return details;
  }

  function renderReviewCards(container) {
    container.innerHTML = '';
    const keys = ['A', 'B', 'C', 'D', 'E'];
    const marked = state.marked || [];

    let count = 0;
    questions.forEach((q, globalIdx) => {
      // answers keys may be strings after JSON round-trip
      const chosen = state.answers[globalIdx] ?? state.answers[String(globalIdx)];
      const answered = Array.isArray(chosen)
        ? chosen.length > 0
        : chosen !== undefined && chosen !== null && chosen !== '';
      const graded = q.answer !== undefined && q.answer !== null;
      const correct = answered && graded && App.isAnswerCorrect(q, chosen);
      const wrong = answered && graded && !correct;
      const isMarked = marked.includes(globalIdx);

      // Filter
      if (activeFilter === 'correct'     && !correct)    return;
      if (activeFilter === 'wrong'       && !wrong)      return;
      if (activeFilter === 'unattempted' && answered)    return;
      if (activeFilter === 'marked'      && !isMarked)   return;

      count++;
      const cardClass = correct ? 'card-correct' : wrong ? 'card-wrong' : 'card-unatt';
      const card = App.el('div', { className: `review-card ${cardClass}`, id: `review-question-${globalIdx}` });

      // Header
      const header = App.el('div', { className: 'review-q-header' },
        App.el('span', { className: 'review-q-num' }, `Q${globalIdx + 1} · ${q.sectionName}`)
      );
      const tagWrap = App.el('div', { style: { display: 'flex', gap: '4px', flexWrap: 'wrap' } });
      if (correct)  tagWrap.appendChild(App.el('span', { className: 'review-status-tag tag-correct' }, '✓ Correct'));
      if (wrong)    tagWrap.appendChild(App.el('span', { className: 'review-status-tag tag-wrong' },   '✗ Wrong'));
      if (!answered)tagWrap.appendChild(App.el('span', { className: 'review-status-tag tag-unatt' }, '— Skipped'));
      if (answered && !graded) tagWrap.appendChild(App.el('span', { className: 'review-status-tag tag-unatt' }, 'Answer key unavailable'));
      if (isMarked) tagWrap.appendChild(App.el('span', { className: 'review-status-tag tag-marked' },  '◉ Marked'));
      header.appendChild(tagWrap);
      card.appendChild(header);

      // Question text
      if (q.type === 'DESCRIPTIVE') {
        card.appendChild(App.el('div', { className: 'review-q-text upsc-descriptive-answer-text' },
          App.el('strong', {}, 'Your answer'),
          App.el('p', {}, typeof chosen === 'string' && chosen.trim() ? chosen : 'No answer recorded.')
        ));
        if (q.answerFramework) card.appendChild(App.el('div', { className: 'review-explanation' },
          App.el('strong', {}, 'Answer framework'),
          App.el('p', {}, q.answerFramework.join(' · '))
        ));
      }
      if (q.passage) {
        card.appendChild(App.el('section', { className: 'cgcat-passage', 'aria-label': 'Reading passage' },
          App.el('h3', {}, q.passageTitle || 'Reading Passage'),
          App.renderBilingualText(q.passage)
        ));
      }
      if ((paperMeta.sscCpo || paperMeta.imd) && q.img) {
        card.appendChild(App.el('img', { src: q.img, alt: q.imgAlt, loading: 'lazy' }));
      }
      const qText = App.el('div', { className: 'review-q-text' });
      qText.appendChild(paperMeta.imd && q.language
        ? App.el('pre', { className: 'imd-code' }, q.q)
        : App.renderBilingualText(q.q));
      if (paperMeta.imd && q.referenceUrl?.startsWith('https://')) {
        qText.appendChild(App.el('a', { href: q.referenceUrl, target: '_blank', rel: 'noopener noreferrer' }, ' View source'));
      }
      card.appendChild(qText);

      const oirVisual = App.renderOirVisual(q);
      if (oirVisual) card.appendChild(oirVisual);

      if (q.explanation) {
        const explanation = App.el('div', { className: 'review-explanation' });
        explanation.append(
          App.el('strong', {}, 'Explanation'),
          App.renderBilingualText(q.explanation)
        );
        if (wrong) {
          const selectedText = Array.isArray(chosen)
            ? chosen.map((index) => q.options?.[index]).filter(Boolean).join(', ')
            : q.options?.[chosen];
          const correctText = Array.isArray(q.answer)
            ? q.answer.map((index) => q.options?.[index]).filter(Boolean).join(', ')
            : q.options?.[q.answer];
          explanation.appendChild(App.el('p', { className: 'text-danger', style: { marginTop: 'var(--space-sm)' } },
            `Why your answer was wrong: “${selectedText || 'Selected option'}” does not match the correct meaning. The correct choice is “${correctText || 'the correct option'}”.`
          ));
        }
        card.appendChild(explanation);
      }

      // Options
      const optList = App.el('div', { className: 'review-options' });
      const correctOptions = Array.isArray(q.answer) ? q.answer.map(Number) : [Number(q.answer)];
      const chosenOptions = Array.isArray(chosen) ? chosen.map(Number) : [Number(chosen)];
      (q.options || []).forEach((opt, oi) => {
        const isAnswer = graded && correctOptions.includes(oi);
        const isChosen = answered && chosenOptions.includes(oi);
        const isBothWrong = isChosen && !isAnswer;

        let cls = 'review-opt';
        let icon = '';
        if (isAnswer)        { cls += ' opt-correct'; icon = '✓'; }
        else if (isBothWrong){ cls += ' opt-selected-wrong'; icon = '✗'; }

        const optEl = App.el('div', { className: cls },
          App.el('span', { className: 'opt-icon' }, icon),
          App.el('span', { className: 'opt-key-label' }, keys[oi]),
          App.el('span', {})
        );
        optEl.querySelector('span:last-child').appendChild(App.renderBilingualText(opt));

        // Show "Your answer" label
        if (isChosen) {
          const lbl = App.el('span', {
            style: {
              fontSize: 'var(--text-xs)',
              marginLeft: 'auto',
              color: isAnswer ? 'var(--success)' : 'var(--danger)',
              fontWeight: '700',
              flexShrink: '0'
            }
          }, 'Your answer');
          optEl.appendChild(lbl);
        }

        optList.appendChild(optEl);
      });
      if ((q.options || []).length) card.appendChild(optList);
      else if (q.type === 'NAT') {
        card.appendChild(App.el('p', {}, `Your answer: ${answered ? chosen : '—'}`));
        if (graded) card.appendChild(App.el('p', {}, `Correct answer: ${q.answer}`));
      }
      container.appendChild(card);
    });

    if (count === 0) {
      container.appendChild(App.el('div', {
        className: 'text-center text-muted',
        style: { padding: 'var(--space-xl)' }
      }, 'No questions match this filter.'));
    }
  }

  /* ── Action Buttons ─────────────────────────────────────── */
  function buildActions(nextPaper, allPapers) {
    const wrap = App.el('div', { className: 'result-actions' });

    const pdfBtn = App.el('button', {
      className: 'btn btn-primary btn-lg',
      'aria-label': 'Download this result as PDF'
    }, '📄 Download Result PDF');
    pdfBtn.addEventListener('click', () => {
      if (!window.LakshyaReport) {
        App.showToast('PDF report library could not be loaded.', 'error');
        return;
      }
      window.LakshyaReport.downloadIndividual({
        paperMeta,
        paperStateKey,
        state,
        questions,
      });
    });
    wrap.appendChild(pdfBtn);

    const overviewBtn = App.el('a', {
      href: 'performance-overview.html',
      className: 'btn btn-secondary btn-lg',
      'aria-label': 'View detailed performance overview'
    }, '📊 View Detailed Overview');
    wrap.appendChild(overviewBtn);

    if (paperMeta.groups) {
      wrap.append(App.el('a',{href:'grammar.html',className:'btn btn-primary'},'Continue Grammar Practice'));
      return wrap;
    }
    const homeBtn = App.el('a', { href: 'index.html', className: 'btn btn-secondary btn-lg' }, '⌂ Home');
    wrap.appendChild(homeBtn);
    wrap.appendChild(App.el('a', { href: paperMeta.imd ? 'imd.html#performance' : paperMeta.sscCpo ? 'ssc-cpo.html' : `subject.html?subject=${encodeURIComponent(subjectId)}`, className: 'btn btn-secondary btn-lg' }, '← Back to Subject'));

    const retakeBtn = App.el('button', { className: 'btn btn-secondary btn-lg' }, '🔄 Retake Paper');
    retakeBtn.addEventListener('click', () => {
      if (!confirm(`Retake "${paperMeta.title}"? Your previous scores will remain safely saved in history.`)) return;
      const prevAttempts = [...(state.attempts || [])];
      App.savePaperState(paperStateKey, {
        status: 'in_progress',
        answers: {},
        marked: [],
        visited: [],
        currentQuestion: 0,
        startedAt: new Date().toISOString(),
        totalQuestions: questions.length,
        attempts: prevAttempts,
      });
      window.location.href = `test.html?paper=${paperMeta.id}${practiceQuery ? `&${practiceQuery}` : ''}`;
    });
    wrap.appendChild(retakeBtn);

    if (nextPaper) {
      const nextBtn = App.el('button', { className: 'btn btn-primary btn-lg' },
        `Next: ${nextPaper.title} →`
      );
      nextBtn.addEventListener('click', async () => {
        if (nextPaper.sscCpo) {
          window.location.href = nextPaper.id.endsWith('subject-practice') ? 'ssc-cpo.html#practice' : `test.html?paper=${nextPaper.id}&timed=1`;
          return;
        }
        App.showToast('Loading next paper…');
        try {
          const data = await App.loadPaper(nextPaper.file);
          const qs   = App.flattenQuestions(data);
          const existing = App.getPaperState(nextPaper.id);
          if (!existing || existing.status === 'not_started' || !existing.status) {
            App.savePaperState(nextPaper.id, {
              status: 'in_progress',
              answers: {},
              marked: [],
              visited: [],
              currentQuestion: 0,
              startedAt: new Date().toISOString(),
              totalQuestions: qs.length,
              attempts: existing ? (existing.attempts || []) : [],
            });
          }
          window.location.href = `test.html?paper=${nextPaper.id}`;
        } catch (err) {
          App.showToast('Could not load next paper: ' + err.message, 'error');
        }
      });
      wrap.appendChild(nextBtn);
    }

    return wrap;
  }
})();
