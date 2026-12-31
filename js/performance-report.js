(function () {
  'use strict';

  const EXAM_STORE_KEY = 'ibps_mocktest_v1';
  const LEARNING_STORES = [
    ['lakshya_vocabulary_arsenal_v1', 'Vocabulary Arsenal'],
    ['lakshya_idiom_arsenal_v1', 'Idiom Arsenal'],
    ['lakshya_professional_interview_v1', 'Professional Interview Arsenal'],
  ];

  function getJsPdfConstructor() {
    return window.jspdf?.jsPDF || window.jsPDF || null;
  }

  function safeText(value) {
    return String(value == null ? '' : value)
      .replace(/[−–—]/g, '-')
      .replace(/[“”]/g, '"')
      .replace(/[‘’]/g, "'");
  }

  function toNumber(value, fallback = 0) {
    const number = Number(value);
    return Number.isFinite(number) ? number : fallback;
  }

  function normalizeExactAlias(examText, alias) {
    const exam = normalizeText(examText);
    const normalizedAlias = normalizeText(alias);
    if (!normalizedAlias) return false;
    if (normalizedAlias.length < 4) return exam === normalizedAlias;
    return exam === normalizedAlias ||
      exam.startsWith(`${normalizedAlias} `) ||
      exam.endsWith(` ${normalizedAlias}`);
  }

  function normalizeText(value) {
    return String(value || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function formatDate(value) {
    if (!value) return 'Unavailable';
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) return 'Unavailable';
    return date.toLocaleString([], { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
  }

  function formatDuration(seconds) {
    seconds = Math.max(0, Math.round(toNumber(seconds)));
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;
    if (h) return `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
    return `${m}:${String(s).padStart(2, '0')}`;
  }

  function filename(prefix = 'Complete') {
    const date = new Date();
    const yyyy = date.getFullYear();
    const mm = String(date.getMonth() + 1).padStart(2, '0');
    const dd = String(date.getDate()).padStart(2, '0');
    return prefix === 'Complete'
      ? `LAKSHYA_Performance_Report_${yyyy}-${mm}-${dd}.pdf`
      : `LAKSHYA_${prefix}_${yyyy}-${mm}-${dd}.pdf`;
  }

  function loadStore(key) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : {};
    } catch {
      return {};
    }
  }

  function loadLearning() {
    const modules = [];
    LEARNING_STORES.forEach(([key, name]) => {
      const progress = loadStore(key);
      if (!progress || typeof progress !== 'object') return;
      if (key.includes('vocabulary')) {
        modules.push({
          name,
          practised: toNumber(progress.practised),
          correct: toNumber(progress.correct),
          incorrect: toNumber(progress.incorrect),
          mastered: Object.values(progress.words || {}).filter((item) => item.status === 'mastered').length,
          revision: Object.values(progress.words || {}).filter((item) => item.status === 'revision').length,
          history: (progress.testHistory || []).length,
        });
      } else if (key.includes('idiom')) {
        modules.push({
          name,
          practised: toNumber(progress.practised),
          correct: toNumber(progress.correct),
          incorrect: toNumber(progress.incorrect),
          mastered: Object.values(progress.words || {}).filter((item) => item.status === 'mastered').length,
          revision: Object.values(progress.words || {}).filter((item) => item.status === 'revision').length,
          history: (progress.testHistory || []).length,
        });
      } else {
        modules.push({
          name,
          practised: toNumber(progress.practised),
          correct: toNumber(progress.correct),
          incorrect: toNumber(progress.incorrect),
          mastered: Object.values(progress.topics || {}).filter((item) => toNumber(item.correct) >= 3).length,
          revision: Object.values(progress.topics || {}).filter((item) => item.seen > item.correct).length,
          flashcards: toNumber(progress.flashcards),
          history: (progress.testHistory || []).length,
        });
      }
    });

    const ssb = loadStore('lakshya_ssb_v1');
    if (ssb && typeof ssb === 'object') {
      modules.push({
        name: 'SSB Practice',
        practised: (ssb.sessions || []).length,
        mastered: 0,
        revision: Object.keys(ssb.completed || {}).length,
      });
    }
    const geography = loadStore('lakshya_geography_bookmarks');
    if (Array.isArray(geography) && geography.length) {
      modules.push({ name: 'Map Practice', practised: geography.length, mastered: 0, revision: 0 });
    }
    return modules;
  }

  function examinationName(paperMeta) {
    if ((paperMeta?.sscCpo || paperMeta?.imd)) return paperMeta.paperSubject;
    return safeText(paperMeta?.exam || paperMeta?.paperSubject || paperMeta?.subject || paperMeta?.discipline || 'Other Examination');
  }

  function subjectName(paperMeta) {
    return safeText(paperMeta?.paperSubject || paperMeta?.subject || paperMeta?.discipline || 'General');
  }

  function collectCumulative(papers = []) {
    const store = loadStore(EXAM_STORE_KEY);
    const paperMap = new Map(papers.map((paper) => [paper.id, paper]));
    const states = [];

    Object.entries(store).forEach(([key, state]) => {
      if (!state || typeof state !== 'object') return;
      if (state.grammar && state.status !== 'submitted') return;
      const paperMeta = state.grammar || paperMap.get(key) || paperMap.get(key.split('::')[0]) || {
        id: key,
        title: key,
        subject: 'General',
      };
      if ((paperMeta.sscCpo || paperMeta.imd) && !state.attempts?.length && state.status !== 'submitted') return;
      if ((paperMeta.sscCpo || paperMeta.imd) && state.attempts?.length) {
        state.attempts.forEach(attempt => states.push({
          key, paperMeta, state: { ...attempt, submittedAt: attempt.date, status: 'submitted' }
        }));
      } else {
        states.push({ key, state, paperMeta });
      }
    });

    const completed = states.filter(({ state }) => state.status === 'submitted');
    const attempted = states.filter(({ state }) => state.status && state.status !== 'not_started');
    const history = [];
    const subjectStats = new Map();
    const topicStats = new Map();
    let questionsAttempted = 0;
    let correct = 0;
    let incorrect = 0;
    let unattempted = 0;
    let penalty = 0;
    let timeTaken = 0;
    let marksGained = 0;
    let maximumMarks = 0;

    completed.forEach(({ state, paperMeta }) => {
      const attempts = Array.isArray(state.attempts) ? state.attempts : [];
      if (attempts.length) {
        attempts.forEach((attempt, index) => {
          const rich = attempt.correct !== undefined || attempt.sectionStats;
          history.push({
            date: attempt.date || state.submittedAt || 'Unavailable',
            exam: examinationName(paperMeta),
            paper: paperMeta.title || paperMeta.id,
            score: toNumber(attempt.score, toNumber(state.score)),
            totalMark: toNumber(attempt.totalMark, toNumber(state.totalMark)),
            percentage: toNumber(attempt.percentage, toNumber(state.percentage)),
            accuracy: toNumber(attempt.accuracy, toNumber(state.accuracy)),
            correct: rich ? toNumber(attempt.correct) : (index === attempts.length - 1 ? toNumber(state.correct) : null),
            wrong: rich ? toNumber(attempt.wrong) : (index === attempts.length - 1 ? toNumber(state.wrong) : null),
            unattempted: rich ? toNumber(attempt.unattempted) : (index === attempts.length - 1 ? toNumber(state.unattempted) : null),
            penalty: toNumber(attempt.penalty, toNumber(state.penalty)),
            timeTakenSec: toNumber(attempt.timeTakenSec, toNumber(state.timeTakenSec)),
            paperId: paperMeta.id || null,
            paperSubject: paperMeta.paperSubject || paperMeta.subject || null,
          });
        });
      } else {
        history.push({
          date: state.submittedAt || state.startedAt || 'Unavailable',
          exam: examinationName(paperMeta),
          paper: paperMeta.title || paperMeta.id,
          score: toNumber(state.score),
          totalMark: toNumber(state.totalMark),
          percentage: toNumber(state.percentage),
          accuracy: toNumber(state.accuracy),
          correct: toNumber(state.correct),
          wrong: toNumber(state.wrong),
          unattempted: toNumber(state.unattempted),
          penalty: toNumber(state.penalty),
          timeTakenSec: toNumber(state.timeTakenSec),
          paperId: paperMeta.id || null,
          paperSubject: paperMeta.paperSubject || paperMeta.subject || null,
        });
      }

      (state.sectionStats || []).forEach((section) => {
        const name = (state.grammar || paperMeta.sscCpo || paperMeta.imd) ? paperMeta.paperSubject + ' / ' + section.name : section.name || 'General';
        const current = subjectStats.get(name) || { total: 0, correct: 0, wrong: 0, unattempted: 0, marks: 0, maxMarks: 0 };
        current.total += toNumber(section.total);
        current.correct += toNumber(section.correct);
        current.wrong += toNumber(section.wrong);
        current.unattempted += toNumber(section.unattempted);
        current.marks += toNumber(section.marks);
        current.maxMarks += toNumber(section.totalMarks);
        subjectStats.set(name, current);
        if (!state.topicTotals) topicStats.set(name, current);
      });
      Object.entries(state.topicTotals || {}).forEach(([topic, stats]) => {
        const name = paperMeta.paperSubject + ' · ' + topic;
        const totals = topicStats.get(name) || { correct: 0, wrong: 0, total: 0 };
        totals.correct += stats.correct;
        totals.wrong += stats.wrong;
        totals.total += stats.correct + stats.wrong;
        topicStats.set(name, totals);
      });

      correct += toNumber(state.correct);
      incorrect += toNumber(state.wrong);
      unattempted += toNumber(state.unattempted);
      penalty += toNumber(state.penalty);
      timeTaken += toNumber(state.timeTakenSec);
      questionsAttempted += toNumber(state.correct) + toNumber(state.wrong) + ((state.grammar || paperMeta.sscCpo || paperMeta.imd) ? 0 : toNumber(state.unattempted));
      marksGained += toNumber(state.score);
      maximumMarks += toNumber(state.totalMark);
    });

    const examStats = new Map();
    history.forEach((attempt) => {
      const current = examStats.get(attempt.exam) || { completed: 0, percentages: [], accuracies: [], attempted: 0, time: 0, exams: 0 };
      current.completed += 1;
      current.percentages.push(attempt.percentage);
      current.accuracies.push(attempt.accuracy);
      current.attempted += (attempt.correct == null ? 0 : toNumber(attempt.correct) + toNumber(attempt.wrong) + (/^(ssc-cpo-|imd-|egm-)/.test(attempt.paperId) ? 0 : toNumber(attempt.unattempted)));
      current.time += attempt.timeTakenSec;
      examStats.set(attempt.exam, current);
    });

    const average = (values) => values.length ? values.reduce((sum, value) => sum + value, 0) / values.length : 0;
    const overallAccuracy = correct + incorrect ? Math.round(correct / (correct + incorrect) * 1000) / 10 : 0;
    const completedPercentages = completed.map(({ state }) => toNumber(state.percentage));

    return {
      totals: {
        attemptedPapers: attempted.length,
        completedPapers: completed.length,
        uniquePapers: new Set(completed.map(({ key }) => key.split('::')[0])).size,
        questionsAttempted,
        correct,
        incorrect,
        unattempted,
        overallAccuracy,
        averagePercentage: completedPercentages.length ? Math.round(average(completedPercentages) * 10) / 10 : 0,
        timeTaken,
        bestPercentage: completedPercentages.length ? Math.max(...completedPercentages) : 0,
        penalty,
        marksGained,
        maximumMarks,
      },
      history,
      examStats,
      subjectStats,
      topicStats,
      learning: loadLearning(),
    };
  }

  async function addEmbeddedFonts(doc) {
    try {
      const response = await fetch('vendor/fonts/NotoSansDevanagari-Regular.ttf');
      if (!response.ok) return;
      const bytes = new Uint8Array(await response.arrayBuffer());
      let binary = '';
      const chunkSize = 0x8000;
      for (let i = 0; i < bytes.length; i += chunkSize) {
        binary += String.fromCharCode(...bytes.subarray(i, i + chunkSize));
      }
      const base64 = btoa(binary);
      doc.addFileToVFS('NotoSansDevanagari-Regular.ttf', base64);
      doc.addFont('NotoSansDevanagari-Regular.ttf', 'NotoSansDevanagari', 'normal');
    } catch {
      // The Times-based English report remains readable if the optional font cannot be loaded.
    }
  }

  function createPdf() {
    const JsPDF = getJsPdfConstructor();
    if (!JsPDF) throw new Error('PDF library was not loaded.');
    return new JsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4', compress: true });
  }

  function addBrandHeader(doc, subtitle) {
    doc.setFillColor(64, 11, 25);
    doc.rect(0, 0, 210, 30, 'F');
    doc.setTextColor(184, 150, 70);
    doc.setFont('times', 'bold');
    doc.setFontSize(18);
    doc.text('LAKSHYA', 14, 14);
    doc.setTextColor(255, 255, 255);
    doc.setFont('times', 'normal');
    doc.setFontSize(10);
    doc.text(safeText(subtitle).toUpperCase(), 14, 22);
  }

  function addFooters(doc) {
    const count = doc.getNumberOfPages();
    for (let page = 1; page <= count; page += 1) {
      doc.setPage(page);
      doc.setDrawColor(220, 220, 220);
      doc.line(14, 282, 196, 282);
      doc.setFont('helvetica', 'normal');
      doc.setFontSize(8);
      doc.setTextColor(100, 100, 100);
      doc.text('LAKSHYA - Prepare With Purpose', 14, 287);
      doc.text(`Owned and Managed by Abhay Ojha | Page ${page}/${count}`, 196, 287, { align: 'right' });
    }
  }

  function addTable(doc, headers, rows, startY, widths) {
    const tableOptions = {
      startY,
      head: [headers],
      body: rows,
      theme: 'grid',
      headStyles: { fillColor: [184, 150, 70], textColor: [64, 11, 25], fontStyle: 'bold' },
      alternateRowStyles: { fillColor: [250, 247, 239] },
      styles: { font: 'times', fontSize: 9, textColor: [37, 33, 29], cellPadding: 2, overflow: 'linebreak', lineColor: [203, 185, 141], lineWidth: 0.2 },
      margin: { left: 14, right: 14 },
      columnStyles: widths || {},
    };
    if (typeof doc.autoTable === 'function') doc.autoTable(tableOptions);
    else throw new Error('AutoTable plugin was not loaded.');
  }

  function addSectionTitle(doc, text, y) {
    doc.setFont('times', 'bold');
    doc.setFontSize(13);
    doc.setTextColor(101, 15, 36);
    doc.text(safeText(text), 14, y);
  }

  function downloadBlob(doc, name) {
    const blob = doc.output('blob');
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = name;
    anchor.style.display = 'none';
    document.body.appendChild(anchor);
    anchor.click();
    anchor.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 30000);
    return url;
  }

  async function downloadCumulative(papers = []) {
    const report = collectCumulative(papers);
    // The PDF remains fully usable if optional font loading is unavailable.
    let cutoffBenchmarks = [];
    let qualificationRules = null;
    try {
      const [bmRes, qrRes] = await Promise.all([
        fetch('data/exam-benchmarks.json'),
        fetch('data/qualification-rules.json').catch(() => null),
      ]);
      if (bmRes.ok) {
        const database = await bmRes.json();
        cutoffBenchmarks = database.records || database.benchmarks || [];
      }
      if (qrRes && qrRes.ok) {
        qualificationRules = await qrRes.json();
      }
    } catch {
      cutoffBenchmarks = [];
      qualificationRules = null;
    }
    const doc = createPdf();
    await addEmbeddedFonts(doc);
    addBrandHeader(doc, 'LAKSHYA - Complete Performance Report');
    doc.setFont('times', 'bold');
    doc.setFontSize(16);
    doc.setTextColor(101, 15, 36);
    doc.text('LAKSHYA - ACADEMIC & COMPETITIVE PERFORMANCE REPORT', 14, 42);
    doc.setFont('times', 'normal');
    doc.setFontSize(9);
    doc.setTextColor(100, 100, 100);
    doc.text('Examination Results & Learning Analytics', 14, 49);
    doc.text(`Generated: ${formatDate(new Date().toISOString())}`, 196, 49, { align: 'right' });

    const totals = report.totals;
    addSectionTitle(doc, 'I. PERFORMANCE AT A GLANCE', 62);
    addTable(doc,
      ['Metric', 'Value'],
      [
        ['Papers attempted', totals.attemptedPapers],
        ['Papers completed', totals.completedPapers],
        ['Unique papers completed', totals.uniquePapers],
        ['Questions attempted', totals.questionsAttempted],
        ['Correct answers', totals.correct],
        ['Incorrect answers', totals.incorrect],
        ['Unattempted questions', totals.unattempted],
        ['Total marks gained', totals.marksGained.toFixed(2)],
        ['Total maximum marks', totals.maximumMarks.toFixed(2)],
        ['Overall accuracy', `${totals.overallAccuracy}%`],
        ['Average score percentage', `${totals.averagePercentage}%`],
        ['Total preparation time', formatDuration(totals.timeTaken)],
        ['Best performance', `${totals.bestPercentage}%`],
        ['Negative marks lost', totals.penalty.toFixed(2)],
      ],
      66,
      { 0: { cellWidth: 95 }, 1: { cellWidth: 87 } }
    );

    doc.addPage();
    addBrandHeader(doc, 'Examination and Subject Analysis');
    addSectionTitle(doc, 'II. EXAMINATION-WISE PERFORMANCE', 42);
    const examRows = [...report.examStats.entries()].map(([exam, value]) => [
      exam,
      value.completed,
      `${Math.round((value.percentages.reduce((a, b) => a + b, 0) / value.percentages.length) * 10) / 10}%`,
      `${Math.round(Math.max(...value.percentages) * 10) / 10}%`,
      `${Math.round((value.accuracies.reduce((a, b) => a + b, 0) / value.accuracies.length) * 10) / 10}%`,
      value.attempted,
      formatDuration(value.time),
    ]);
    addTable(doc,
      ['Examination', 'Completed', 'Avg %', 'Best %', 'Accuracy', 'Attempted', 'Time'],
      examRows.length ? examRows : [['No completed examinations', '-', '-', '-', '-', '-', '-']],
      46,
      { 0: { cellWidth: 54 }, 1: { cellWidth: 20 }, 2: { cellWidth: 20 }, 3: { cellWidth: 20 }, 4: { cellWidth: 23 }, 5: { cellWidth: 25 }, 6: { cellWidth: 20 } }
    );

    addSectionTitle(doc, 'V. SUBJECT-WISE PERFORMANCE', doc.lastAutoTable ? doc.lastAutoTable.finalY + 12 : 100);
    const subjectRows = [...report.subjectStats.entries()].map(([subject, value]) => {
      const attempted = value.correct + value.wrong;
      return [subject, /^(SSC CPO|IMD |English Grammar Mastery)/.test(subject) ? attempted : attempted + value.unattempted, value.correct, value.wrong, `${attempted ? Math.round(value.correct / attempted * 1000) / 10 : 0}%`, `${value.marks.toFixed(2)}/${value.maxMarks.toFixed(2)}`];
    });
    addTable(doc,
      ['Subject', 'Attempted', 'Correct', 'Incorrect', 'Accuracy', 'Marks'],
      subjectRows.length ? subjectRows : [['No subject statistics available', '-', '-', '-', '-', '-']],
      doc.lastAutoTable.finalY + 16
    );

    doc.addPage();
    addBrandHeader(doc, 'Detailed Examination History');
    addSectionTitle(doc, 'III. DETAILED PAPER HISTORY', 42);
    const historyRows = report.history.map((attempt) => [
      formatDate(attempt.date),
      attempt.exam,
      safeText(attempt.paper),
      `${attempt.score}/${attempt.totalMark}`,
      toNumber(attempt.penalty).toFixed(2),
      `${attempt.percentage}%`,
      `${attempt.accuracy}%`,
      formatDuration(attempt.timeTakenSec),
    ]);
    addTable(doc,
      ['Date', 'Examination', 'Paper', 'Marks', 'Negative', 'Percentage', 'Accuracy', 'Time'],
      historyRows.length ? historyRows : [['Unavailable', 'No completed examinations', '-', '-', '-', '-', '-', '-']],
      46,
      { 0: { cellWidth: 31 }, 1: { cellWidth: 30 }, 2: { cellWidth: 46 }, 3: { cellWidth: 18 }, 4: { cellWidth: 18 }, 5: { cellWidth: 20 }, 6: { cellWidth: 20 }, 7: { cellWidth: 17 } }
    );

    const examHistory = report.history.filter(attempt => !attempt.paperId?.startsWith('egm-'));
    const attemptedExamNames = new Set(examHistory.map((attempt) => attempt.exam.toLowerCase()));
    const attemptedPaperSubjects = new Set(examHistory.map((attempt) => String(attempt.paperSubject || '').toLowerCase()).filter(Boolean));
    const attemptedPaperIds = new Set(examHistory.map((attempt) => String(attempt.paperId || '').toLowerCase()).filter(Boolean));
    const savedCategory = (() => {
      try { return localStorage.getItem('lakshya_benchmark_category') || 'General/UR'; }
      catch { return 'General/UR'; }
    })();
    const relevantCutoffs = cutoffBenchmarks.filter((benchmark) =>
      benchmark.imd ? [...attemptedPaperIds].some(id => id.startsWith('imd-2022-')) :
      benchmark.historicalPaperI ? [...attemptedPaperIds].some(id => id.startsWith('ssc-cpo-paper-i-')) :
      benchmark.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK' && [benchmark.examinationName, ...(benchmark.alternativeNames || [])].some((alias) =>
        [...attemptedPaperSubjects].some((subject) => subject.includes(alias.toLowerCase()) || alias.toLowerCase().includes(subject)) ||
        [...attemptedPaperIds].some((id) => id.includes(benchmark.examinationId)) ||
        [...attemptedExamNames].some((exam) => normalizeExactAlias(exam, alias))
      )
    );
    doc.addPage();
    addBrandHeader(doc, 'Competitive Benchmark and Cutoff Analysis');
    addSectionTitle(doc, 'IV. COMPETITIVE BENCHMARK & CUTOFF ANALYSIS', 42);
    const cutoffRows = relevantCutoffs.length
      ? relevantCutoffs.map((benchmark) => {
          const ev = window.QualificationEvaluator && qualificationRules
            ? window.QualificationEvaluator.evaluateQualification({
                examId: benchmark.examinationId,
                stage: benchmark.stage,
                category: savedCategory,
                benchmarks: cutoffBenchmarks,
              }, qualificationRules)
            : null;
          if (benchmark.imd) {
            return [
              'IMD Scientific Assistant', '2022', 'Raw practice', window.App.imdCutoff(benchmark, savedCategory), 'N/A',
              ev ? `${ev.finalStatus} · Normalised official result` : 'Normalised official result. Reference only.'
            ];
          }
          if (benchmark.historicalPaperI) {
            return [
              'SSC CPO Paper I', '2024', 'Not comparable', 'See SSC historical lists', 'N/A',
              ev ? `${ev.finalStatus} · Different scale/format` : 'Different marking scale and exam format'
            ];
          }
          const normalizedCategory = savedCategory;
          const cutoff = benchmark.officialCutoffs?.[normalizedCategory]
            ?? benchmark.officialCutoffMarks
            ?? benchmark.cutoffMarks
            ?? null;
          return [
            benchmark.alternativeNames?.[0] || benchmark.examinationName,
            ev && ev.benchmarkYear ? String(ev.benchmarkYear) : (benchmark.examinationYear ? String(benchmark.examinationYear) : 'Not published in verified dataset'),
            'Not direct user-score comparison',
            cutoff == null ? 'NOT_VERIFIED' : `${cutoff} marks`,
            'N/A',
            `${ev ? `Sec: ${ev.sectionalMinStatus} · ` : ''}${cutoff == null ? 'NOT_VERIFIED' : 'Official verified cutoff'} · ${savedCategory} category`
          ];
        })
      : [['No relevant official cutoff benchmark is available for the attempted examinations', '-', '-', '-', '-', '-']];
    addTable(doc,
      ['Target Exam', 'Official Cutoff Year', 'Comparable User Score', 'Previous Cutoff', 'Difference', 'Status'],
      cutoffRows,
      46
    );
    doc.setFont('times', 'normal');
    doc.setFontSize(9);
    doc.setTextColor(97, 89, 78);
    let sourceY = doc.lastAutoTable.finalY + 12;
    relevantCutoffs.forEach((benchmark) => {
      const label = benchmark.imd ? 'IMD Scientific Assistant - SSC final result, 17 February 2023 (open PDF)' : `${benchmark.examinationName} official source: ${benchmark.officialSourceUrl}`;
      doc.text(label, 14, sourceY);
      doc.link(14, sourceY - 3, 182, 5, { url: benchmark.officialSourceUrl });
      sourceY += 7;
    });

    doc.addPage();
    addBrandHeader(doc, 'Learning and Preparation Analytics');
    addSectionTitle(doc, 'VI. LEARNING PROGRESS', 42);
    const learningRows = report.learning.map((module) => [
      module.name,
      module.practised || 0,
      module.correct || 0,
      module.incorrect || 0,
      module.mastered || 0,
      module.revision || 0,
      module.flashcards || 0,
      module.history || 0,
    ]);
    addTable(doc,
      ['Module', 'Practised', 'Correct', 'Incorrect', 'Mastered', 'Revision', 'Flashcards', 'Tests'],
      learningRows.length ? learningRows : [['No learning activity recorded', '-', '-', '-', '-', '-', '-', '-']],
      46
    );

    addSectionTitle(doc, 'Preparation Recommendations', doc.lastAutoTable.finalY + 12);
    const recommendations = [];
    if (!totals.completedPapers) recommendations.push('Complete an examination paper to begin generating measured performance trends.');
    if (totals.overallAccuracy < 60) recommendations.push('Review incorrect answers and revise weak topics before repeating timed tests.');
    if (totals.penalty > 0) recommendations.push(`You lost ${totals.penalty.toFixed(2)} marks to negative marking. Improve question selection and unattempt uncertain questions.`);
    if (report.learning.some((module) => (module.revision || 0) > 0)) recommendations.push('Use the Weak Words, Weak Idioms or Weak Topics revision modules for spaced repetition.');
    const examWeak = [...report.topicStats.entries()]
      .filter(([topic, totals]) => /^(SSC CPO|IMD )/.test(topic) && totals.wrong > 0)
      .sort((a, b) => b[1].wrong - a[1].wrong).slice(0, 3);
    for (const [topic, totals] of examWeak) {
      recommendations.push(`Revise ${topic} (${totals.wrong} incorrect responses).`);
    }
    if (!recommendations.length) recommendations.push('Maintain the current routine and continue covering topics not yet attempted.');

    doc.setFont('helvetica', 'normal');
    doc.setFontSize(9);
    doc.setTextColor(60, 60, 60);
    let y = doc.lastAutoTable.finalY + 18;
    recommendations.forEach((recommendation) => {
      const lines = doc.splitTextToSize(`• ${recommendation}`, 182);
      doc.text(lines, 14, y);
      y += lines.length * 5 + 3;
    });

    addSectionTitle(doc, 'Correct vs Incorrect', y + 6);
    const chartY = y + 14;
    doc.setFillColor(46, 125, 50);
    doc.rect(14, chartY, 70 * (totals.correct / Math.max(1, totals.correct + totals.incorrect)), 8, 'F');
    doc.setFillColor(198, 40, 40);
    doc.rect(84, chartY, 70 * (totals.incorrect / Math.max(1, totals.correct + totals.incorrect)), 8, 'F');
    doc.setFontSize(8);
    doc.setTextColor(40, 40, 40);
    doc.text(`Correct: ${totals.correct}`, 14, chartY + 13);
    doc.text(`Incorrect: ${totals.incorrect}`, 84, chartY + 13);

    addSectionTitle(doc, 'YOUR NEXT STEP', chartY + 28);
    doc.setFont('times', 'normal');
    doc.setFontSize(9);
    doc.setTextColor(37, 33, 29);
    doc.text('Open the detailed topic-level analysis, revision plan and learning resources.', 14, chartY + 36);
    const deployedOrigin = window.location.protocol.startsWith('http') ? window.location.origin : '';
    const overviewUrl = deployedOrigin ? `${deployedOrigin}${window.location.pathname.replace(/[^/]*$/, 'performance-overview.html')}` : 'Detailed performance overview is available from the LAKSHYA homepage.';
    doc.setTextColor(101, 15, 36);
    doc.text('View Detailed Performance Overview', 14, chartY + 44);
    if (deployedOrigin) doc.link(14, chartY + 41, 86, 5, { url: overviewUrl });

    addFooters(doc);
    const name = filename('Complete');
    downloadBlob(doc, name);
    return name;
  }

  async function downloadIndividual(options) {
    const { paperMeta, state, questions = [] } = options;
    const doc = createPdf();
    await addEmbeddedFonts(doc);
    addBrandHeader(doc, 'LAKSHYA - Individual Examination Report');
    doc.setFont('times', 'bold');
    doc.setFontSize(16);
    doc.setTextColor(26, 18, 8);
    doc.text(safeText(paperMeta?.title || 'Examination Result'), 14, 42);
    doc.setFont('helvetica', 'normal');
    doc.setFontSize(9);
    doc.setTextColor(100, 100, 100);
    doc.text(`Attempt date: ${formatDate(state.submittedAt || state.startedAt)}`, 14, 49);

    addSectionTitle(doc, 'Attempt Summary', 62);
    addTable(doc,
      ['Metric', 'Value'],
      [
        ['Examination', examinationName(paperMeta)],
        ['Paper', paperMeta?.title || 'Unavailable'],
        ['Marks obtained', `${toNumber(state.score)}/${toNumber(state.totalMark)}`],
        ['Percentage', `${toNumber(state.percentage)}%`],
        ['Accuracy', `${toNumber(state.accuracy)}%`],
        ['Correct answers', toNumber(state.correct)],
        ['Incorrect answers', toNumber(state.wrong)],
        ['Unattempted', toNumber(state.unattempted)],
        ['Negative marks lost', toNumber(state.penalty).toFixed(2)],
        ['Time taken', formatDuration(state.timeTakenSec)],
      ],
      66
    );

    doc.addPage();
    addBrandHeader(doc, 'Subject and Topic Analysis');
    addSectionTitle(doc, 'Subject-Wise Performance', 42);
    const subjectRows = (state.sectionStats || []).map((section) => [
      section.name || 'General',
      (state.grammar || paperMeta?.sscCpo || paperMeta?.imd) ? toNumber(section.correct) + toNumber(section.wrong) : toNumber(section.total),
      toNumber(section.correct),
      toNumber(section.wrong),
      `${toNumber(section.correct) + toNumber(section.wrong) ? Math.round(toNumber(section.correct) / (toNumber(section.correct) + toNumber(section.wrong)) * 1000) / 10 : 0}%`,
      `${toNumber(section.marks).toFixed(2)}/${toNumber(section.totalMarks).toFixed(2)}`,
    ]);
    addTable(doc,
      ['Subject', 'Attempted', 'Correct', 'Incorrect', 'Accuracy', 'Marks'],
      subjectRows.length ? subjectRows : [['No subject statistics available', '-', '-', '-', '-', '-']],
      46
    );

    addSectionTitle(doc, 'Topic-Wise Performance', doc.lastAutoTable.finalY + 12);
    const topics = new Map();
    questions.forEach((question) => {
      const topic = question.topic || question.subtopic || question.sectionName || 'General';
      const chosen = state.answers?.[question.globalIndex] ?? state.answers?.[String(question.globalIndex)];
      if (chosen === undefined || chosen === null || chosen === '') return;
      const current = topics.get(topic) || { attempted: 0, correct: 0 };
      current.attempted += 1;
      if (Number(chosen) === Number(question.answer)) current.correct += 1;
      topics.set(topic, current);
    });
    const topicRows = [...topics.entries()].map(([topic, value]) => {
      const accuracy = value.attempted ? Math.round(value.correct / value.attempted * 1000) / 10 : 0;
      return [topic, value.attempted, `${accuracy}%`, accuracy >= 60 ? 'Strong' : 'Revision needed'];
    });
    addTable(doc,
      ['Topic', 'Attempted', 'Accuracy', 'Status'],
      topicRows.length ? topicRows : [['No topic statistics available', '-', '-', '-']],
      doc.lastAutoTable.finalY + 16
    );

    addFooters(doc);
    const name = `${filename(safeText(paperMeta?.title || 'Individual Result').replace(/[^a-z0-9]+/gi, '_').replace(/^_|_$/g, '').slice(0, 50))}`;
    downloadBlob(doc, name);
    return name;
  }

  window.LakshyaReport = {
    collectCumulative,
    downloadCumulative,
    downloadIndividual,
  };
})();
