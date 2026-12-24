#!/usr/bin/env node
const fs = require('fs'); const path = require('path');
const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data/study-fear');
const terms = JSON.parse(fs.readFileSync(path.join(dataDir, 'terms.json'), 'utf8'));
const bank = JSON.parse(fs.readFileSync(path.join(dataDir, 'mcqs.json'), 'utf8'));
const expected = { Phobia: 95, Philia: 70, Studies: 95 };
const counts = terms.reduce((all, item) => (all[item.section] = (all[item.section] || 0) + 1, all), {});
const questions = bank.sections.flatMap((section) => section.questions);
const fail = (message) => { throw new Error(message); };
if (terms.length !== 260 || new Set(terms.map((item) => `${item.section}:${item.term.toLowerCase()}`)).size !== 260) fail('Expected 260 unique terms.');
for (const [section, count] of Object.entries(expected)) if (counts[section] !== count) fail(`Expected ${count} ${section} terms.`);
if (terms.some((item) => !item.hindi_meaning || !item.english_meaning || !item.subsection)) fail('Every term needs English, Hindi, and subsection data.');
if (questions.length !== 520) fail('Expected 520 MCQs.');
for (const question of questions) {
  if (!Array.isArray(question.options) || question.options.length !== 4 || new Set(question.options).size !== 4) fail(`Invalid options: ${question.id}`);
  if (!Number.isInteger(question.answer) || question.answer < 0 || question.answer > 3) fail(`Invalid answer: ${question.id}`);
}
console.log(`Validated ${terms.length} terms and ${questions.length} MCQs.`);
