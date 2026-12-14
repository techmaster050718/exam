'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const bankPath = path.join(root, 'data/ssb-oir-practice-100.json');
const bank = JSON.parse(fs.readFileSync(bankPath, 'utf8'));
const questions = bank.sections.flatMap((section) => section.questions);

function normalize(value) {
  return String(value || '').toLocaleLowerCase().replace(/\W+/g, ' ').trim();
}

function makeNode(tagName) {
  return {
    tagName,
    attributes: {},
    children: [],
    setAttribute(name, value) { this.attributes[name] = String(value); },
    appendChild(child) { this.children.push(child); return child; },
  };
}

const document = {
  getElementById: () => null,
  createElement: (tagName) => makeNode(tagName),
  createElementNS: (_namespace, tagName) => makeNode(tagName),
};
const window = {};
vm.runInNewContext(fs.readFileSync(path.join(root, 'js/app.js'), 'utf8'), {
  document,
  performance: { now: () => 0 },
  window,
});
const { App } = window;

test('SSB OIR bank has the required 100-question topic and difficulty distribution', () => {
  assert.equal(questions.length, 100);
  assert.deepEqual(bank.sections.map((section) => section.questions.length), [50, 50]);
  assert.deepEqual(
    Object.fromEntries(['Easy', 'Moderate', 'Advanced'].map((difficulty) => [
      difficulty,
      questions.filter((question) => question.difficulty === difficulty).length,
    ])),
    { Easy: 20, Moderate: 50, Advanced: 30 }
  );
  assert.deepEqual(
    Object.fromEntries(bank.sections[0].questions.reduce((counts, question) =>
      counts.set(question.topic, (counts.get(question.topic) || 0) + 1), new Map())),
    Object.fromEntries([
      'Number Series',
      'Alphabet Series',
      'Analogy',
      'Classification / Odd One Out',
      'Coding-Decoding',
      'Blood Relations',
      'Direction Sense',
      'Mathematical Operations',
      'Ranking and Order',
      'Word Formation / Logical Reasoning',
    ].map((topic) => [topic, 5]))
  );
  assert.deepEqual(
    Object.fromEntries(bank.sections[1].questions.reduce((counts, question) =>
      counts.set(question.topic, (counts.get(question.topic) || 0) + 1), new Map())),
    Object.fromEntries([
      ['Figure Series', 8],
      ['Figure Analogy', 7],
      ['Figure Classification', 7],
      ['Mirror Images', 6],
      ['Water Images', 5],
      ['Paper Folding and Cutting', 5],
      ['Embedded Figures', 4],
      ['Complete the Pattern', 4],
      ['Spatial Reasoning', 4],
    ])
  );
});

test('questions have unique IDs, four valid choices, explanations, and no existing SSB stem duplicates', () => {
  assert.equal(new Set(questions.map((question) => question.id)).size, 100);
  const contentSignatures = questions.map((question) => JSON.stringify([
    normalize(question.q),
    question.options.map(normalize),
    question.visual || '',
    question.optionVisuals || [],
  ]));
  assert.equal(new Set(contentSignatures).size, 100, 'duplicate question content found in the new bank');
  for (const question of questions) {
    assert.equal(question.options.length, 4, question.id);
    assert.ok(Number.isInteger(question.answer) && question.answer >= 0 && question.answer < 4, question.id);
    assert.ok(question.explanation.length >= 20, question.id);
  }

  const papers = JSON.parse(fs.readFileSync(path.join(root, 'data/papers.json'), 'utf8'));
  const existingQuestions = papers
    .filter((paper) => paper.subject === 'ssb-oir' && paper.id !== bank.id && paper.file)
    .flatMap((paper) => {
      const data = JSON.parse(fs.readFileSync(path.join(root, paper.file), 'utf8'));
      return data.sections.flatMap((section) => section.questions);
    });
  const existingStems = new Set(existingQuestions.map((question) => normalize(question.q)));
  assert.ok(questions.every((question) => !existingStems.has(normalize(question.q))));
});

test('all non-verbal questions render one question diagram and four answer figures', () => {
  const nonverbal = bank.sections[1].questions;
  assert.equal(nonverbal.length, 50);
  assert.ok(nonverbal.every((question) =>
    Array.isArray(question.optionVisuals) && question.optionVisuals.length === 4
  ));

  const series = App.renderOirVisual(nonverbal[0]);
  const classification = App.renderOirVisual(nonverbal[15]);
  const analogy = App.renderOirVisual(nonverbal[8]);
  const countCells = (node) =>
    (node.tagName === 'rect' && node.attributes.class === 'oir-visual-cell' ? 1 : 0) +
    node.children.reduce((total, child) => total + countCells(child), 0);
  nonverbal.forEach((question) => {
    assert.ok(countCells(App.renderOirVisual(question)) >= 4, question.id);
  });
  assert.equal(countCells(series), 7);
  assert.equal(countCells(classification), 4);
  assert.equal(countCells(analogy), 8);

  const byId = Object.fromEntries(nonverbal.map((question) => [question.id, question]));
  for (const [id, expected] of Object.entries({
    OIRN24: 'S0',
    OIRN26: 'D2',
    OIRN30: 'S3',
    OIRN32: 'D1',
    OIRN34: 'PO2',
    OIRN35: 'PO4',
    OIRN36: 'PO4',
    OIRN37: 'PO1',
    OIRN38: 'PO4',
  })) {
    assert.equal(byId[id].optionVisuals[byId[id].answer], expected, id);
  }
});

test('OIR filters create independent section/topic attempts and retain normal paper tracking', () => {
  const filtered = App.filterQuestionSections(bank, 0, 'Number Series');
  const result = App.flattenQuestions(filtered);
  assert.equal(result.length, 5);
  assert.ok(result.every((question) => question.topic === 'Number Series'));
  assert.ok(result.every((question, index) => question.globalIndex === index));
  assert.equal(App.getPracticeStateKey(bank.id, null, null, false), bank.id);
  assert.notEqual(App.getPracticeStateKey(bank.id, 0, 'Number Series', false), bank.id);
  assert.notEqual(App.getPracticeStateKey(bank.id, null, null, true), bank.id);
});
