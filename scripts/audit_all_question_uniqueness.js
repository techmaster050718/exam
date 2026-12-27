#!/usr/bin/env node
/**
 * scripts/audit_all_question_uniqueness.js
 * Comprehensive project-wide question uniqueness, integrity & metadata audit for Lakshya.
 * Excludes backups, temp files, unreferenced metadata/answer-key files, and reports.
 */
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const DATA_DIR = path.join(ROOT, 'data');
const OUT_PATH = path.join(ROOT, 'audit-reports', process.argv[2] || 'uniqueness-audit.json');

function readJson(filePath) {
  return JSON.parse(fs.readFileSync(filePath, 'utf8'));
}

function getRawText(val) {
  if (!val) return '';
  if (typeof val === 'object') {
    // Retain both language variants.  Selecting only English hid a Hindi-only
    // collision (and made bilingual and English-only records look identical).
    return ['en', 'hi']
      .map((lang) => String(val[lang] || '').trim())
      .filter(Boolean)
      .join(' || ');
  }
  return String(val).trim();
}

function normalizeText(val) {
  let s = getRawText(val).normalize('NFKC');
  s = s.replace(/<[^>]+>/g, ' ');
  s = s.toLowerCase();
  s = s.replace(/^\s*(?:q\.?\s*\d+[\.\):\-]\s*)/i, '');
  s = s.replace(/[^a-z0-9\u0900-\u097f ]+/g, ' ');
  s = s.replace(/\s+/g, ' ').trim();
  return s;
}

function templateFingerprint(norm) {
  // Replace numbers to detect elementary template repetitions (e.g., "what is 20% of 500")
  return norm.replace(/\b\d+\b/g, '#');
}

function questionFingerprint(q) {
  const prompt = normalizeText(q.q || q.question || q.prompt || q.stem || q.text || '');
  // Options are deliberately sorted: reordering distractors does not make a
  // question new.  Answers are not included because their index changes when
  // options are reordered.
  const options = Array.isArray(q.options)
    ? q.options.map(normalizeText).filter(Boolean).sort().join(' | ')
    : '';
  return `${prompt} || ${options}`;
}

function extractQuestions(data) {
  const out = [];
  if (Array.isArray(data)) {
    data.forEach((q, idx) => {
      if (q && typeof q === 'object') out.push({ section: 'Default', q, index: idx });
    });
  } else if (data && typeof data === 'object') {
    if (Array.isArray(data.sections)) {
      data.sections.forEach((sec) => {
        if (sec && Array.isArray(sec.questions)) {
          sec.questions.forEach((q, idx) => {
            if (q && typeof q === 'object') out.push({ section: sec.name || 'Default', q, index: idx });
          });
        }
      });
    } else if (Array.isArray(data.questions)) {
      data.questions.forEach((q, idx) => {
        if (q && typeof q === 'object') out.push({ section: 'Default', q, index: idx });
      });
    } else if (Array.isArray(data.items)) {
      data.items.forEach((q, idx) => {
        if (q && typeof q === 'object') out.push({ section: 'Default', q, index: idx });
      });
    }
  }
  return out;
}

function mergeAnswerKey(data, akPath) {
  if (!akPath || !fs.existsSync(akPath)) return { merged: 0, missingFile: Boolean(akPath) };
  const ak = readJson(akPath);
  const byId = new Map();
  if (ak && Array.isArray(ak.answers)) {
    ak.answers.forEach((e) => {
      if (e && e.id) byId.set(e.id, e);
    });
  }
  let merged = 0;
  extractQuestions(data).forEach(({ q }) => {
    if (q.id && byId.has(q.id)) {
      const entry = byId.get(q.id);
      if (q.answer === undefined || q.answer === null) {
        if (typeof entry.correct_answer === 'string' && /^[A-D]$/i.test(entry.correct_answer.trim())) {
          q.answer = entry.correct_answer.trim().toUpperCase().charCodeAt(0) - 65;
          merged++;
        } else if (typeof entry.answer === 'number') {
          q.answer = entry.answer;
          merged++;
        }
      }
    }
  });
  return { merged, missingFile: false };
}

