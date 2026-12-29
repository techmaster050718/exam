const assert = require('assert');
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const supplied = JSON.parse(fs.readFileSync(path.join(root, 'official-exam-benchmarks.json'), 'utf8'));
const benchmarks = JSON.parse(fs.readFileSync(path.join(root, 'data', 'exam-benchmarks.json'), 'utf8'));
const rules = JSON.parse(fs.readFileSync(path.join(root, 'data', 'qualification-rules.json'), 'utf8'));

let passed = 0;
function test(name, fn) {
  fn();
  passed += 1;
  console.log(`PASS: ${name}`);
}

test('Supplied 249-record official benchmark file is structurally complete', () => {
  assert.strictEqual(supplied.declaredTotalRecords, 249);
  assert.strictEqual(supplied.records.length, 249);
  supplied.records.forEach((record) => {
    assert.strictEqual(record.verificationStatus, 'OFFICIAL_VERIFIED');
    assert.strictEqual(typeof record.cutoffMarks, 'number');
    assert.strictEqual(typeof record.maximumMarks, 'number');
    assert.ok(record.cutoffMarks >= 0);
    assert.ok(record.cutoffMarks <= record.maximumMarks);
    assert.ok(record.sourceUrl);
  });
});

test('Merged dataset preserves existing records and imports 249 verified records', () => {
  assert.strictEqual(benchmarks.acceptedOfficialRecordCount, 249);
  assert.strictEqual(benchmarks.rejectedOfficialRecordCount, 0);
  assert.strictEqual(benchmarks.records.filter((r) => r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 249);
  assert.ok(benchmarks.records.some((r) => r.examinationId === 'imd-2022'));
  assert.ok(benchmarks.records.some((r) => r.examinationId === 'ibps-so-it'));
  assert.ok(benchmarks.records.some((r) => r.examinationId === 'afcat'));
  assert.ok(benchmarks.records.some((r) => r.examinationId === 'ssc-cpo-dp-si'));
});

test('UP Police SI supplied records remain normalised and post-specific', () => {
  const up = supplied.records.filter((r) => r.examId === 'up-police-si');
  assert.strictEqual(up.length, 27);
  up.forEach((record) => {
    assert.strictEqual(record.scoreType, 'NORMALISED_MARKS');
    assert.strictEqual(record.stage, 'Final Merit');
    assert.ok(record.post);
    assert.ok(record.category);
  });
  assert.ok(up.some((r) => r.post === 'SI (Confidential)' && r.category === 'UR'));
  assert.ok(up.some((r) => r.post === 'ASI (Clerk)' && r.category === 'ST'));
  assert.ok(up.some((r) => r.post === 'ASI (Accounts)' && r.category === 'SC'));
});

test('UPSC CDS, CAPF AC and CSE official mappings are present', () => {
  const merged = benchmarks.records;
  assert.strictEqual(merged.filter((r) => r.examinationId === 'cds' && r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 30);
  assert.strictEqual(merged.filter((r) => r.examinationId === 'capf-ac' && r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 72);
  assert.strictEqual(merged.filter((r) => r.examinationId === 'upsc-cse' && r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 84);
  assert.strictEqual(merged.filter((r) => r.examinationId === 'nda-na' && r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 9);
  assert.strictEqual(merged.filter((r) => r.examinationId === 'nic-nielit' && r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK').length, 27);
});

test('CGCAT and CGEPT remain separate exams', () => {
  assert.ok(rules.exams['cgcat-ac']);
  assert.ok(rules.exams['cgcat-ac'].excludeAliases);
  assert.ok(rules.exams['cgcat-ac'].excludeAliases.includes('cgept'));
  assert.ok(rules.exams['icg-navik-gd']);
  assert.ok(rules.exams['icg-navik-db']);
  assert.ok(rules.exams['icg-yantrik']);
  assert.notStrictEqual(rules.exams['cgcat-ac'].name, rules.exams['icg-navik-gd'].name);
});

test('Official records have no null cutoff values or empty placeholders', () => {
  const official = benchmarks.records.filter((r) => r.recordType === 'OFFICIAL_NUMERICAL_BENCHMARK');
  official.forEach((record) => {
    assert.ok(record.cutoffMarks !== null && record.cutoffMarks !== '');
    assert.ok(record.maximumMarks !== null && record.maximumMarks !== '');
    assert.ok(record.officialSourceUrl);
    assert.strictEqual(record.sourceEvidenceVerified, true);
  });
});

console.log(`\nALL ${passed} OFFICIAL BENCHMARK TESTS PASSED`);
