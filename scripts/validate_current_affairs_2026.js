#!/usr/bin/env node
const fs = require('fs'); const bank = JSON.parse(fs.readFileSync('data/current-affairs-2026-verified.json', 'utf8')); const qs = bank.sections.flatMap(s => s.questions); const fail = x => { throw new Error(x); };
if (new Set(qs.map(q => q.id)).size !== qs.length) fail('Duplicate IDs'); if (qs.some(q => q.options.length !== 4 || q.answer < 0 || q.answer > 3 || !q.explanation || !q.topic || !q.source_url)) fail('Invalid question metadata');
console.log(`Validated ${qs.length} questions across ${bank.sections.length} categories; ${qs.filter(q => q.q.startsWith('Consider')).length}/${qs.length} statement-based.`);
