const assert = require('assert');
const fs = require('fs');
const path = require('path');

const rules = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'qualification-rules.json'), 'utf8'));
const { evaluateQualification, STATUS, resolveExamKey } = require('../js/qualification-evaluator.js');

let passed = 0;
function test(name, fn) {
  fn();
  passed += 1;
  console.log(`PASS: ${name}`);
}

// 1. All requirements cleared (UP Police SI historical 400-mark scheme)
test('All requirements cleared (UP Police SI)', () => {
  const r = evaluateQualification({
    examId: 'up-police-si',
    category: 'General/UR',
    sections: [
      { name: 'General Hindi', obtained: 60, maximum: 100 },
      { name: 'Basic Law/Constitution/GK', obtained: 55, maximum: 100 },
      { name: 'Numerical and Mental Ability', obtained: 65, maximum: 100 },
      { name: 'Mental Aptitude/IQ/Reasoning', obtained: 70, maximum: 100 },
    ],
    overallObtained: 250,
    overallMax: 400,
  }, rules);
  assert.strictEqual(r.sectionalMinStatus, STATUS.CLEARED);
  assert.strictEqual(r.overallMinStatus, STATUS.CLEARED);
  assert.strictEqual(r.finalStatus, STATUS.CLEARED);
  assert.strictEqual(r.overall.minGap, 50);
  assert.strictEqual(r.overall.additionalMarksRequired, 0);
});

// 2. Overall cleared but sectional failed
test('Overall cleared but sectional failed (UP Police SI)', () => {
  const r = evaluateQualification({
    examId: 'up-police-si',
    category: 'General/UR',
    sections: [
      { name: 'General Hindi', obtained: 80, maximum: 100 },
      { name: 'Basic Law/Constitution/GK', obtained: 30, maximum: 100 },
      { name: 'Numerical and Mental Ability', obtained: 70, maximum: 100 },
      { name: 'Mental Aptitude/IQ/Reasoning', obtained: 70, maximum: 100 },
    ],
    overallObtained: 250,
    overallMax: 400,
  }, rules);
  assert.strictEqual(r.sectionalMinStatus, STATUS.NOT_CLEARED);
  assert.strictEqual(r.overallMinStatus, STATUS.CLEARED);
  assert.strictEqual(r.finalStatus, STATUS.NOT_CLEARED);
  assert.match(r.finalVerdict, /sectional/i);
});

// 3. Sectional cleared but overall failed
test('Sectional cleared but overall failed (UP Police SI)', () => {
  const r = evaluateQualification({
    examId: 'up-police-si',
    category: 'General/UR',
    sections: [
      { name: 'General Hindi', obtained: 40, maximum: 100 },
      { name: 'Basic Law/Constitution/GK', obtained: 40, maximum: 100 },
      { name: 'Numerical and Mental Ability', obtained: 40, maximum: 100 },
      { name: 'Mental Aptitude/IQ/Reasoning', obtained: 40, maximum: 100 },
    ],
    overallObtained: 160,
    overallMax: 400,
  }, rules);
  assert.strictEqual(r.sectionalMinStatus, STATUS.CLEARED);
  assert.strictEqual(r.overallMinStatus, STATUS.NOT_CLEARED);
  assert.strictEqual(r.finalStatus, STATUS.NOT_CLEARED);
  assert.strictEqual(r.overall.additionalMarksRequired, 40);
});

// 4. No sectional cutoff (RRB NTPC)
test('No sectional cutoff (RRB NTPC)', () => {
  const r = evaluateQualification({
    examId: 'rrb-ntpc',
    category: 'General/UR',
    sections: [
      { name: 'Maths', obtained: 2, maximum: 30 },
      { name: 'Reasoning', obtained: 25, maximum: 30 },
      { name: 'GA', obtained: 25, maximum: 40 },
    ],
    overallObtained: 52,
    overallMax: 100,
  }, rules);
  assert.strictEqual(r.sectionalMinStatus, STATUS.NOT_APPLICABLE);
  assert.strictEqual(r.overallMinStatus, STATUS.CLEARED);
  assert.strictEqual(r.finalStatus, STATUS.CLEARED);
});

