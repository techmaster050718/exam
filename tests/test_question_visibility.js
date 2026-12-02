'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const document = { getElementById: () => null };
const window = {};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../js/app.js'), 'utf8'), {
  document,
  performance: { now: () => 0 },
  window,
});
const { App } = window;

test('general question pool excludes PYQs and exact copies, but preserves distinct practice', () => {
  const pyq = {
    paper: { subject: 'rrb-alp' },
    question: {
      q: 'Which clause is evaluated last?',
      options: ['ORDER BY', 'WHERE', 'GROUP BY', 'HAVING'],
      sourceType: 'OFFICIAL_PYQ',
    },
  };
  const practiceCopy = {
    paper: { subject: 'rrb-alp' },
    question: {
      q: 'Which clause is evaluated last? (Choose the correct option)',
      options: ['ORDER BY', 'WHERE', 'GROUP BY', 'HAVING'],
      sourceType: 'PRACTICE',
    },
  };
  const distinctPractice = {
    paper: { subject: 'rrb-alp' },
    question: {
      q: 'Which clause filters grouped rows?',
      options: ['ORDER BY', 'WHERE', 'GROUP BY', 'HAVING'],
      sourceType: 'PRACTICE',
    },
  };
  const sameQuestionOtherSubject = {
    paper: { subject: 'ibps-so-it' },
    question: { ...practiceCopy.question },
  };

  assert.deepEqual(
    App.filterGeneralQuestionPool([pyq, practiceCopy, distinctPractice, sameQuestionOtherSubject]),
    [distinctPractice, sameQuestionOtherSubject]
  );
});

test('Hindi PYQ instruction suffixes do not create a second general-pool entry', () => {
  const pyq = {
    paper: { subject: 'up-police-si' },
    question: { q: 'कौन सा सही है?', options: ['A', 'B'], sourceType: 'MEMORY_BASED_PYQ' },
  };
  const practiceCopy = {
    paper: { subject: 'up-police-si' },
    question: { q: 'कौन सा सही है? (सही विकल्प चुनिए)', options: ['A', 'B'], sourceType: 'PYQ_PATTERN' },
  };

  assert.deepEqual(App.filterGeneralQuestionPool([pyq, practiceCopy]), []);
});

test('PYQ patterns remain practice and source metadata is recognized', () => {
  const patternPractice = {
    paper: { subject: 'up-police-si' },
    question: { q: 'Pattern question', options: ['A', 'B'], source_label: 'PYQ_PATTERN' },
  };
  const memoryBased = {
    paper: { subject: 'up-police-si', paperType: 'MEMORY_BASED_PAPER' },
    question: { q: 'Memory question', options: ['A', 'B'] },
  };
  const nestedOfficialSource = {
    paper: { subject: 'up-police-si' },
    question: { q: 'Official question', options: ['A', 'B'], source: { source_type: 'OFFICIAL_PYQ' } },
  };

  assert.deepEqual(
    App.filterGeneralQuestionPool([patternPractice, memoryBased, nestedOfficialSource]),
    [patternPractice]
  );
});

test('registered UP SI and RRB ALP general pools contain no PYQ-source or exact PYQ copies', () => {
  const papers = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/papers.json'), 'utf8'));
  const pyqTypes = new Set(['OFFICIAL_PYQ', 'MEMORY_BASED_PYQ', 'MEMORY_BASED_PAPER', 'PYQ', 'REAL_PYQ']);

  for (const subject of ['up-police-si', 'rrb-alp']) {
    const indexed = papers
      .filter((paper) => paper.subject === subject && paper.file)
      .flatMap((paper) => {
        const data = JSON.parse(fs.readFileSync(path.join(__dirname, '..', paper.file), 'utf8'));
        return data.sections.flatMap((section) => section.questions.map((question) => ({ paper, question })));
      });
    const sourceQuestions = indexed.filter(({ paper, question }) => [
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
    ].some((type) => pyqTypes.has(String(type || '').trim().toUpperCase())));
    const sourceKeys = new Set(sourceQuestions.map(({ paper, question }) =>
      App.questionVisibilityKey(question, paper)
    ));
    const generalPool = App.filterGeneralQuestionPool(indexed);

    assert.ok(generalPool.every(({ paper, question }) =>
      !sourceKeys.has(App.questionVisibilityKey(question, paper))
    ), `${subject} general pool includes a PYQ or exact PYQ copy`);
  }
});
