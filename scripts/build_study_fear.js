#!/usr/bin/env node
/** Build the Study & Fear question bank from its glossary. */
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data/study-fear');
const terms = JSON.parse(fs.readFileSync(path.join(dataDir, 'terms.json'), 'utf8'));
const forbiddenPairs = [
  ['Acrophobia', 'Hypsiphobia'], ['Haematophobia', 'Hemophobia'],
  ['Xenophobia', 'Ksenophobia'], ['Monophobia', 'Autophobia'],
  ['Gerontophobia', 'Gerascophobia'], ['Astraphobia', 'Brontophobia'],
  ['Aviophobia', 'Ornithophobia'], ['Demophobia', 'Ochlophobia'],
  ['Anthropophile', 'Philanthropist'], ['Hellenophile', 'Philhellene'],
  ['Phonology', 'Phonetics'],
].map((pair) => new Set(pair));
const conflicts = (a, b) => forbiddenPairs.some((pair) => pair.has(a.term) && pair.has(b.term));
const escape = (value) => String(value).replace(/[&<>"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[char]));
function choices(item, field) {
  const pool = terms.filter((other) => other.subsection === item.subsection && other.id !== item.id && !conflicts(item, other));
  const picked = [];
  for (let offset = 0; picked.length < 3 && offset < pool.length * 2; offset += 1) {
    const candidate = pool[(Number(item.id.slice(-3)) * 7 + offset * 5) % pool.length];
    if (!picked.includes(candidate) && !picked.some((other) => other[field] === candidate[field])) picked.push(candidate);
  }
  if (picked.length !== 3) throw new Error(`Could not find three unique distractors for ${item.term}`);
  const all = [item, ...picked].sort((a, b) => (a.id > b.id ? 1 : -1));
  return { options: all.map((entry) => entry[field]), answer: all.indexOf(item) };
}
const questions = terms.flatMap((item) => {
  const meaning = choices(item, 'english_meaning');
  const term = choices(item, 'term');
  return [
    { id: `${item.id}-meaning`, type: 'MCQ', topic: item.section, subtopic: item.subsection, q: `What does <strong>${escape(item.term)}</strong> mean?`, options: meaning.options, answer: meaning.answer, explanation: `<strong>${escape(item.term)}</strong> means ${escape(item.english_meaning)}. Hindi: ${escape(item.hindi_meaning)}.`, termId: item.id },
    { id: `${item.id}-term`, type: 'MCQ', topic: item.section, subtopic: item.subsection, q: `Which term is paired with <strong>${escape(item.english_meaning)}</strong>?`, options: term.options, answer: term.answer, explanation: `${escape(item.english_meaning)} is <strong>${escape(item.term)}</strong>. Hindi: ${escape(item.hindi_meaning)}.`, termId: item.id },
  ];
});
fs.writeFileSync(path.join(dataDir, 'mcqs.json'), JSON.stringify({ title: 'Study & Fear', sections: [{ name: 'Study & Fear', questions }] }, null, 2) + '\n');
console.log(`Generated ${questions.length} Study & Fear MCQs.`);