// 5. Unknown cutoff (IBPS SO IT) -> NOT VERIFIED
test('Unknown cutoff returns NOT VERIFIED (IBPS SO IT)', () => {
  const r = evaluateQualification({
    examId: 'ibps-so-it',
    category: 'General/UR',
    sections: [{ name: 'Professional Knowledge', obtained: 45, maximum: 60 }],
    overallObtained: 45,
    overallMax: 60,
  }, rules);
  assert.strictEqual(r.sectionalMinStatus, STATUS.NOT_VERIFIED);
  assert.strictEqual(r.finalStatus, STATUS.NOT_VERIFIED);
});

// 6. Exact cutoff boundary (CSAT 66/200)
test('Exact cutoff boundary (UPSC CSE CSAT 66/200)', () => {
  const r = evaluateQualification({
    examId: 'upsc-cse',
    category: 'General/UR',
    sections: [
      { name: 'GS Paper I', obtained: 95, maximum: 200 },
      { name: 'CSAT Paper II', obtained: 66, maximum: 200 },
    ],
    overallObtained: 161,
    overallMax: 400,
    historicalCutoffByCategory: { 'General/UR': 87.98 },
  }, rules);
  const csat = r.sections.find((s) => s.name.includes('CSAT'));
  assert.strictEqual(csat.status, STATUS.CLEARED);
  assert.strictEqual(csat.gap, 0);
  // CSAT must NOT be added to GS-I for overall cutoff comparison
  assert.strictEqual(r.overall.obtained, 95);
  assert.strictEqual(r.overall.maximum, 200);
});

// 7. Negative marks precision
test('Negative marks full precision', () => {
  const r = evaluateQualification({
    examId: 'up-police-si',
    category: 'General/UR',
    sections: [
      { name: 'General Hindi', obtained: 34.75, maximum: 100 },
      { name: 'Basic Law/Constitution/GK', obtained: 60, maximum: 100 },
      { name: 'Numerical and Mental Ability', obtained: 60, maximum: 100 },
      { name: 'Mental Aptitude/IQ/Reasoning', obtained: 60, maximum: 100 },
    ],
    overallObtained: 214.75,
    overallMax: 400,
  }, rules);
  assert.strictEqual(r.sections[0].status, STATUS.NOT_CLEARED);
  assert.strictEqual(r.sections[0].additionalMarksRequired, 0.25);
});

// 8. Category change (RRB ALP CBT-1: ST 25% vs UR 40%)
test('Category change changes qualification (RRB ALP)', () => {
  const ur = evaluateQualification({ examId: 'rrb-alp', category: 'General/UR', sections: [], overallObtained: 30, overallMax: 100 }, rules);
  const st = evaluateQualification({ examId: 'rrb-alp', category: 'ST', sections: [], overallObtained: 30, overallMax: 100 }, rules);
  assert.strictEqual(ur.overallMinStatus, STATUS.NOT_CLEARED);
  assert.strictEqual(st.overallMinStatus, STATUS.CLEARED);
});

// 9. Incompatible paper format (CBAT T-score & GATE 1000-point)
test('Incompatible paper formats (CBAT T-score & GATE 1000)', () => {
  const cbat = evaluateQualification({ examId: 'rrb-alp', stage: 'CBAT', sections: [], overallObtained: 45, overallMax: 100 }, rules);
  const gate = evaluateQualification({ examId: 'gate-cse', isGateScore1000: true, sections: [], overallObtained: 650, overallMax: 1000 }, rules);
  assert.strictEqual(cbat.finalStatus, STATUS.NOT_DIRECTLY_COMPARABLE);
  assert.strictEqual(gate.finalStatus, STATUS.NOT_DIRECTLY_COMPARABLE);
});

// 10. CGCAT vs Navik/Yantrik strict separation
test('CGCAT AC strictly separated from Navik/Yantrik', () => {
  assert.strictEqual(resolveExamKey({ paperId: 'cgcat-mock-01', paperMeta: { title: 'CGCAT Assistant Commandant' } }, rules), 'cgcat-ac');
  assert.strictEqual(resolveExamKey({ paperId: 'icg-navik-gd-01', paperMeta: { title: 'ICG Navik GD' } }, rules), 'icg-navik-gd');
  const cgcat = evaluateQualification({ examId: 'cgcat-ac', category: 'General/UR', sections: [{ name: 'Section I', obtained: 35, maximum: 60 }], overallObtained: 35, overallMax: 60 }, rules);
  const navik = evaluateQualification({ examId: 'icg-navik-gd', category: 'General/UR', sections: [{ name: 'Section I', obtained: 30, maximum: 60 }, { name: 'Section II', obtained: 20, maximum: 50 }], overallObtained: 50, overallMax: 110 }, rules);
  assert.strictEqual(cgcat.finalStatus, STATUS.NOT_VERIFIED);
  assert.strictEqual(navik.sectionalMinStatus, STATUS.CLEARED);
});