function run() {
  const subjects = readJson(path.join(DATA_DIR, 'subjects.json'));
  const papers = readJson(path.join(DATA_DIR, 'papers.json'));
  const subjectIds = new Set(subjects.map((s) => s.id));

  const internalPapers = papers.filter((p) => p.contentMode !== 'EXTERNAL_SOURCE');
  const externalPapers = papers.filter((p) => p.contentMode === 'EXTERNAL_SOURCE');

  const exactMap = new Map();      // rawLower -> [{paperId, subject, qId}]
  const normMap = new Map();       // normText -> [{paperId, subject, qId}]
  const questionMap = new Map();   // normalized prompt + unordered options
  const tplMap = new Map();        // templateFp -> count
  const idMap = new Map();         // q.id -> [paperId]
  const subjStats = new Map();     // subjectId -> { total, exactSet, normSet, dupList, withinDupCount, realPyqCount }

  const emptyQuestions = [];
  const missingAnswers = [];
  const invalidOptions = [];
  const missingImages = [];
  const missingPassages = [];
  const metadataMismatches = [];
  const missingQuestionCount = [];
  const brokenRefs = [];
  const reviewFlagged = [];
  const duplicatePaperIds = [];
  const missingQuestionIds = [];
  const seenPaperIds = new Set();

  let totalInstances = 0;
  let mergedAkTotal = 0;
  let typeCounts = { MCQ: 0, MSQ: 0, NAT: 0, OTHER: 0 };

  for (const p of papers) {
    if (seenPaperIds.has(p.id)) duplicatePaperIds.push(p.id);
    seenPaperIds.add(p.id);
    if (!subjectIds.has(p.subject)) {
      brokenRefs.push({ type: 'MISSING_SUBJECT', paperId: p.id, ref: p.subject });
    }
  }

  for (const p of internalPapers) {
    const filePath = p.file ? path.join(ROOT, p.file) : null;
    if (!filePath || !fs.existsSync(filePath)) {
      brokenRefs.push({ type: 'MISSING_FILE', paperId: p.id, ref: p.file });
      continue;
    }

    let data;
    try {
      data = readJson(filePath);
    } catch (e) {
      brokenRefs.push({ type: 'MALFORMED_JSON', paperId: p.id, ref: p.file, error: e.message });
      continue;
    }

    if (p.answerKey) {
      const akFull = path.join(ROOT, p.answerKey);
      const res = mergeAnswerKey(data, akFull);
      mergedAkTotal += res.merged;
      if (res.missingFile) {
        brokenRefs.push({ type: 'MISSING_ANSWER_KEY', paperId: p.id, ref: p.answerKey });
      }
    }

    const qs = extractQuestions(data);
    if (p.questionCount === undefined || p.questionCount === null) {
      missingQuestionCount.push({ paperId: p.id, actual: qs.length });
    } else if (p.questionCount !== qs.length) {
      metadataMismatches.push({ paperId: p.id, declared: p.questionCount, actual: qs.length });
    }

    if (!subjStats.has(p.subject)) {
      subjStats.set(p.subject, {
        subject: p.subject,
        papers: 0,
        total: 0,
        exactSet: new Set(),
        normSet: new Set(),
        normFreq: new Map(),
        realPyq: 0,
        aiGen: 0,
        other: 0,
      });
    }
    const st = subjStats.get(p.subject);
    st.papers++;

    qs.forEach(({ section, q, index }) => {
      totalInstances++;
      st.total++;

      const qt = String(q.type || 'MCQ').toUpperCase();
      if (qt === 'MCQ' || qt === 'MSQ' || qt === 'NAT') typeCounts[qt]++;
      else typeCounts.OTHER++;

      const srcType = String(q.sourceType || p.paperType || '').toUpperCase();
      if (srcType.includes('REAL_PYQ')) st.realPyq++;
      else if (srcType.includes('AI_GENERATED') || srcType.includes('PRACTICE')) st.aiGen++;
      else st.other++;

      if (q.id) {
        const key = `${q.id}`;
        if (!idMap.has(key)) idMap.set(key, []);
        idMap.get(key).push(p.id);
      } else {
        missingQuestionIds.push({ paperId: p.id, section, index: index + 1 });
      }

      if (q.reviewRequired) {
        reviewFlagged.push({ paperId: p.id, id: q.id || `${section}#${index + 1}`, reason: q.reviewReason || null });
      }

      const qField = q.q || q.question || q.prompt || q.stem || q.text || '';
      const raw = getRawText(qField);
      const rawKey = raw.toLowerCase().trim();
      const norm = normalizeText(qField);

      if (!norm) {
        emptyQuestions.push({ paperId: p.id, section, index: index + 1, id: q.id || null, raw });
      } else {
        st.exactSet.add(rawKey);
        st.normSet.add(norm);
        st.normFreq.set(norm, (st.normFreq.get(norm) || 0) + 1);

        if (!exactMap.has(rawKey)) exactMap.set(rawKey, []);
        exactMap.get(rawKey).push({ paperId: p.id, subject: p.subject, id: q.id || null });

        if (!normMap.has(norm)) normMap.set(norm, []);
        normMap.get(norm).push({ paperId: p.id, subject: p.subject, id: q.id || null });

        const questionKey = questionFingerprint(q);
        if (!questionMap.has(questionKey)) questionMap.set(questionKey, []);
        questionMap.get(questionKey).push({ paperId: p.id, subject: p.subject, id: q.id || null });

        const fp = templateFingerprint(norm);
        if (fp.includes('#')) {
          tplMap.set(fp, (tplMap.get(fp) || 0) + 1);
        }
      }

      // Check answers & options for scored MCQs
      if (qt === 'MCQ' && p.responseMode !== 'DESCRIPTIVE') {
        const opts = q.options;
        if (!Array.isArray(opts) || opts.length < 2) {
          invalidOptions.push({ paperId: p.id, id: q.id || null, index: index + 1 });
        } else if (typeof q.answer !== 'number' || q.answer < 0 || q.answer >= opts.length) {
          missingAnswers.push({ paperId: p.id, id: q.id || null, index: index + 1, answer: q.answer });
        }
      }

      // Check image references
      if (q.img) {
        const imgPath = path.join(ROOT, q.img);
        if (!fs.existsSync(imgPath)) missingImages.push({ paperId: p.id, id: q.id || null, img: q.img });
      }
      if (Array.isArray(q.optionImgs)) {
        q.optionImgs.forEach((im) => {
          if (im && !fs.existsSync(path.join(ROOT, im))) {
            missingImages.push({ paperId: p.id, id: q.id || null, img: im });
          }
        });
      }

      // Check passage phrasing without passage
      if (/\b(read the passage|based on the passage|according to the passage|following passage)\b/i.test(raw) && !q.passage) {
        missingPassages.push({ paperId: p.id, id: q.id || null, preview: raw.slice(0, 70) });
      }
    });
  }

  // Within-section vs cross-section duplicate stats
  let exactDupGroups = 0;
  let exactDupExtra = 0;
  for (const arr of exactMap.values()) {
    if (arr.length > 1) {
      exactDupGroups++;
      exactDupExtra += arr.length - 1;
    }
  }

  let normDupGroups = 0;
  let normDupExtra = 0;
  let crossSectionDupGroups = 0;
  for (const arr of normMap.values()) {
    if (arr.length > 1) {
      normDupGroups++;
      normDupExtra += arr.length - 1;
      const subjs = new Set(arr.map((x) => x.subject));
      if (subjs.size > 1) crossSectionDupGroups++;
    }
  }

  const fullQuestionDuplicateGroups = [...questionMap.values()].filter((arr) => arr.length > 1);

  const dupIds = [];
  for (const [id, pids] of idMap.entries()) {
    if (pids.length > 1) dupIds.push({ id, count: pids.length, papers: [...new Set(pids)] });
  }

  const topTemplates = [...tplMap.entries()]
    .filter(([, c]) => c >= 5)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 25)
    .map(([template, count]) => ({ template, count }));

  const sectionTable = [...subjStats.values()]
    .map((s) => ({
      subject: s.subject,
      papers: s.papers,
      total: s.total,
      exactUnique: s.exactSet.size,
      normUnique: s.normSet.size,
      withinSectionDupExtra: s.total - s.normSet.size,
    }))
    .sort((a, b) => b.withinSectionDupExtra - a.withinSectionDupExtra);

  // Separate SSB audit
  const ssbDir = path.join(DATA_DIR, 'ssb');
  const ssbFiles = fs.existsSync(ssbDir) ? fs.readdirSync(ssbDir).filter((f) => f.endsWith('.json')).sort() : [];
  let ssbTotal = 0;
  const ssbNormSet = new Set();
  const ssbPerFile = [];
  for (const f of ssbFiles) {
    const d = readJson(path.join(ssbDir, f));
    const items = extractQuestions(d);
    let fileNorm = new Set();
    let imgCount = 0;
    items.forEach(({ q }) => {
      ssbTotal++;
      if (q.image || q.img || q.svg) imgCount++;
      const text = q.q || q.question || q.prompt || q.word || q.topic || q.situation || q.title || q.text || '';
      const norm = normalizeText(text);
      if (norm) {
        ssbNormSet.add(norm);
        fileNorm.add(norm);
      }
    });
    ssbPerFile.push({ file: f, items: items.length, uniqueText: fileNorm.size, withVisual: imgCount });
  }

  const report = {
    generatedAt: new Date().toISOString(),
    summary: {
      subjects: subjects.length,
      registeredPapers: papers.length,
      internalPapers: internalPapers.length,
      externalPapers: externalPapers.length,
      externalDeclaredQuestions: externalPapers.reduce((s, p) => s + (p.questionCount || 0), 0),
      totalInternalQuestionInstances: totalInstances,
      emptyQuestionTexts: emptyQuestions.length,
      mergedFromSeparateAnswerKeys: mergedAkTotal,
      exactUniqueQuestions: exactMap.size,
      exactDuplicateGroups: exactDupGroups,
      exactExtraDuplicateOccurrences: exactDupExtra,
      normalizedUniqueQuestions: normMap.size,
      normalizedDuplicateGroups: normDupGroups,
      normalizedExtraDuplicateOccurrences: normDupExtra,
      fullQuestionDuplicateGroups: fullQuestionDuplicateGroups.length,
      fullQuestionExtraDuplicateOccurrences: fullQuestionDuplicateGroups.reduce((n, arr) => n + arr.length - 1, 0),
      crossSectionDuplicateGroups: crossSectionDupGroups,
      duplicateQuestionIds: dupIds.length,
      missingQuestionIds: missingQuestionIds.length,
      missingAnswersAfterKeyMerge: missingAnswers.length,
      invalidOptions: invalidOptions.length,
      missingImages: missingImages.length,
      missingPassages: missingPassages.length,
      metadataMismatches: metadataMismatches.length,
      missingQuestionCountField: missingQuestionCount.length,
      brokenRefs: brokenRefs.length,
      duplicatePaperIds: duplicatePaperIds.length,
      reviewRequiredFlagged: reviewFlagged.length,
      typeCounts,
    },
    ssb: {
      files: ssbFiles.length,
      totalItems: ssbTotal,
      uniqueNormalizedTextEntries: ssbNormSet.size,
      perFile: ssbPerFile,
    },
    discrepancyCheck: {
      mathCheck: `${totalInstances} (total) - ${emptyQuestions.length} (empty) - ${normMap.size} (normUnique) = ${totalInstances - emptyQuestions.length - normMap.size} (equals normalizedExtraDuplicateOccurrences=${normDupExtra})`,
      previousAuditNote: 'Earlier Python script skipped empty question texts from normMap, which caused 25197 - 21085 = 4112 vs extraDup=4106 (difference of 6 empty items).',
    },
    sectionTable,
    topTemplates,
    metadataMismatches,
    missingAnswersByPaper: missingAnswers.reduce((acc, x) => { acc[x.paperId] = (acc[x.paperId] || 0) + 1; return acc; }, {}),
    emptyQuestions,
    duplicateIds: dupIds,
    missingQuestionIds,
    // These are machine findings, not semantic judgements.  A reviewer can
    // use them to classify PYQ reuse, intentional references, or accidents.
    normalizedDuplicateGroups: [...normMap.entries()]
      .filter(([, occurrences]) => occurrences.length > 1)
      .map(([normalizedPrompt, occurrences]) => ({ normalizedPrompt, occurrences })),
    fullQuestionDuplicateGroups: [...questionMap.entries()]
      .filter(([, occurrences]) => occurrences.length > 1)
      .map(([fingerprint, occurrences]) => ({ fingerprint, occurrences })),
    brokenRefs,
    missingImages: missingImages.slice(0, 30),
    missingPassages: missingPassages.slice(0, 30),
    reviewFlagged,
  };

  fs.mkdirSync(path.dirname(OUT_PATH), { recursive: true });
  fs.writeFileSync(OUT_PATH, JSON.stringify(report, null, 2) + '\n', 'utf8');

  console.log('=== LAKSHYA UNIQUENESS AUDIT ===');
  console.log(JSON.stringify(report.summary, null, 2));
  console.log('\nDiscrepancy check:', report.discrepancyCheck.mathCheck);
  console.log('SSB:', `${ssbFiles.length} files | ${ssbTotal} items | ${ssbNormSet.size} unique normalized entries`);
  console.log('\nTop 12 sections by within-section duplicate occurrences:');
  sectionTable.slice(0, 12).forEach((s) => {
    console.log(`  ${s.subject.padEnd(36)} total=${String(s.total).padStart(5)} unique=${String(s.normUnique).padStart(5)} dup=${String(s.withinSectionDupExtra).padStart(5)}`);
  });
  console.log('\nMissing answers by paper (after merging answerKey):', report.missingAnswersByPaper);
  console.log('Metadata mismatches:', metadataMismatches);
  console.log(`Saved full report -> ${path.relative(ROOT, OUT_PATH)}`);
}

run();
