(function () {
  'use strict';
  const { App } = window;
  let papers = [];
  let subjects = [];
  let topicStats = new Map();
  let cutoffBenchmarks = [];
  let qualificationRules = null;
  let learningResources = null;
  let lastStats = null;

  function classify(value) {
    if (!value.attempted) return 'Not Yet Assessed';
    if (value.attempted < 10) return 'Insufficient Data';
    const accuracy = value.correct / value.attempted * 100;
    if (accuracy >= 85 && value.sessions >= 2) return 'Mastered';
    if (accuracy >= 70) return 'Strong';
    if (accuracy >= 50) return 'Developing';
    return 'Weak';
  }

  function statusClass(status) {
    return `classic-status-${status.toLowerCase().replace(/[^a-z]+/g, '-')}`;
  }

  function escapeHtml(value) {
    return String(value == null ? '' : value).replace(/[&<>"']/g, (char) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
    }[char]));
  }

  function getResource(topic) {
    const combined = (learningResources?.resources || []).find((resource) =>
      new RegExp(resource.topicPattern, 'i').test(topic)
    );
    if (!combined) {
      return `https://www.youtube.com/results?search_query=${encodeURIComponent(`${topic} lesson interview competitive exam`)}`;
    }
    return combined.youtubeSearch;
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
      [papers, subjects] = await Promise.all([App.loadPapersList(), App.loadSubjects()]);
      [learningResources, cutoffBenchmarks, qualificationRules] = await Promise.all([
        fetch('data/learning-resource-search-links.json').then((response) => response.ok ? response.json() : null),
        fetch('data/exam-benchmarks.json').then((response) => response.ok ? response.json() : { records: [] }),
        fetch('data/qualification-rules.json').then((response) => response.ok ? response.json() : null).catch(() => null),
      ]);
      cutoffBenchmarks = cutoffBenchmarks.records || cutoffBenchmarks.benchmarks || [];
      await aggregateTopics();
      populateFilters();
      const requestedExamination = new URLSearchParams(window.location.search).get('examination');
      if (requestedExamination) {
        const matching = cutoffBenchmarks.find((record) => record.examinationId === requestedExamination);
        if (/^(SSC CPO|IMD )/.test(requestedExamination)) {
          const select = App.qs('#overview-examination');
          if ([...select.options].some(option => option.value === requestedExamination)) select.value = requestedExamination;
        } else if (matching) {
          const examSelect = App.qs('#overview-examination');
          const option = [...examSelect.options].find((item) =>
            matching.alternativeNames.some((alias) => normalizeText(item.value).includes(normalizeText(alias)))
          );
          if (option) examSelect.value = option.value;
        }
      }
      bindFilters();
      render();
    } catch (error) {
      App.showError(App.qs('#overview-topic-table'), 'Could not load Detailed Performance Overview', error.message);
    }
    App.finishStartup();
  }

  function completedEntries(store) {
    return Object.entries(store).flatMap(([key, state]) => {
      if (!/^(ssc-cpo-|imd-)/.test(key) || !state?.attempts?.length) return [[key, state]];
      return state.attempts.map(attempt => [key, {
        ...attempt, status: 'submitted', submittedAt: attempt.date
      }]);
    });
  }

  async function aggregateTopics() {
    const store = App.loadStore();
    topicStats = new Map();
    const period = App.qs('#overview-period')?.value || 'all';

    for (const [key, state] of completedEntries(store)) {
      if (!state || state.status !== 'submitted') continue;
      const submitted = new Date(state.submittedAt || state.startedAt || 0);
      if (period !== 'all' && Number.isFinite(submitted.getTime())) {
        const days = Number(period);
        if (submitted.getTime() < Date.now() - days * 86400000) continue;
      }

      const paperId = key.split('::')[0];
      const paper = state.grammar || papers.find((item) => item.id === paperId);
      if (!paper?.file) continue;
      if (state.grammar || paper.sscCpo || paper.imd) {
        for (const [topic, totals] of Object.entries(state.topicTotals || {})) {
          const subject = paper.paperSubject;
          const id = subject + '::' + topic;
          const current = topicStats.get(id) || {
            subject, topic, attempted: 0, correct: 0, incorrect: 0, sessions: new Set(),
            firstDate: state.submittedAt, lastDate: state.submittedAt
          };
          current.correct += totals.correct;
          current.incorrect += totals.wrong;
          current.attempted += totals.correct + totals.wrong;
          current.sessions.add(state.submittedAt);
          current.lastDate = state.submittedAt;
          topicStats.set(id, current);
        }
        continue;
      }
      let paperData;
      try {
        paperData = await App.loadPaper(paper.file);
      } catch {
        continue;
      }
      const questions = App.flattenQuestions(paperData);
      questions.forEach((question) => {
        const index = question.globalIndex;
        const chosen = state.answers?.[index] ?? state.answers?.[String(index)];
        if (chosen === undefined || chosen === null || chosen === '') return;
        const subject = question.subject || paper.paperSubject || paper.subject || 'General';
        const topic = question.topic || question.subtopic || question.sectionName || 'General';
        const id = `${subject}::${topic}`;
        const current = topicStats.get(id) || {
          subject,
          topic,
          attempted: 0,
          correct: 0,
          incorrect: 0,
          sessions: new Set(),
          firstDate: state.submittedAt || state.startedAt || null,
          lastDate: state.submittedAt || state.startedAt || null,
        };
        current.attempted += 1;
        if (Number(chosen) === Number(question.answer)) current.correct += 1;
        else current.incorrect += 1;
        current.sessions.add(state.submittedAt || state.startedAt || key);
        topicStats.set(id, current);
      });
    }

    topicStats.forEach((value) => {
      value.sessions = value.sessions.size;
      value.accuracy = value.attempted ? Math.round(value.correct / value.attempted * 1000) / 10 : 0;
      value.status = classify(value);
    });
  }

  function populateFilters() {
    const finished = new Set(completedEntries(App.loadStore()).filter(([, state]) => state?.status === 'submitted').map(([key]) => key.split('::')[0]));
    const exams = [...new Set(papers
      .filter((paper) => finished.has(paper.id))
      .map((paper) => (paper.sscCpo || paper.imd) ? paper.paperSubject : paper.exam || paper.paperSubject || paper.subject || 'General'))].sort();
    const subjectSelect = App.qs('#overview-subject');
    const examSelect = App.qs('#overview-examination');
    [...new Set([...topicStats.values()].map((value) => value.subject))].sort().forEach((subject) => {
      subjectSelect.appendChild(new Option(subject, subject));
    });
    exams.forEach((exam) => examSelect.appendChild(new Option(exam, exam)));

    const savedCategory = localStorage.getItem('lakshya_benchmark_category');
    if (savedCategory) App.qs('#overview-category').value = savedCategory;

    const stageSelect = App.qs('#overview-stage');
    const postSelect = App.qs('#overview-post');
    const regionSelect = App.qs('#overview-region');
    [...new Set(cutoffBenchmarks.map((record) => record.stage).filter(Boolean))].sort().forEach((value) => stageSelect.appendChild(new Option(value, value)));
    [...new Set(cutoffBenchmarks.map((record) => record.post || record.academy || record.branch).filter(Boolean))].sort().forEach((value) => postSelect.appendChild(new Option(value, value)));
    [...new Set(cutoffBenchmarks.map((record) => record.region || record.state).filter(Boolean))].sort().forEach((value) => regionSelect.appendChild(new Option(value, value)));
  }

  function bindFilters() {
    const filterToggle = App.qs('#overview-filter-toggle');
    const filterBar = App.qs('.classic-filter-bar');
    if (filterToggle && filterBar) {
      filterToggle.addEventListener('click', () => {
        const collapsed = filterBar.classList.toggle('collapsed');
        filterToggle.setAttribute('aria-expanded', String(!collapsed));
        filterToggle.textContent = collapsed ? 'Show Filters' : 'Hide Filters';
      });
    }
    ['overview-examination', 'overview-subject', 'overview-status', 'overview-period', 'overview-sort', 'overview-category', 'overview-year', 'overview-stage', 'overview-post', 'overview-region']
      .forEach((id) => App.qs(`#${id}`).addEventListener('change', async () => {
        if (id === 'overview-period') await aggregateTopics();
        if (id === 'overview-category') localStorage.setItem('lakshya_benchmark_category', App.qs('#overview-category').value);
        render();
      }));
  }

  function getFilteredRows() {
    const subject = App.qs('#overview-subject').value;
    const status = App.qs('#overview-status').value;
    const sort = App.qs('#overview-sort').value;
    const exam = App.qs('#overview-examination').value;
    let rows = [...topicStats.values()].filter((row) =>
      (!/^(SSC CPO|IMD )/.test(exam) || row.subject === exam) &&
      (!subject || row.subject === subject) &&
      (!status || row.status === status)
    );
    if (sort === 'lowest') rows.sort((a, b) => a.accuracy - b.accuracy);
    else if (sort === 'highest') rows.sort((a, b) => b.accuracy - a.accuracy);
    else if (sort === 'incorrect') rows.sort((a, b) => b.incorrect - a.incorrect);
    else if (sort === 'attempted') rows.sort((a, b) => b.attempted - a.attempted);
    else rows.sort((a, b) => {
      const priority = (value) => value.status === 'Weak' ? 0 : value.status === 'Developing' ? 1 : 5;
      return priority(a) - priority(b) || a.accuracy - b.accuracy;
    });
    return rows;
  }

  function normalizeText(value) {
    return String(value || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function matchingBenchmark(examName, paper = null) {
    const paperId = normalizeText(paper?.id);
    const officialFirst = (records) => {
      const official = records.filter((record) => record.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK');
      const pool = official.length ? official : records;
      return pool.find((record) => record.benchmarkType === 'WRITTEN_SELECTION_CUTOFF') ||
        pool.find((record) => record.benchmarkType === 'OVERALL_SELECTION_CUTOFF') ||
        pool.find((record) => record.benchmarkType === 'FINAL_MERIT_CUTOFF') ||
        pool[0] ||
        null;
    };
    if (paperId) {
      const byId = officialFirst(cutoffBenchmarks.filter((record) =>
        paperId.includes(record.examinationId) ||
        record.examinationId.includes(paperId)
      ));
      if (byId) return byId;
    }
    const paperSubject = normalizeText(paper?.paperSubject || paper?.subject);
    if (paperSubject) {
      const bySubject = officialFirst(cutoffBenchmarks.filter((record) =>
        [record.examinationName, ...(record.alternativeNames || [])].some((alias) => {
          const normalizedAlias = normalizeText(alias);
          return normalizedAlias.length >= 4 && (paperSubject.includes(normalizedAlias) || normalizedAlias.includes(paperSubject));
        })
      ));
      if (bySubject) return bySubject;
    }
    const normalized = normalizeText(examName);
    return officialFirst(cutoffBenchmarks.filter((record) =>
      [record.examinationName, ...(record.alternativeNames || [])].some((alias) => {
        const normalizedAlias = normalizeText(alias);
        return normalized.includes(normalizedAlias) || normalizedAlias.includes(normalized);
      })
    )) || null;
  }

  function getCategoryCutoff(benchmark, category) {
    if (!benchmark) return null;
    const categories = benchmark.officialCutoffs || {};
    if (typeof categories[category] === 'number') return categories[category];
    if (typeof benchmark.officialCutoffMarks === 'number') return benchmark.officialCutoffMarks;
    if (typeof benchmark.cutoffMarks === 'number') return benchmark.cutoffMarks;
    return null;
  }

  function getAttemptedExaminations() {
    const store = App.loadStore();
    const grouped = new Map();
    completedEntries(store).forEach(([key, state]) => {
      if (!state || state.status !== 'submitted') return;
      const paperId = key.split('::')[0];
      const paper = papers.find((item) => item.id === paperId);
      if (!paper) return;
      const examName = paper.exam || paper.paperSubject || paper.subject || paper.title || 'Other Examination';
      if (paper.sscCpo && paper.id.endsWith('subject-practice')) return;
      if (paper.imd && paper.imdTrack !== '2022') return;
      const benchmark = paper.imd ? cutoffBenchmarks.find(record => record.imd) : paper.sscCpo
        ? { ...cutoffBenchmarks.find(record => record.examinationId === 'ssc-cpo-dp-si'),
            examinationId: paper.paperSubject, examinationName: paper.paperSubject, alternativeNames: [] }
        : matchingBenchmark(examName, paper);
      if (!benchmark) return;
      const recordKey = benchmark.examinationId;
      const current = grouped.get(recordKey) || {
        benchmark,
        paperIds: new Set(),
        attempts: [],
        marksGained: 0,
        maximumMarks: 0,
      };
      current.paperIds.add(paperId);
      current.attempts.push({
        date: state.submittedAt || state.startedAt || null,
        score: Number(state.score ?? 0),
        totalMark: Number(state.totalMark ?? paper.questionCount ?? 0),
        percentage: Number(state.percentage ?? 0),
        accuracy: Number(state.accuracy ?? 0),
        penalty: Number(state.penalty ?? 0),
      });
      current.marksGained += Number(state.score ?? 0);
      current.maximumMarks += Number(state.totalMark ?? 0);
      grouped.set(recordKey, current);
    });
    grouped.forEach((value) => {
      value.attempts.sort((a, b) => new Date(a.date || 0).getTime() - new Date(b.date || 0).getTime());
    });
    return [...grouped.values()];
  }

  function render() {
    const rows = getFilteredRows();
    const attempted = rows.reduce((sum, row) => sum + row.attempted, 0);
    const correct = rows.reduce((sum, row) => sum + row.correct, 0);
    const incorrect = rows.reduce((sum, row) => sum + row.incorrect, 0);
    const mastered = rows.filter((row) => row.status === 'Mastered').length;
    const weak = rows.filter((row) => row.status === 'Weak').length;
    const accuracy = attempted ? Math.round(correct / attempted * 1000) / 10 : 0;
    App.qs('#overview-progress').innerHTML = [
      [attempted, 'Questions Attempted'],
      [`${accuracy}%`, 'Lifetime Accuracy'],
      [mastered, 'Mastered Topics'],
      [weak, 'Priority Weak Topics'],
    ].map(([value, label]) => `<div class="classic-progress-card"><strong>${value}</strong><span>${label}</span></div>`).join('');

    const attemptedExams = getAttemptedExaminations();
    const selectedExamination = App.qs('#overview-examination')?.value || '';
    const filteredAttemptedExams = selectedExamination
      ? attemptedExams.filter((group) => group.benchmark.examinationName.startsWith('SSC CPO') ? selectedExamination === group.benchmark.examinationName : [group.benchmark.examinationName, ...(group.benchmark.alternativeNames || [])].some((alias) => normalizeText(selectedExamination).includes(normalizeText(alias)) || normalizeText(alias).includes(normalizeText(selectedExamination))))
      : attemptedExams;
    App.qs('#overview-examination-table').innerHTML = filteredAttemptedExams.length ? filteredAttemptedExams.map((group) => {
      const attempts = group.attempts;
      const percentages = attempts.map((attempt) => attempt.percentage).filter((value) => Number.isFinite(value));
      const average = percentages.length ? percentages.reduce((sum, value) => sum + value, 0) / percentages.length : 0;
      const latest = attempts[attempts.length - 1]?.percentage ?? 0;
      const best = percentages.length ? Math.max(...percentages) : 0;
      const selectedCategory = App.qs('#overview-category')?.value || 'General/UR';
      const officialCutoff = getCategoryCutoff(group.benchmark, selectedCategory);
      let status = group.benchmark.imd ? 'Raw vs normalised' : group.benchmark.examinationName === 'SSC CPO Paper-I' ? '2024 scale differs' : 'Official Cutoff Unavailable';
      let gap = 'N/A';
      const latestAttempt = attempts[attempts.length - 1];
      const sameScoreScale = latestAttempt &&
        Number(latestAttempt.totalMark) === Number(group.benchmark.maximumMarks);
      if (officialCutoff != null && sameScoreScale) {
        const latestScore = Number(latestAttempt.score);
        gap = `${Math.round((latestScore - officialCutoff) * 100) / 100}`;
        status = latestScore >= officialCutoff ? 'Above Benchmark' : 'Below Benchmark';
      } else if (officialCutoff != null) {
        status = 'NOT DIRECTLY COMPARABLE';
      }
      const params = new URLSearchParams({ examination: group.benchmark.imd ? group.benchmark.examinationName : group.benchmark.examinationId });
      return `<tr>
        <td>${escapeHtml(group.benchmark.examinationName)}</td>
        <td>${group.paperIds.size}</td>
        <td>${group.marksGained.toFixed(2)}</td>
        <td>${group.maximumMarks.toFixed(2)}</td>
        <td>${Math.round(average * 10) / 10}%</td>
        <td>${latest}%</td><td>${Math.round(best * 10) / 10}%</td>
        <td>${group.benchmark.imd ? '<a href="imd.html#cutoffs">2022 · ' + App.imdCutoff(group.benchmark, App.qs('#overview-category').value) + '</a>' : group.benchmark.examinationName === 'SSC CPO Paper-I' ? '<a href="ssc-cpo.html#cutoffs">2024 reference</a>' : officialCutoff != null ? `${officialCutoff} marks` : 'Official cutoff unavailable'}</td>
        <td>${gap}</td><td>${status}</td>
        <td><a class="classic-action-link" href="performance-overview.html?${params.toString()}">View Detailed Overview</a></td>
      </tr>`;
    }).join('') : '<tr><td colspan="11">No valid completed examinations have been recorded.</td></tr>';

    App.qs('#overview-topic-table').innerHTML = rows.length ? rows.map((row) => {
      const resource = getResource(row.topic);
      const practiceUrl = row.subject.startsWith('IMD ') ? 'imd.html#revision' : row.subject.startsWith('SSC CPO') ? 'ssc-cpo.html#practice' : 'subject.html';
      return `<tr>
        <td>${escapeHtml(row.subject)}</td>
        <td>${escapeHtml(row.topic)}</td>
        <td>${row.attempted}</td><td>${row.correct}</td><td>${row.incorrect}</td>
        <td>${row.accuracy}%</td>
        <td class="${statusClass(row.status)}">${row.status}</td>
        <td><a class="classic-action-link" href="${resource.startsWith('http') ? escapeHtml(resource) : '#'}" target="_blank" rel="noopener noreferrer">${resource.startsWith('http') ? 'Watch Lesson' : 'Topic Search'}</a></td>
        <td><a class="classic-action-link" href="${practiceUrl}">Practise Topic</a></td>
      </tr>`;
    }).join('') : '<tr><td colspan="9">No topic-level performance has been recorded yet.</td></tr>';

    const recommendations = rows
      .filter((row) => row.status === 'Weak' || row.status === 'Developing')
      .sort((a, b) => a.accuracy - b.accuracy)
      .slice(0, 20);
    App.qs('#overview-recommendations').innerHTML = recommendations.length ? recommendations.map((row) => {
      const priority = row.status === 'Weak' ? 'High' : 'Medium';
      const resource = getResource(row.topic);
      return `<tr>
        <td>${priority}</td><td>${escapeHtml(row.topic)}</td><td>${row.accuracy}%</td>
        <td><a class="classic-action-link" href="${escapeHtml(resource)}" target="_blank" rel="noopener noreferrer">Watch Lesson</a></td>
        <td><a class="classic-action-link" href="revision.html${row.subject.startsWith('IMD ') ? '?module=imd-scientific-assistant-revision' : row.subject.startsWith('SSC CPO') ? '?module=ssc-cpo-si-revision' : ''}">Open Revision Notes</a></td>
        <td><a class="classic-action-link" href="${row.subject.startsWith('IMD ') ? 'imd.html#revision' : row.subject.startsWith('SSC CPO') ? 'ssc-cpo.html#practice' : 'subject.html'}">Practise Topic</a></td>
      </tr>`;
    }).join('') : '<tr><td colspan="6">No weak or developing topics currently require priority improvement.</td></tr>';

    const attemptedRecords = getAttemptedExaminations();
    const selectedCategory = App.qs('#overview-category')?.value || 'General/UR';
    const stage = App.qs('#overview-stage')?.value || '';
    const post = App.qs('#overview-post')?.value || '';
    const region = App.qs('#overview-region')?.value || '';
    const relevant = attemptedRecords
      .map((group) => group.benchmark)
      .filter((benchmark) =>
        (!stage || benchmark.stage === stage) &&
        (!post || benchmark.post === post || benchmark.academy === post || benchmark.branch === post) &&
        (!region || benchmark.region === region || benchmark.state === region)
      );
    App.qs('#overview-cutoffs').innerHTML = relevant.length ? relevant.map((benchmark) => {
      const ev = window.QualificationEvaluator && qualificationRules
        ? window.QualificationEvaluator.evaluateQualification({
            examId: benchmark.examinationId,
            stage: benchmark.stage,
            category: selectedCategory,
            benchmarks: cutoffBenchmarks,
          }, qualificationRules)
        : null;
      const qualSummary = ev
        ? `<br>Sectional status: <b>${escapeHtml(ev.sectionalMinStatus)}</b> · Overall rule: <b>${escapeHtml(ev.finalStatus)}</b>`
        : '';
      if (benchmark.imd) {
        return `<div class="classic-cutoff-item"><strong>IMD 2022</strong> · ${App.imdCutoff(benchmark, selectedCategory)} · Normalised reference only.${qualSummary} <a href="imd.html#cutoffs">View official lists</a></div>`;
      }
      const cutoff = getCategoryCutoff(benchmark, selectedCategory);
      const cutoffLabel = cutoff == null ? 'NOT_VERIFIED' : `${cutoff} marks`;
      return `<div class="classic-cutoff-item"><strong>${escapeHtml(benchmark.alternativeNames?.[0] || benchmark.examinationName)}</strong><br>Category: <b>${escapeHtml(selectedCategory)}</b> — Official cutoff: <b>${escapeHtml(cutoffLabel)}</b><br>Sectional qualifying requirement: ${escapeHtml(benchmark.sectionalCutoff != null ? benchmark.sectionalCutoff : 'Not specified')}${qualSummary}<br><a href="${escapeHtml(benchmark.officialSourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(benchmark.sourceDocument || benchmark.examinationName)} official source</a></div>`;
    }).join('') : '<p>No relevant official cutoff benchmark is available for the attempted examinations.</p>';
  }

  document.addEventListener('DOMContentLoaded', init);
})();