// 11. IMD technical vs general aptitude separation (not directly comparable to normalized)
test('IMD raw practice not directly comparable to normalized official cutoff', () => {
  const imd = evaluateQualification({
    examId: 'imd-scientific-assistant',
    sections: [
      { name: 'General Aptitude', obtained: 65, maximum: 100 },
      { name: 'CS & IT', obtained: 75, maximum: 100 },
    ],
    overallObtained: 140,
    overallMax: 200,
  }, rules);
  assert.strictEqual(imd.finalStatus, STATUS.NOT_DIRECTLY_COMPARABLE);
  assert.strictEqual(imd.sectionalMinStatus, STATUS.NOT_VERIFIED);
});

// 12. CDS single subject must NOT issue combined verdict
test('CDS single subject returns INSUFFICIENT DATA for combined verdict', () => {
  const cds = evaluateQualification({
    examId: 'cds',
    sections: [{ name: 'English', obtained: 65, maximum: 100 }],
    overallObtained: 65,
    overallMax: 100,
  }, rules);
  assert.strictEqual(cds.sectionalMinStatus, STATUS.CLEARED);
  assert.strictEqual(cds.overall.status, STATUS.INSUFFICIENT_DATA);
  assert.strictEqual(cds.finalStatus, STATUS.INSUFFICIENT_DATA);
});

// 13. Central rules JSON contains all required exams
test('Central rules JSON covers all 40+ listed exams', () => {
  assert.ok(Object.keys(rules.exams).length >= 40);
});

// 14. Newly verified GATE CSE 2025 & 2026 annual qualifying marks
test('GATE CSE 2025 & 2026 verified official annual qualifying marks', () => {
  const g25ur = evaluateQualification({ examId: 'gate-cse', cycle: '2025', category: 'General/UR', sections: [], overallObtained: 29.2, overallMax: 100 }, rules);
  assert.strictEqual(g25ur.overallMinStatus, STATUS.CLEARED);
  assert.strictEqual(g25ur.sectionalMinStatus, STATUS.NOT_APPLICABLE);
  assert.strictEqual(g25ur.benchmarkYear, '2025');
  assert.strictEqual(g25ur.overall.minGap, 0);

  const g26sc = evaluateQualification({ examId: 'gate-cse', cycle: '2026', category: 'SC', sections: [], overallObtained: 19.5, overallMax: 100 }, rules);
  assert.strictEqual(g26sc.overallMinStatus, STATUS.NOT_CLEARED);
  assert.strictEqual(g26sc.overall.additionalMarksRequired, 0.5);
  assert.strictEqual(g26sc.benchmarkYear, '2026');
});

// 15. Newly verified CAPF AC Paper-II mandatory minimum (50 non-ExSM / 30 ExSM)
test('CAPF AC Paper-II verified qualifying minimum (ExSM vs General)', () => {
  const gen = evaluateQualification({
    examId: 'capf-ac',
    category: 'General/UR',
    sections: [
      { name: 'Paper-I', obtained: 140, maximum: 250 },
      { name: 'Paper-II', obtained: 45, maximum: 200 },
    ],
    overallObtained: 185,
    overallMax: 450,
  }, rules);
  assert.strictEqual(gen.sections[1].status, STATUS.NOT_CLEARED);
  assert.strictEqual(gen.sections[1].additionalMarksRequired, 5);
  assert.strictEqual(gen.finalStatus, STATUS.NOT_CLEARED);

  const exsm = evaluateQualification({
    examId: 'capf-ac',
    category: 'Ex-servicemen',
    sections: [
      { name: 'Paper-I', obtained: 110, maximum: 250 },
      { name: 'Paper-II', obtained: 30, maximum: 200 },
    ],
    overallObtained: 140,
    overallMax: 450,
  }, rules);
  assert.strictEqual(exsm.sections[1].status, STATUS.CLEARED);
  assert.strictEqual(exsm.sections[1].gap, 0);
  // Paper-I cutoff still NOT VERIFIED -> must NOT issue unconditional CLEARED verdict
  assert.strictEqual(exsm.finalStatus, STATUS.NOT_VERIFIED);
});

console.log(`\nALL ${passed} TESTS PASSED`);
