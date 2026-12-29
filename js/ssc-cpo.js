(function () {
  'use strict';
  const { App } = window;
  let metadata = null;
  let practice = null;
  let papers = [];
  let activeTab = 'overview';


  async function init() {
    App.initTheme();
    App.applyBranding().catch(() => {});
    const toggle = App.qs('#theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => {
      toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    });
    try {
      const [meta, practiceData, papersData] = await Promise.all([
        fetch('data/ssc-cpo-si.json').then((response) => response.ok ? response.json() : Promise.reject(new Error('Could not load SSC CPO metadata'))),
        fetch('data/ssc-cpo-subject-practice.json').then((response) => response.ok ? response.json() : Promise.reject(new Error('Could not load practice bank'))),
        App.loadPapersList()
      ]);
      metadata = meta;
      practice = practiceData;
      papers = papersData.filter((paper) => paper.sscCpo && paper.id.startsWith('ssc-cpo-paper-'));
      renderHero();
      bindTabs();
      if (['#practice', '#cutoffs'].includes(location.hash)) App.qs(`[data-tab="${location.hash.slice(1)}"]`).click();
      else renderActiveTab();
    } catch (error) {
      App.showError(App.qs('#cpo-content'), 'Could not load SSC CPO section', error.message);
    }
    App.finishStartup();
  }

  function renderHero() {
    const mocks = papers.length;
    const mockQuestions = papers.reduce((total, paper) => total + (paper.questionCount || 0), 0);
    const practiceCount = practice.sections.reduce((total, section) => total + section.questions.length, 0);
    App.qs('#cpo-hero-stats').innerHTML = `
      <div><strong>${mocks}</strong><span>Full-length mocks</span></div>
      <div><strong>${mockQuestions + practiceCount}</strong><span>Question slots</span></div>
      <div><strong>${papers.filter((paper) => paper.paperSubject === 'SSC CPO Paper-I').length}</strong><span>Paper-I mocks</span></div>
      <div><strong>${papers.filter((paper) => paper.paperSubject === 'SSC CPO Paper-II').length}</strong><span>Paper-II mocks</span></div>`;
  }

  function bindTabs() {
    App.qsAll('.cpo-tab').forEach((tab) => tab.addEventListener('click', () => {
      App.qsAll('.cpo-tab').forEach((item) => item.classList.remove('active'));
      tab.classList.add('active');
      activeTab = tab.dataset.tab;
      renderActiveTab();
    }));
  }

  function renderActiveTab() {
    if (activeTab === 'overview') renderOverview();
    if (activeTab === 'paper1') renderMocks('I');
    if (activeTab === 'paper2') renderMocks('II');
    if (activeTab === 'practice') renderPractice();
    if (activeTab === 'revision') renderRevision();
    if (activeTab === 'physical') renderPhysical();
    if (activeTab === 'cutoffs') renderCutoffs();
    if (activeTab === 'weak') renderWeak();
  }

  function patternTable(pattern) {
    return `<div class="cpo-table-wrap"><table class="cpo-pattern-table"><thead><tr><th>Subject</th><th>Questions</th><th>Marks</th><th>Section time</th></tr></thead><tbody>${pattern.sections.map((section) => `<tr><td>${section.name}</td><td>${section.questions}</td><td>${pattern === metadata.paperI ? section.questions : section.questions * 2}</td><td>${section.durationMin} minutes</td></tr>`).join('')}<tr><th>Total</th><th>${pattern.questions}</th><th>${pattern.marks}</th><th>${pattern.durationMin} minutes</th></tr></tbody></table></div>`;
  }

  function renderOverview() {
    App.qs('#cpo-content').innerHTML = `
      <div class="cpo-warning"><a href="${metadata.officialStatus.source}">SSC 2026 notice, sections 12 and 16</a>. The mock timer advances through sections in order. Minimum marks before NCC are 30% for UR, 25% for OBC/EWS and 20% for other categories. Final merit uses Paper II with applicable bonus and post preferences.</div>
      <div class="cpo-grid">
        <section class="cpo-panel"><h2>Paper-I — SSC 2026</h2>${patternTable(metadata.paperI)}<p>Correct <strong>+1</strong>, incorrect <strong>-0.25</strong>, unattempted <strong>0</strong>.</p></section>
        <section class="cpo-panel"><h2>Paper-II — SSC 2026</h2>${patternTable(metadata.paperII)}<p>Correct <strong>+2</strong>, incorrect <strong>-0.50</strong>, unattempted <strong>0</strong>.</p></section>
      </div>
      <section class="cpo-panel" style="margin-top:12px"><h2>Scope</h2><p>Delhi Police Sub-Inspector (Executive) and BSF, CRPF, CISF, ITBP and Sashastra Seema Bal Sub-Inspectors recruited through SSC CPO.</p><p><strong>Excluded:</strong> ${metadata.excluded.join(', ')}.</p></section>
      <section class="cpo-panel" style="margin-top:12px"><h2>Practice level</h2><p>The 20 sets share a pool of practice questions. Each set uses distinct prompts. Scores are not calibrated to predict exam performance.</p></section>`;
  }

  function renderMocks(type) {
    const mockPapers = papers.filter((paper) => paper.paperType === 'PRACTICE' && paper.paperSubject === `SSC CPO Paper-${type}`);
    App.qs('#cpo-content').innerHTML = `
      <div class="cpo-warning"><strong>Pattern notice:</strong> Practice only. Questions repeat across sets. Each section closes when its timer expires.</div>
      <div class="cpo-mock-grid">${mockPapers.map((paper) => `<button class="cpo-mock-card" data-paper="${paper.id}"><strong>${paper.title}</strong><span>${paper.questionCount} questions · ${paper.durationMin} minutes · ${paper.level || 'Practice'}</span><em>Start CBT →</em></button>`).join('')}</div>`;
    App.qsAll('.cpo-mock-card').forEach((card) => card.addEventListener('click', () => {
      window.location.href = `test.html?paper=${card.dataset.paper}&timed=1`;
    }));
  }

  function renderPractice() {
    App.qs('#cpo-content').innerHTML = `
      <section class="cpo-panel"><h2>Subject-Wise Practice</h2><div class="cpo-practice-grid">${practice.sections.map((section) => `<a class="cpo-practice-card" href="test.html?paper=ssc-cpo-subject-practice&timed=1&cpo-section=${encodeURIComponent(section.name)}"><strong>${section.questions.length}</strong><span>${section.name}</span></a>`).join('')}</div></section>`;
  }

  function renderRevision() {
    App.qs('#cpo-content').innerHTML = `
      <div class="cpo-grid">
        <section class="cpo-panel"><h2>Mathematics Revision</h2><p>Arithmetic, algebra, geometry, mensuration, trigonometry and data interpretation with formula tables and solved examples.</p></section>
        <section class="cpo-panel"><h2>English Revision</h2><p>Grammar traps, vocabulary, idioms, phrasal verbs, rearrangement, cloze tests and complete passages.</p></section>
        <section class="cpo-panel"><h2>Reasoning Revision</h2><p>Series, coding, blood relations, directions, ranking, syllogism, arrangements and visual reasoning.</p></section>
        <section class="cpo-panel"><h2>General Awareness Revision</h2><p>Polity, history, geography, economy, science, culture, defence and dated current affairs.</p></section>
      </div>
      <section class="cpo-panel" style="margin-top:12px"><h2>Official sources</h2><div class="cpo-source-list">${metadata.sources.map((source) => `<a href="${source}" target="_blank" rel="noopener noreferrer">${source}</a>`).join('')}</div></section>
      <section class="cpo-panel" style="margin-top:12px"><a class="btn btn-primary" href="revision.html?module=ssc-cpo-si-revision">Open SSC CPO Revision Notes</a></section>`;
  }

  function renderPhysical() {
    App.qs('#cpo-content').innerHTML = `
      <section class="cpo-panel"><h2>SSC 2026 physical standards</h2>
      <p>For SI Executive and GD, the general height standards are 170 cm for men and 157 cm for women. Male chest measurements are 80 cm unexpanded and 85 cm expanded. Category exceptions apply.</p>
      <p>Men run 100 m in 16 s and 1.6 km in 6 min 30 s. Women run 100 m in 18 s and 800 m in 4 min. See the revision notes for jumps, shot put and vision.</p>
      <a href="${metadata.officialStatus.source}">SSC standards and exceptions, sections 12.10–12.11</a></section>`;
  }

  async function renderCutoffs() {
    const content = App.qs('#cpo-content');
    content.textContent = 'Loading official references…';
    try {
      const db = await App.fetchJSON('data/exam-benchmarks.json');
      if (activeTab !== 'cutoffs') return;
      const { historicalPaperI: data, historicalFinal: final } = db.records.find(row => row.examinationId === 'ssc-cpo-dp-si');
      const table = record => `<div class="cpo-table-wrap"><table class="cpo-pattern-table"><thead><tr><th>List</th>${record.categories.map(c => `<th>${c}</th>`).join('')}</tr></thead>
        <tbody>${Object.entries(record.cutoffs).map(([list, scores]) => `<tr><th>${list}</th>${scores.map(score => `<td>${score == null ? '—' : score.toFixed(5)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
      content.innerHTML = `<section class="cpo-panel"><h2>2024 Paper I · PST/PET shortlist</h2>
        <p>Historical reference out of 200. The 2026 mock has a different scale and format. No direct comparison is available.</p>
        ${table(data)}
        <a href="${data.source}">SSC result dated 2 September 2024</a>
        <h2>2024 revised final selection</h2>
        <p>Last selected marks by post for the regular lists. A dash indicates no entry in the SSC table. Separate horizontal reservations are excluded.</p>
        ${table(final)}
        <a href="${final.source}">SSC revised result dated 26 November 2025</a>
        <h2>2026 tentative vacancies</h2><p>Delhi Police 317 · CAPF GD 1,320 · CISF Fire 234</p>
        <a href="${metadata.officialStatus.source}">SSC vacancy tables</a></section>`;
    } catch (error) {
      if (activeTab === 'cutoffs') App.showError(content, 'Could not load cutoffs', error.message);
    }
  }

  function renderWeak() {
    const weak = new Map();
    for (const [key, state] of Object.entries(App.loadStore())) {
      if (!key.startsWith('ssc-cpo-')) continue;
      for (const attempt of state.attempts || []) {
        for (const [topic, totals] of Object.entries(attempt.topicTotals || {})) {
          if (totals.wrong) weak.set(topic, (weak.get(topic) || 0) + totals.wrong);
        }
      }
    }
    const entries = [...weak].sort((a, b) => b[1] - a[1]);
    App.qs('#cpo-content').innerHTML = `
      <div class="cpo-grid"><section class="cpo-panel"><h2>Weak Topics</h2><p id="cpo-errors">No errors recorded yet.</p></section><section class="cpo-panel"><h2>Spaced Revision</h2><p>Use intervals of 1, 3, 7, 14 and 30 days. Do not mark a fact mastered after one correct answer.</p><a class="btn btn-primary" href="revision.html?module=ssc-cpo-si-revision">Open Revision Notes</a></section></div>`;
    if (entries.length) {
      App.qs('#cpo-errors').replaceChildren(...entries.map(([topic, count]) =>
        App.el('span', { style: { display: 'block' } }, `${topic} · ${count} incorrect`)));
    }
  }

  init();
})();
