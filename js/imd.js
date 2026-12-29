(() => {
  'use strict';
  const { App } = window;
  const main = document.querySelector('#im-content');
  const tabs = [...document.querySelectorAll('#im-nav a')];
  const notice = 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/JE_HINDI_15092026.pdf';
  const archive = 'https://ssc.nic.in/SSCFileServer/PortalManagement/UploadedFiles/';
  const oldNotice = archive + 'notice_IMD_30092022.pdf';
  const notes = 'revision.html?module=imd-scientific-assistant-revision';
  let papers, cycles, modules, weather, store;
  const card = (title, content, cls = '') => `<section class="im-card ${cls}"><h3>${title}</h3>${content}</section>`;
  const link = (url, text) => `<a href="${url}" target="_blank" rel="noopener noreferrer">${text}</a>`;
  const action = (url, text) => `<a class="im-link" href="${url}">${text} →</a>`;
  const title = (name, label, copy = '') => `<span class="im-kicker">${label}</span><h2>${name}</h2>${copy ? `<p class="im-detail">${copy}</p>` : ''}`;
  const table = (headers, rows) => `<div class="im-table" tabindex="0"><table><thead><tr>${headers.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(row => `<tr>${row.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  const grid = items => `<div class="im-grid">${items.join('')}</div>`;
  const select = track => papers.filter(p => p.imdTrack === track);
  const score = state => `${Number(state.score)}/${Number(state.totalMark)}`;
  function tests(track) {
    return grid(select(track).map(p => {
      const state = store[p.id];
      const done = state?.status === 'submitted';
      const button = done ? 'Review result' : state?.status === 'in_progress' ? 'Resume' : 'Start test';
      return card(p.title, `<p>${p.level} · ${p.questionCount} questions · ${p.durationMin} min</p>
        <p>+${p.correctMark} / −${p.negativeMark} · ${p.sourceLabel}</p>
        ${done ? `<strong>Last result ${score(state)}</strong><br>` : ''}
        ${action(`${done ? 'result' : 'test'}.html?paper=${p.id}`, button)}`);
    }));
  }

  function overview() {
    return title('Examination overview', 'SSC JE 2026 · Scientific Assistant in IMD', 'Choose one eligible technical stream for both stages. The CS & IT track uses Part D. Electronics & Telecommunication is Part E and Physics is Part F.')
      + card('Check your degree before applying', `<p><strong>B.Tech CSE needs confirmation.</strong> SSC lists Computer Science, but does not expressly list the degree title Computer Science and Engineering. Check the exact degree wording and seek written clarification from SSC or IMD before relying on equivalence.</p>
        <p>${link(notice, 'Read the SSC JE 2026 notice (Hindi)')} · Post 12 and sections 2, 7, 13, 14 and 18</p>`, 'im-note')
      + card('2026 scheme · two computer-based papers', table(['Stage', 'Questions', 'Marks', 'Scoring', 'Time'], [
        ['Paper I', '50 reasoning + 50 general awareness + 100 technical', 200, '+1 / −0.25', '120 min'],
        ['Paper II', '100 technical', 300, '+3 / −1', '120 min']
      ]) + `<p>Skipped responses score zero. Candidates eligible for compensatory time get 160 minutes per paper. These simulations use standard time.</p>
        <p>Both papers have minimum qualifying percentages of 30% for UR, 25% for OBC and EWS, and 20% for others. Actual shortlisting can require higher marks. Paper I determines the shortlist. Final allocation uses Paper II merit, preferences and eligibility, subject to document verification. SSC normalises marks for multiple shifts.</p>${action('#mocks', 'Choose a paper')}`)
      + card('Educational qualifications', `<p>A recognised bachelor’s degree in science with Physics as a subject, or a bachelor’s degree in Computer Science, Computer Applications, Electronics, Electronics and Communication Engineering, Electronics Telecommunication Engineering, Instrumentation, IT, Telecommunication Engineering or Communication Engineering.</p>
        <p>The 2026 IMD entry lists no separate Class XII subject condition. Final-year candidates must have a declared passing result by the applicable closing date, published as 22 September 2026. A pending result does not establish eligibility. Check later amendments on ${link('https://ssc.gov.in/', 'SSC')}.</p>`)
      + grid([card('Age on 1 August 2026', '<p>18–30 years, born 2 August 1996 through 1 August 2008 inclusive before relaxation. SC/ST +5 years, OBC +3, eligible PwBD +10/13/15 for UR/OBC/SC-ST. Ex-servicemen generally get 3 years after deducting eligible military service. Check post suitability and special cases in the notice.</p>'),
        card('Pay and recruitment', '<p>Group B · Pay Level 6. Basic pay ranges from ₹35,400 to ₹1,12,400 before allowances and deductions.</p><p>Recruitment depends on notified vacancies. No future date or annual cycle is assumed.</p><a href="#cutoffs">Historical vacancies and marks →</a>')])
      + card('2022 archive · different eligibility and format', `<p>${link(oldNotice, 'SSC’s standalone 2022 notice')} required a first-class three-year qualification after 10+2, with 60% or 6.75/10 CGPA. The routes included science with Physics, CS, IT, computer applications or the specified Electronics and Telecommunication diploma. Class XII science with Physics and Mathematics as core subjects was required. The qualification deadline was 18 October 2022.</p><p>One 120-minute CBT combined 25 questions each in reasoning, quantitative aptitude, English and general awareness with 100 in the chosen technical subject. Each correct answer earned 1 mark and a wrong answer cost 0.25. English and quantitative aptitude were separate sections in this cycle.</p>`);
  }

  function mocks() {
    return title('Full-length CBT mock tests', 'CS & IT · 2026 scheme', 'This two-stage rehearsal draws 300 items from the bank below. They count once in the 3,800-item inventory. Review is ongoing. All tests use the shared CBT timer and autosave responses.')
      + grid(['2026-i','2026-ii'].map(track => tests(track)))
      + card('Historical 2022 pattern · 10 full papers', '<p>2,000 questions across five standard, three advanced and two predicted sets. Each test has 25 reasoning, 25 maths, 25 English, 25 general awareness and 100 CS & IT items. Difficulty labels describe practice goals. They have not been calibrated against a complete official shift.</p><p>PYQ_PATTERN is original or adapted practice. PREDICTED is a challenge label and carries no forecast of a future examination.</p>')
      + tests('2022');
  }

  function pyq() {
    return title('Previous year papers', 'Source archive · 0 authenticated items', 'REAL_PYQ requires an identifiable shift, subject, original stem, options and a matching reliable key. No full shift met that standard in the material available for review.')
      + card('2022 · 14–16 December', `<p>The ${link(archive + 'Final_Answer_Key_IMD_2022_CBE_07032023.pdf','SSC final-key notice')} opened a limited candidate access window from 7 to 21 March 2023. That release notice contains no complete paper.</p><p>${link(oldNotice, 'Notice and syllabus')} · ${link('https://csestudy247.com/ssc-imd-scientific-assistant-2022-question-paper-pdf/', 'Third-party paper listings, unverified')} · <a href="#mocks">Historical format practice</a></p>`)
      + card('2017 · 22–25 November', `<p>${link('https://ssc.nic.in/SSCFileServer/sscold2websitepdf/english/notice_pdf/NoticeIMDExamination_2017_18.07.2017.pdf','SSC recruitment notice')} · ${link(cycles[1].sourceUrl,'IMD selection list')}</p><p>These establish the cycle and selection record. No authenticated shift and key pair was available here or for earlier cycles.</p>`);
  }

  function practice(key) {
    const [name, tracks, note] = {
      cs: ['Computer Science & IT technical tests', ['cs'], 'Mixes the published 2026 syllabus, the broader historical curriculum and supplementary topics. Software engineering and Windows basics are revision extensions.'],
      general: ['General aptitude practice', ['lr','qa','en','ga'], 'Reasoning and general awareness appear in 2026 Paper I. English and quantitative aptitude are historical sections.'],
      physics: ['Physics practice', ['ph'], 'Separate technical option · mechanics, fluids, thermodynamics, optics and electricity.'],
      electronics: ['Electronics & Telecommunication practice', ['ec'], 'Separate technical option · circuits, digital systems, signals and communication.']
    }[key];
    return title(name, 'Subject practice', note + ' Each drill uses a 30-minute practice timer for 50 questions.')
      + tracks.map(t => tests(t)).join('');
  }

  function meteorology() {
    return title('Meteorology knowledge centre', 'Supplementary study · 300 questions', 'Weather and IMD organisation are separate enrichment topics. They carry no special weight in the CS & IT mock papers.')
      + card('Atmosphere and vertical motion', `<svg viewBox="0 0 410 182" role="img" aria-label="From the ground up, troposphere cools, stratosphere warms, mesosphere cools, thermosphere warms. A lifted parcel expands and cools.">
          <rect width="410" height="182" rx="12" fill="#102a44"/>
          <g stroke="#406388"><path d="M14 47H396M14 88H396M14 129H396"/></g>
          <g font-size="13" fill="white"><text x="16" y="29">Thermosphere</text><text x="16" y="72">Mesosphere</text><text x="16" y="113">Stratosphere</text><text x="16" y="154">Troposphere</text>
          <text x="157" y="29">Warms ↑</text><text x="157" y="72">Cools ↑</text><text x="157" y="113">Warms ↑</text><text x="157" y="154">Cools ↑</text></g>
          <path d="M356 164L260 129L330 88L249 47L376 12" stroke="#83edda" stroke-width="3" fill="none"/>
          <text x="251" y="177" fill="#ffcc79" font-size="12">Temperature →</text></svg>
          <p>Idealised atmospheric temperature profile. Layer depths vary. Rising air expands as pressure falls and may cool to saturation.</p>`)
      + weather.map(([heading, body]) => card(heading, body)).join('')
      + card('Atmospheric science · four drills', '<p>Work through the physical concepts and observational calculations.</p>') + tests('met')
      + card('IMD organisation and instruments · two drills', '<p>Match sensors to their readings and practise calibration and sampling.</p>') + tests('org');
  }

  function revision() {
    const ids = ['cs-fundamentals','architecture','os','networks','dbms','programming','data-structures','algorithms','complexity','se','aptitude','reasoning','english','general-awareness','physics'];
    return title('Revision notes', 'Study library')
      + card('Scientific Assistant · quick revision', `<p>Review the syllabus by cycle, trace a program, practise calculations and compare weather instruments.</p>${action(notes,'Read the IMD revision guide')} <a href="#weather">Open meteorology centre</a>`)
      + card('Continue in the existing library', '<ul>' + ids.map(id => modules.find(m => m.id === id + '-revision')).filter(Boolean).map(m => `<li><a href="revision.html?module=${m.id}">${m.title}</a></li>`).join('') + '</ul>')
      + card('Practice by subject', '<p><a href="#cs">Computer Science</a> · <a href="#general">Aptitude</a> · <a href="#physics">Physics</a> · <a href="#electronics">Electronics</a></p>');
  }

  function cutoffs() {
    return title('Historical cutoffs & vacancies', 'Official results · last selected marks', 'These lists combine technical subjects. OH is the published orthopaedic disability subgroup within the category totals. It cannot represent all PwBD candidates. No separate ex-servicemen figure is available in these lists.')
      + cycles.map(c => card(`${c.year} · ${c.stage}`, `<p>${c.examDates} · ${c.vacancies ? c.vacancies + ' vacancies' : c.reserveSelections + ' reserve selections within existing vacancies'} · ${c.basis}</p>`
        + table(['Category', 'Marks / 200', c.vacancies ? 'Vacancies' : 'Selections'], Object.entries(c.cutoffs).map(([key, value]) => [key, value, c.categoryCounts[key]]))
        + `<p>${link(c.sourceUrl,'Official result PDF')}</p>`)).join('')
      + card('Limits of comparison', '<p>Raw mock scores and normalised SSC marks are different measures. Reserve selections are shown separately. The 2017 list has no EWS row. No verified 2011 cutoff, 2026 result or 2026 IMD-specific vacancy total has been added.</p>');
  }

  function performance() {
    const attempts = papers.flatMap(p => (store[p.id]?.attempts || []).map(a => ({p, a}))).sort((l,r) => Date.parse(r.a.date) - Date.parse(l.a.date));
    const topics = new Map();
    for (const {p,a} of attempts) {
      for (const [topic, t] of Object.entries(a.topicTotals || {})) {
        const key = p.paperSubject + ' · ' + topic;
        const value = topics.get(key) || {right:0, wrong:0, track:p.imdTrack};
        value.right += t.correct;
        value.wrong += t.wrong;
        topics.set(key, value);
      }
    }
    if (!attempts.length) return title('Detailed performance overview','Your history') + card('No completed IMD tests yet', `<p>Submit a paper to see section marks, topic accuracy and revision priorities.</p>${action('#mocks','Browse papers')}`);
    const rows = [...topics].sort((a,b) => b[1].wrong - a[1].wrong);
    return title('Detailed performance overview', `${attempts.length} completed attempts`)
      + card('Results by test', table(['Paper','Date','Marks','Accuracy','Topics'], attempts.map(({p,a}) => [
        `<a href="result.html?paper=${p.id}">${p.title}</a>`, new Date(a.date).toLocaleDateString('en-IN'), score(a), Number(a.accuracy)+'%', `<a href="performance-overview.html?examination=${encodeURIComponent(p.paperSubject)}">Details</a>`])))
      + card('Revision priorities', `<p>${rows[0]?.[1].wrong ? 'Start with ' + rows[0][0] + '. Review missed answers before the next drill.' : 'No incorrect responses recorded.'}</p>`
        + table(['Topic','Correct','Wrong','Accuracy'],rows.map(([name,t])=>[name,t.right,t.wrong, Math.round(100*t.right/(t.right+t.wrong))+'%']))
        + action(notes,'Review key concepts'))
      + card('All completed exams', `<a href="performance-overview.html">Detailed Performance Overview</a> · <a href="download-result.html">Download performance PDF</a> · <a href="#cutoffs">Historical cutoffs</a>`);
  }

  function render() {
    store = App.loadStore();
    const tab = tabs.find(t => t.hash === location.hash) || tabs[0];
    tabs.forEach(t => t.removeAttribute('aria-current'));
    tab.setAttribute('aria-current','page');
    const key = tab.hash.slice(1);
    const view = {overview,mocks,pyq,weather:meteorology,revision,cutoffs,performance}[key];
    main.innerHTML = view ? view() : practice(key);
    if (location.hash) {
      const nav = tab.parentElement;
      nav.scrollLeft = tab.offsetLeft - nav.offsetLeft - 12;
      main.focus({ preventScroll:true });
      nav.parentElement.scrollIntoView({block:'start'});
    }
  }

  async function init() {
    App.initTheme();
    App.applyBranding().catch(() => {});
    const toggle = document.querySelector('#theme-toggle');
    const icon = () => { toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙'; };
    toggle.onclick = () => { App.toggleTheme(); icon(); };
    icon();
    try {
      const [list, db, index, guide] = await Promise.all([App.loadPapersList(), App.fetchJSON('data/exam-benchmarks.json'),
        App.fetchJSON('data/revision/revision-index.json'), fetch('data/revision/imd-scientific-assistant-revision.md').then(r => r.text())]);
      papers = list.filter(p => p.imd);
      cycles = db.records.find(r => r.imd).cycles;
      modules = index.modules;
      // Weather sections share the revision guide. Only paragraphs, source links and tables are needed here.
      weather = guide.split('\n## ').slice(1).filter(s => s.startsWith('Weather · ')).map(section => {
        const [name, ...lines] = section.split('\n');
        const cells = lines.filter(line => line.startsWith('|')).map(line => line.slice(1,-1).split('|').map(s => s.trim()));
        const text = lines.filter(line => line && !line.startsWith('|')).map(line =>
          '<p>' + line.replace(/\[([^\]]+)\]\((https:\/\/[^)]+)\)/g, (_, label, url) => link(url,label)) + '</p>').join('');
        return [name.slice(10), text + (cells.length ? table(cells[0],cells.slice(2)) : '')];
      });
      render();
      window.addEventListener('hashchange',render);
      window.addEventListener('pageshow',e => { if(e.persisted) render(); });
    } catch (err) {
      App.showError(main, 'IMD section unavailable', err.message);
    } finally {
      App.finishStartup();
    }
  }
  init();
})();
