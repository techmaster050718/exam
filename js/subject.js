/** Subject page: paper cards and cross-paper section analytics. */
(function () {
  'use strict'; const { App } = window; const root = App.qs('#subject-root');
  document.addEventListener('DOMContentLoaded', init);
  async function init() {
    App.initTheme();
    App.initLanguageMode();
    const revisionLink = App.qs('#revision-link');
    revisionLink.addEventListener('click', (event) => {
      event.preventDefault();
      window.location.assign(revisionLink.href);
    });
    const toggle = App.qs('#theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => {
      toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
    });
    App.showLoading(root, 'Loading subject…');
    try {
      const [site, papers, raw] = await Promise.all([App.applyBranding(), App.loadPapersList(), App.loadSubjects()]);
      const subjects = App.normaliseSubjects(raw, papers);
      const subject = subjects.find((s) => s.id === App.getParam('subject'));
      if (!subject) throw new Error('This subject does not exist.');
      document.title = `${subject.title} – ${site.name}`;
      const subjectPapers = papers.filter((p) => App.subjectIdFor(p, subjects) === subject.id);
      await render(subject, subjectPapers);
      if (subject.id === 'geography') root.prepend(App.el('p', {}, App.el('a', { className: 'btn btn-outline', href: 'geography.html' }, '🌍 Geography Command Center')));
      if (subject.id === 'general-awareness') {
        const caBar = App.el('div', {
          className: 'section-box glass',
          style: { marginBottom: '1.25rem', display: 'flex', flexWrap: 'wrap', alignItems: 'center', justifyContent: 'space-between', gap: '12px' }
        },
          App.el('div', {},
            App.el('strong', { style: { display: 'block', fontSize: '1.05rem' } }, '📰 Current Affairs 2026 Practice Hub (528 MCQs + 30 Verified)'),
            App.el('span', { className: 'text-muted', style: { fontSize: '0.9rem' } }, 'Instant Practice · Topic-Wise (22) · Month-Wise · Year-Wise · Mixed Challenges (10/25/50/100) · Custom Test · Weak Topics & Mistake Notebook')
          ),
          App.el('div', { style: { display: 'flex', gap: '8px', flexWrap: 'wrap' } },
            App.el('a', { className: 'btn btn-primary', href: 'current-affairs.html' }, 'Open Practice Hub →'),
            App.el('a', { className: 'btn btn-outline', href: 'revision.html?module=current-affairs-2026-master-revision' }, '📖 Revision Notes')
          )
        );
        root.prepend(caBar);
      }
      if (subject.id === 'ssb-oir') await renderOirPracticeFilters(subjectPapers);
      if (subject.id === 'ibps-so-it') await renderMainsITQuestionFilters(subjectPapers);
      if (['up-police-si', 'rrb-alp'].includes(subject.id)) await renderQuestionBankSearch(subject, subjectPapers);
      if (subject.id === 'full-forms') await renderFullFormsFilters(subject, subjectPapers);
      if (subject.id === 'economics-india-world-trade') await renderEconomicsFilters(subject, subjectPapers);
      if (subject.id === 'geometry') await renderGeometryFilters(subject, subjectPapers);
      if (subject.id === 'master-aptitude-reasoning-science') await renderMasterPracticeFilters(subjectPapers);
      if (subject.id === 'indian-coast-guard-cgcat') await renderCgcatPracticeFilters(subjectPapers);
      if (subject.id === 'computer-science-basic') await renderComputerScienceBasic(subject, subjectPapers);
      if (subject.id === 'upsc-cse') await renderUpscCse(subject, subjectPapers);
    } catch (err) { App.showError(root, 'Could not load subject', err.message); }
    App.finishStartup();
  }
  async function render(subject, papers) { root.innerHTML = ''; root.append(App.el('nav', { className: 'breadcrumb', 'aria-label': 'Breadcrumb' }, App.el('a', { href: 'index.html' }, 'Home'), App.el('span', {}, '›'), App.el('span', {}, subject.title)), App.el('section', { className: 'subject-hero' }, App.el('span', { className: 'subject-icon' }, subject.icon || '📚'), App.el('div', {}, App.el('h1', {}, subject.title), App.el('p', {}, subject.description || 'Practice papers')))); const practicePapers = papers.filter((paper) => paper.contentMode !== 'EXTERNAL_SOURCE' && paper.file); const stats = getStats(practicePapers); root.appendChild(summary([[`${stats.completed}/${practicePapers.length}`, 'Papers completed'], [stats.avg === null ? '—' : `${stats.avg}%`, 'Average score'], [stats.best === null ? '—' : `${stats.best}%`, 'Best score']])); if (subject.id === 'cds') root.appendChild(renderCdsAnalysis(papers)); if (stats.completed) root.appendChild(await weakTopics(practicePapers));   root.appendChild(App.el('div', { className: 'section-header' }, App.el('h2', { className: 'section-title' }, 'Interactive practice papers and PYQ sources'))); if (['cds', 'capf-ac'].includes(subject.id)) root.appendChild(renderCdsFilters(papers)); const grid = App.el('div', { className: 'papers-grid', id: 'cds-papers-grid' }); papers.forEach((p) => grid.appendChild(paperCard(p))); if (!papers.length) grid.appendChild(App.el('p', { className: 'text-muted' }, 'Coming soon.')); root.appendChild(grid); }

  async function renderUpscCse(subject, papers) {
    const modes = [
      ['Prelims GS I', 'upsc-cse-prelims-gs-100', '100 AI-generated UPSC-level questions across history, polity, economy, geography, environment and science'],
      ['CSAT Paper II', 'upsc-cse-csat-80', '80 quantitative, logical, reading-comprehension and data-interpretation questions'],
      ['Mains GS I–IV', 'upsc-cse-mains-practice', 'Descriptive questions with marks, word limits and answer frameworks'],
      ['Essay Practice', 'upsc-cse-essay-practice', 'Contemporary essay topics with dimensions, examples and conclusion frameworks'],
      ['Ethics Case Studies', 'upsc-cse-ethics-cases', 'Administrative dilemmas with stakeholders, options and ethical principles'],
      ['Revision Notes', 'revision', 'UPSC-focused concepts, constitutional articles, reports, indices and revision maps']
    ];
    const grid = App.el('div', { className: 'papers-grid upsc-cse-grid' });
    modes.forEach(([title, paperId, description]) => {
      const actions = [];
      if (paperId === 'revision') {
        actions.push(App.el('a', { className: 'btn btn-primary', href: 'revision.html?module=upsc-cse-foundations-revision' }, 'Open Revision Notes'));
      } else {
        const paper = papers.find((item) => item.id === paperId);
        if (paper) actions.push(App.el('a', { className: 'btn btn-primary', href: `test.html?paper=${encodeURIComponent(paperId)}&upsc-mode=1` }, 'Start Practice'));
      }
      const card = App.el('article', { className: 'glass paper-card upsc-cse-card' },
        App.el('h3', {}, title),
        App.el('p', { className: 'text-muted' }, description),
        App.el('div', { className: 'paper-actions' }, ...actions)
      );
      grid.appendChild(card);
    });
    const officialPyqs = App.el('section', { className: 'glass upsc-pyq-section', 'aria-labelledby': 'upsc-pyq-title' },
      App.el('h2', { id: 'upsc-pyq-title', className: 'section-title' }, 'Verified UPSC PYQ Sources'),
      App.el('p', { className: 'text-muted' }, 'Actual CSE question papers remain clearly separated from AI-generated practice. The first batch links official UPSC sources rather than fabricating an original PYQ bank.'),
      App.el('div', { className: 'paper-actions' },
        App.el('a', { className: 'btn btn-secondary', href: 'https://upsc.gov.in/examinations/previous-question-papers', target: '_blank', rel: 'noopener' }, 'Official Previous Question Papers'),
        App.el('a', { className: 'btn btn-outline', href: 'https://upsc.gov.in/examinations/Civil%20Services%20(Preliminary)', target: '_blank', rel: 'noopener' }, 'Civil Services Preliminary'),
        App.el('a', { className: 'btn btn-outline', href: 'https://upsc.gov.in/examinations/Civil%20Services%20(Mains)', target: '_blank', rel: 'noopener' }, 'Civil Services Mains')
      )
    );
    const browser = App.el('section', { className: 'glass upsc-cse-browser', 'aria-labelledby': 'upsc-cse-title' },
      App.el('h2', { id: 'upsc-cse-title', className: 'section-title' }, 'UPSC CSE — Civil Services Examination'),
      App.el('p', { className: 'text-muted' }, 'Separate Prelims, CSAT, Mains, Essay and Ethics modes. Practice content is explicitly labelled AI_GENERATED or PYQ_PATTERN; no question is claimed as an authentic PYQ unless its original source is verified.'),
      grid,
      officialPyqs
    );
    const heading = root.querySelector('.section-header');
    root.insertBefore(browser, heading || null);
  }

  async function renderComputerScienceBasic(subject, papers) {
    const subjects = [
      ['Operating Systems', 'Processes, scheduling, synchronization, memory, filesystems', 'os-revision'],
      ['Computer Networks', 'OSI, TCP/IP, routing, switching, security and devices', 'networks-revision'],
      ['Database Management', 'SQL, normalization, transactions, indexing and recovery', 'dbms-revision'],
      ['Data Structures', 'Arrays, trees, graphs, hashing and advanced structures', 'data-structures-revision'],
      ['Algorithms', 'Analysis, sorting, greedy, dynamic programming and graphs', 'algorithms-revision'],
      ['Computer Architecture', 'CPU, pipeline, cache, memory hierarchy and ISA', 'architecture-revision'],
      ['Digital Logic', 'Boolean algebra, K-maps, adders and sequential circuits', 'architecture-revision'],
      ['Theory of Computation', 'Automata, grammars, decidability and complexity', 'complexity-revision'],
      ['Compiler Design', 'Lexing, parsing, intermediate code and optimization', 'programming-revision'],
      ['Software Engineering', 'SDLC, UML, testing, Git and quality', 'software-engineering-revision'],
      ['System Design', 'Scalability, availability, databases, queues and architecture', 'advanced-system-design-revision'],
      ['Computer Hardware', 'Components, boot process, troubleshooting and diagnostics', 'cs-fundamentals-revision'],
      ['Programming Fundamentals', 'Variables, functions, pointers, files and outputs', 'programming-revision'],
      ['Discrete Mathematics', 'Logic, sets, relations, graphs and combinatorics', 'complexity-revision'],
      ['Java', 'JVM, classes, collections, streams and exceptions', 'java-revision'],
      ['Python', 'Syntax, OOP, asyncio, generators and backend', 'python-backend-revision'],
      ['Object-Oriented Programming', 'Pillars, SOLID, inheritance, polymorphism and patterns', 'oop-revision'],
      ['DevOps', 'Linux, Git, Docker, Kubernetes, CI/CD and IaC', 'devops-revision']
    ];
    const grid = App.el('div', { className: 'papers-grid cs-basic-grid' });
    subjects.forEach(([title, description, module]) => {
      const card = App.el('article', { className: 'glass paper-card cs-basic-card' },
        App.el('h3', {}, title),
        App.el('p', { className: 'text-muted' }, description),
        App.el('div', { className: 'paper-actions' },
          App.el('a', { className: 'btn btn-primary', href: `revision.html?module=${encodeURIComponent(module)}` }, 'Revision Notes'),
          App.el('a', { className: 'btn btn-outline', href: `test.html?paper=${encodeURIComponent(papers[0]?.id || 'cs-basic-foundations-100')}&topic=${encodeURIComponent(title)}` }, 'Practice')
        )
      );
      grid.appendChild(card);
    });
    const browser = App.el('section', { className: 'glass cs-basic-browser', 'aria-labelledby': 'cs-basic-title' },
      App.el('h2', { id: 'cs-basic-title', className: 'section-title' }, 'COMPUTER SCIENCE BASIC — Subject Dashboard'),
      App.el('p', { className: 'text-muted' }, 'B.Tech CSE, GATE CS, programming, technical interview and DevOps foundation modules. Revision modules marked separately are pending in this batch.'),
      grid
    );
    const heading = root.querySelector('.section-header');
    root.insertBefore(browser, heading || null);
  }

  async function renderCgcatPracticeFilters(papers) {
    const paper = papers.find((item) => item.id === 'cgcat-topic-bank');
    if (!paper) return;
    const data = await App.loadPaper(paper.file);
    const indexed = App.flattenQuestions(data);
    const section = App.el('select', { 'aria-label': 'Choose CGCAT section' }, new Option('All sections', 'all'));
    [...new Set(indexed.map(({ sectionName }) => sectionName).filter(Boolean))].forEach((name) => section.add(new Option(name, name)));
    const topic = App.el('select', { 'aria-label': 'Choose CGCAT topic' }, new Option('All topics', 'all'));
    const subtopic = App.el('select', { 'aria-label': 'Choose CGCAT subtopic' }, new Option('All subtopics', 'all'));
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const untimed = App.el('a', { className: 'btn btn-primary' }, 'Start topic practice');
    const timed = App.el('a', { className: 'btn btn-secondary' }, 'Start timed topic test');

    const refreshStatus = () => {
      const sectionName = section.value === 'all' ? null : section.value;
      const sectionMatches = indexed.filter((q) => !sectionName || q.sectionName === sectionName);
      const topicName = topic.value === 'all' ? null : topic.value;
      const topicMatches = sectionMatches.filter((q) => !topicName || q.topic === topicName);
      const subtopicName = subtopic.value === 'all' ? null : subtopic.value;
      const matches = topicMatches.filter((q) => !subtopicName || q.subtopic === subtopicName);
      status.textContent = `${matches.length} unique practice questions selected.`;
      const params = new URLSearchParams({ paper: paper.id });
      if (sectionName) params.set('cgcat-section', sectionName);
      if (topicName) params.set('cgcat-topic', topicName);
      if (subtopicName) params.set('cgcat-subtopic', subtopicName);
      untimed.href = `test.html?${params.toString()}`;
      timed.href = `test.html?${params.toString()}&timed=1`;
    };
    section.addEventListener('change', () => {
      const sectionName = section.value === 'all' ? null : section.value;
      const sectionMatches = indexed.filter((q) => !sectionName || q.sectionName === sectionName);
      topic.replaceChildren(new Option('All topics', 'all'));
      [...new Set(sectionMatches.map((q) => q.topic).filter(Boolean))].sort().forEach((name) => topic.add(new Option(name, name)));
      subtopic.replaceChildren(new Option('All subtopics', 'all'));
      refreshStatus();
    });
    topic.addEventListener('change', () => {
      const sectionName = section.value === 'all' ? null : section.value;
      const sectionMatches = indexed.filter((q) => !sectionName || q.sectionName === sectionName);
      const topicName = topic.value === 'all' ? null : topic.value;
      const topicMatches = sectionMatches.filter((q) => !topicName || q.topic === topicName);
      subtopic.replaceChildren(new Option('All subtopics', 'all'));
      [...new Set(topicMatches.map((q) => q.subtopic).filter(Boolean))].sort().forEach((name) => subtopic.add(new Option(name, name)));
      refreshStatus();
    });
    subtopic.addEventListener('change', refreshStatus);
    [...new Set(indexed.map((q) => q.topic).filter(Boolean))].sort().forEach((name) => topic.add(new Option(name, name)));
    [...new Set(indexed.map((q) => q.subtopic).filter(Boolean))].sort().forEach((name) => subtopic.add(new Option(name, name)));
    refreshStatus();
    const browser = App.el('section', { className: 'glass full-forms-browser', 'aria-labelledby': 'cgcat-topic-title' },
      App.el('h2', { id: 'cgcat-topic-title', className: 'section-title' }, 'CGCAT — Topic-wise Practice'),
      App.el('p', { className: 'text-muted' }, 'Select a section, topic or subtopic. Topic tests use the CGCAT +4/−1/0 scoring convention and offer an optional timer.'),
      App.el('div', { className: 'full-forms-filters' }, section, topic, subtopic),
      status,
      App.el('div', { className: 'oir-practice-actions' }, untimed, timed)
    );
    const heading = root.querySelector('.section-header');
    root.insertBefore(browser, heading || null);
  }

  async function renderOirPracticeFilters(papers) {
    const paper = papers.find((item) => item.id === 'ssb-oir-practice-100');
    if (!paper) return;
    const data = await App.loadPaper(paper.file);
    const indexedQuestions = App.flattenQuestions(data);
    const section = App.el('select', { 'aria-label': 'Choose OIR practice section' },
      new Option('All questions · 100', 'all'),
      new Option('Verbal Reasoning · 50', '0'),
      new Option('Non-Verbal Reasoning · 50', '1')
    );
    const topic = App.el('select', { 'aria-label': 'Choose OIR practice topic' });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const untimed = App.el('a', { className: 'btn btn-primary' }, 'Start selected practice · untimed');
    const timed = App.el('a', { className: 'btn btn-secondary' }, 'Start selected practice · timed (60 min)');
    const controls = App.el('div', { className: 'oir-practice-controls' }, section, topic);
    const actions = App.el('div', { className: 'oir-practice-actions' }, untimed, timed);

    function updateTopicOptions() {
      topic.replaceChildren(new Option('All topics', 'all'));
      const selectedSection = section.value === 'all' ? null : Number(section.value);
      const topics = [...new Set(indexedQuestions
        .filter(({ sectionIndex }) => selectedSection === null || sectionIndex === selectedSection)
        .map((question) => question.topic)
        .filter(Boolean))];
      topics.forEach((name) => topic.add(new Option(name, name)));
    }

    function updatePracticeLinks() {
      const selectedSection = section.value === 'all' ? null : Number(section.value);
      const selectedTopic = topic.value === 'all' ? null : topic.value;
      const matches = indexedQuestions.filter(({ sectionIndex, topic: questionTopic }) =>
        (selectedSection === null || sectionIndex === selectedSection) &&
        (selectedTopic === null || questionTopic === selectedTopic)
      );
      status.textContent = `${matches.length} question${matches.length === 1 ? '' : 's'} selected. Answers, explanations, incorrect-question review, and score tracking are available after submission.`;
      const query = new URLSearchParams({ paper: paper.id });
      if (selectedSection !== null) query.set('oir-section', String(selectedSection));
      if (selectedTopic) query.set('oir-topic', selectedTopic);
      untimed.href = `test.html?${query.toString()}`;
      query.set('timed', '1');
      timed.href = `test.html?${query.toString()}`;
    }

    section.addEventListener('change', () => {
      updateTopicOptions();
      updatePracticeLinks();
    });
    topic.addEventListener('change', updatePracticeLinks);
    updateTopicOptions();
    updatePracticeLinks();

    const browser = App.el('section', {
      className: 'glass oir-practice-browser',
      'aria-labelledby': 'ssb-oir-practice-title',
    },
      App.el('h2', { id: 'ssb-oir-practice-title', className: 'section-title' }, 'SSB OIR PRACTICE — 100 QUESTIONS'),
      App.el('p', { className: 'text-muted' }, 'Original SSB OIR-style practice questions, not official previous-year questions. Choose all 100 questions, Verbal or Non-Verbal Reasoning, or an individual topic. Timed mode is optional; normal practice leaves the examination timer unchanged.'),
      controls,
      status,
      actions
    );
    const heading = root.querySelector('.section-header');
    root.insertBefore(browser, heading || null);
  }

  async function renderMasterPracticeFilters(papers) {
    const paper = papers.find((item) => item.id === 'master-aptitude-reasoning-science');
    if (!paper) return;
    const data = await App.loadPaper(paper.file);
    const indexedQuestions = App.flattenQuestions(data);
    const categories = [...new Set(indexedQuestions.map(({ category, sectionName }) => category || sectionName).filter(Boolean))];
    const topics = [...new Set(indexedQuestions.map(({ topic }) => topic).filter(Boolean))].sort();
    const difficulties = [...new Set(indexedQuestions.map(({ difficulty }) => difficulty).filter(Boolean))];
    const exams = [...new Set(indexedQuestions.flatMap(({ examTags }) => Array.isArray(examTags) ? examTags : []))].sort();
    const formats = [...new Set(indexedQuestions.map(({ questionType, formatTag }) => questionType || formatTag).filter(Boolean))].sort();

    const category = App.el('select', { 'aria-label': 'Filter by category' }, new Option('Category: All', 'all'));
    categories.forEach((value) => category.add(new Option(value, value)));
    const topic = App.el('select', { 'aria-label': 'Filter by topic' }, new Option('Topic: All', 'all'));
    topics.forEach((value) => topic.add(new Option(value, value)));
    const difficulty = App.el('select', { 'aria-label': 'Filter by difficulty' }, new Option('Difficulty: All', 'all'));
    difficulties.forEach((value) => difficulty.add(new Option(value, value)));
    const exam = App.el('select', { 'aria-label': 'Filter by examination' }, new Option('Exam: All', 'all'));
    exams.forEach((value) => exam.add(new Option(value, value)));
    const format = App.el('select', { 'aria-label': 'Filter by question format' }, new Option('Format: All', 'all'));
    formats.forEach((value) => format.add(new Option(value, value)));
    const search = App.el('input', { type: 'search', placeholder: 'Search master question bank', 'aria-label': 'Search master question bank' });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const action = App.el('a', { className: 'btn btn-primary' }, 'Start selected practice');
    const actionTimed = App.el('a', { className: 'btn btn-secondary' }, 'Start selected timed practice');
    const controls = App.el('div', { className: 'full-forms-filters' }, category, topic, difficulty, exam, format, search);
    const actions = App.el('div', { className: 'oir-practice-actions' }, action, actionTimed);

    const matchesFor = () => indexedQuestions.filter(({ category: questionCategory, sectionName, topic: questionTopic, difficulty: questionDifficulty, examTags, questionType, formatTag }) =>
      (category.value === 'all' || (questionCategory || sectionName) === category.value) &&
      (topic.value === 'all' || questionTopic === topic.value) &&
      (difficulty.value === 'all' || questionDifficulty === difficulty.value) &&
      (exam.value === 'all' || (Array.isArray(examTags) && examTags.includes(exam.value))) &&
      (format.value === 'all' || (questionType || formatTag) === format.value)
    );

    const update = () => {
      const query = search.value.trim().toLocaleLowerCase();
      const matches = matchesFor().filter((question) => !query || App.getQuestionSearchText(question, paper).includes(query));
      status.textContent = `${matches.length} question${matches.length === 1 ? '' : 's'} selected.`;
      const params = new URLSearchParams({ paper: paper.id });
      if (category.value !== 'all') params.set('master-category', category.value);
      if (topic.value !== 'all') params.set('master-topic', topic.value);
      if (difficulty.value !== 'all') params.set('master-difficulty', difficulty.value);
      if (exam.value !== 'all') params.set('master-exam', exam.value);
      if (format.value !== 'all') params.set('master-format', format.value);
      action.href = `test.html?${params.toString()}`;
      actionTimed.href = `test.html?${params.toString()}&timed=1`;
      action.toggleAttribute('aria-disabled', matches.length === 0);
      actionTimed.toggleAttribute('aria-disabled', matches.length === 0);
    };
    controls.addEventListener('change', update);
    search.addEventListener('input', update);
    const browser = App.el('section', { className: 'glass full-forms-browser', 'aria-labelledby': 'master-practice-title' },
      App.el('h2', { id: 'master-practice-title', className: 'section-title' }, 'MASTER PRACTICE — Browse by Category and Topic'),
      App.el('p', { className: 'text-muted' }, '1,200 Quantitative Aptitude · 1,000 Logical Reasoning · 600 NCERT & competitive Physics questions. Every set uses original syllabus-based practice and the 20% Easy / 40% Moderate / 40% Hard distribution.'),
      controls,
      status,
      actions
    );
    const heading = root.querySelector('.section-header');
    root.insertBefore(browser, heading || null);
    update();
  }

  async function renderGeometryFilters(subject, papers) {
    const indexedQuestions = (await Promise.all(papers.map(async (paper) => {
      const data = await App.loadPaper(paper.file);
      return App.flattenQuestions(data).map((question) => ({ paper, question }));
    }))).flat();
    const topicFilters = [
      { label: 'Basic Geometry', topics: ['Basic Geometrical Foundations'] },
      { label: 'Lines and Angles', topics: ['Parallel Lines and Transversals'] },
      { label: 'Triangles', topics: ['Triangles'] },
      { label: 'Quadrilaterals', topics: ['Quadrilaterals'] },
      { label: 'Polygons', topics: ['Polygons'] },
      { label: 'Circles', topics: ['Circles'] },
      { label: 'Coordinate Geometry', topics: ['Coordinate Geometry'] },
      { label: '2D Mensuration', topics: ['2D Mensuration'] },
      { label: '3D Mensuration', topics: ['3D Mensuration'] },
      { label: 'Advanced Mixed Mensuration', topics: ['Advanced Mixed Mensuration'] },
      { label: 'Mixed Advanced Geometry', topics: ['Mixed Advanced Geometry'] },
    ];
    const difficulties = [...new Set(indexedQuestions.map(({ question }) => question.difficulty).filter(Boolean))].sort();
    const controls = App.el('div', { className: 'full-forms-filters' });
    const topic = App.el('select', { 'aria-label': 'Filter by geometry topic' }, new Option('Topic: All', 'all'));
    topicFilters.forEach(({ label, topics }) => topic.add(new Option(label, topics.join('|'))));
    const difficulty = App.el('select', { 'aria-label': 'Filter by geometry difficulty' }, new Option('Difficulty: All', 'all'));
    difficulties.forEach((value) => difficulty.add(new Option(value, value)));
    const exam = App.el('select', { 'aria-label': 'Filter by exam relevance' }, new Option('Exam: All', 'all'));
    ['CDS', 'CAPF AC', 'CDS + CAPF AC'].forEach((value) => exam.add(new Option(value, value)));
    const search = App.el('input', {
      type: 'search',
      placeholder: 'Search geometry question or concept',
      'aria-label': 'Search geometry question or concept',
    });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const results = App.el('div', { className: 'bank-search-results' });
    controls.append(topic, difficulty, exam, search);
    const filter = () => {
      results.innerHTML = '';
      const query = search.value.trim().toLocaleLowerCase();
      const matches = indexedQuestions.filter(({ question }) =>
        (topic.value === 'all' || topic.value.split('|').includes(question.topic)) &&
        (difficulty.value === 'all' || question.difficulty === difficulty.value) &&
        (exam.value === 'all' || (Array.isArray(question.examTags) && question.examTags.includes(exam.value))) &&
        (!query || App.getQuestionSearchText(question, {}).includes(query))
      );
      status.textContent = matches.length
        ? `Showing ${Math.min(matches.length, 50)} of ${matches.length} matching Geometry questions.`
        : 'No Geometry questions match the selected filters.';
      matches.slice(0, 50).forEach(({ paper, question }) => {
        const card = App.el('article', { className: 'bank-search-result' },
          App.el('div', { className: 'bank-search-metadata' }, `${question.topic} · ${question.subtopic} · ${question.difficulty}`),
          App.el('div', { className: 'bank-search-question' }, App.renderBilingualText(question.q)),
          App.el('a', {
            className: 'btn btn-primary btn-sm',
            href: `test.html?paper=${encodeURIComponent(paper.id)}&question=${question.globalIndex}`,
          }, 'Open question')
        );
        results.appendChild(card);
      });
    };
    controls.addEventListener('change', filter);
    search.addEventListener('input', filter);
    const section = App.el('section', {
      className: 'glass full-forms-browser',
      'aria-labelledby': 'geometry-browser-title',
    },
      App.el('h2', { id: 'geometry-browser-title', className: 'section-title' }, 'Browse Geometry'),
      controls,
      status,
      results
    );
    const paperHeader = root.querySelector('.section-header');
    root.insertBefore(section, paperHeader || null);
    filter();
  }

  async function renderEconomicsFilters(subject, papers) {
    const indexedQuestions = (await Promise.all(papers.map(async (paper) => {
      const data = await App.loadPaper(paper.file);
      return App.flattenQuestions(data).map((question) => ({ paper, question }));
    }))).flat();
    const topics = [...new Set(indexedQuestions.map(({ question }) => question.topic).filter(Boolean))].sort();
    const difficulties = [...new Set(indexedQuestions.map(({ question }) => question.difficulty).filter(Boolean))].sort();
    const controls = App.el('div', { className: 'full-forms-filters' });
    const topic = App.el('select', { 'aria-label': 'Filter by economics topic' }, new Option('Topic: All', 'all'));
    topics.forEach((value) => topic.add(new Option(value, value)));
    const difficulty = App.el('select', { 'aria-label': 'Filter by difficulty' }, new Option('Difficulty: All', 'all'));
    difficulties.forEach((value) => difficulty.add(new Option(value, value)));
    const search = App.el('input', {
      type: 'search',
      placeholder: 'Search economics question or concept',
      'aria-label': 'Search economics question or concept',
    });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const results = App.el('div', { className: 'bank-search-results' });
    controls.append(topic, difficulty, search);
    const filter = () => {
      results.innerHTML = '';
      const query = search.value.trim().toLocaleLowerCase();
      const matches = indexedQuestions.filter(({ question }) =>
        (topic.value === 'all' || question.topic === topic.value) &&
        (difficulty.value === 'all' || question.difficulty === difficulty.value) &&
        (!query || App.getQuestionSearchText(question, {}).includes(query))
      );
      status.textContent = matches.length
        ? `Showing ${Math.min(matches.length, 50)} of ${matches.length} matching economics questions.`
        : 'No economics questions match the selected filters.';
      matches.slice(0, 50).forEach(({ paper, question }) => {
        const card = App.el('article', { className: 'bank-search-result' },
          App.el('div', { className: 'bank-search-metadata' }, `${question.topic} · ${question.subtopic} · ${question.difficulty}`),
          App.el('div', { className: 'bank-search-question' }, App.renderBilingualText(question.q)),
          App.el('a', {
            className: 'btn btn-primary btn-sm',
            href: `test.html?paper=${encodeURIComponent(paper.id)}&question=${question.globalIndex}`,
          }, 'Open question')
        );
        results.appendChild(card);
      });
    };
    controls.addEventListener('change', filter);
    search.addEventListener('input', filter);
    const section = App.el('section', { className: 'glass full-forms-browser', 'aria-labelledby': 'economics-browser-title' },
      App.el('h2', { id: 'economics-browser-title', className: 'section-title' }, 'Browse Economics'),
      controls,
      status,
      results
    );
    const paperHeader = root.querySelector('.section-header');
    root.insertBefore(section, paperHeader || null);
    filter();
  }

  async function renderFullFormsFilters(subject, papers) {
    const indexedQuestions = (await Promise.all(papers.map(async (paper) => {
      const data = await App.loadPaper(paper.file);
      return App.flattenQuestions(data).map((question) => ({ paper, question }));
    }))).flat();

    const sectors = [...new Set(indexedQuestions.map(({ question }) => question.sector).filter(Boolean))].sort();
    const difficulties = [...new Set(indexedQuestions.map(({ question }) => question.difficulty).filter(Boolean))].sort();
    const controls = App.el('div', { className: 'full-forms-filters' });
    const sector = App.el('select', { 'aria-label': 'Filter by sector' }, new Option('Sector: All', 'all'));
    sectors.forEach((value) => sector.add(new Option(value, value)));
    const difficulty = App.el('select', { 'aria-label': 'Filter by difficulty' }, new Option('Difficulty: All', 'all'));
    difficulties.forEach((value) => difficulty.add(new Option(value, value)));
    const search = App.el('input', {
      id: 'full-forms-search',
      type: 'search',
      placeholder: 'Search abbreviation or full form',
      autocomplete: 'off',
      'aria-label': 'Search FULL FORMS abbreviation or full form',
    });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' });
    const results = App.el('div', { className: 'bank-search-results' });
    controls.append(sector, difficulty, search);

    const filter = () => {
      const query = search.value.trim().toLocaleLowerCase();
      results.innerHTML = '';
      const matches = indexedQuestions.filter(({ question }) =>
        (sector.value === 'all' || question.sector === sector.value) &&
        (difficulty.value === 'all' || question.difficulty === difficulty.value) &&
        (!query || App.getQuestionSearchText(question, {}).includes(query))
      );
      status.textContent = matches.length
        ? `Showing ${Math.min(matches.length, 50)} of ${matches.length} matching full-form questions.`
        : 'No full-form questions match the selected filters.';
      matches.slice(0, 50).forEach(({ paper, question }) => {
        const card = App.el('article', { className: 'bank-search-result' });
        card.append(
          App.el('div', { className: 'bank-search-metadata' },
            `${question.sector} · ${question.subsector} · ${question.difficulty}`
          ),
          App.el('div', { className: 'bank-search-question' }, App.renderBilingualText(question.q)),
          App.el('div', { className: 'bank-search-options' },
            ...question.options.map((option, index) => App.el(
              'div',
              { className: `bank-search-option${index === question.answer ? ' correct' : ''}` },
              `${String.fromCharCode(65 + index)}. `,
              App.renderBilingualText(option)
            ))
          ),
          App.el('a', {
            className: 'btn btn-primary btn-sm',
            href: `test.html?paper=${encodeURIComponent(paper.id)}&question=${question.globalIndex}`,
          }, 'Open question')
        );
        results.appendChild(card);
      });
    };
    controls.addEventListener('change', filter);
    search.addEventListener('input', filter);

    const searchSection = App.el('section', {
      className: 'glass full-forms-browser',
      'aria-labelledby': 'full-forms-browser-title',
    },
      App.el('h2', { id: 'full-forms-browser-title', className: 'section-title' }, 'Browse FULL FORMS'),
      controls,
      status,
      results
    );
    const paperHeader = root.querySelector('.section-header');
    root.insertBefore(searchSection, paperHeader || null);
    filter();
  }

  async function renderMainsITQuestionFilters(papers) {
    const groups = [
      {
        paperType: 'WEBSITE_COPIED_MODEL_PAPER',
        id: 'it-mains-website-model-bank',
        title: 'Browse Mains IT Officer Website-Copied Model Questions',
        description: 'Website-copied model paper; not an official or verified IBPS exam paper.',
        filterLabel: 'Mains website-copied model questions',
      },
    ];

    for (const group of groups) {
      const groupPapers = papers.filter((paper) =>
        paper.examStage === 'MAINS' &&
        paper.paperType === group.paperType &&
        paper.file
      );
      if (!groupPapers.length) continue;

      const indexedQuestions = (await Promise.all(groupPapers.map(async (paper) => {
        const data = await App.loadPaper(paper.file);
        return App.flattenQuestions(data).map((question) => ({ paper, question }));
      }))).flat();
      const topics = [...new Set(indexedQuestions.map(({ question }) => question.topic).filter(Boolean))].sort();
      const difficulties = [...new Set(indexedQuestions.map(({ question }) => question.difficulty).filter(Boolean))].sort();
      const controls = App.el('div', { className: 'it-question-filters' });
      const topic = App.el('select', { 'aria-label': `Filter ${group.filterLabel} by topic` }, new Option('Topic: All', 'all'));
      topics.forEach((value) => topic.add(new Option(value, value)));
      const difficulty = App.el('select', { 'aria-label': `Filter ${group.filterLabel} by difficulty` }, new Option('Difficulty: All', 'all'));
      difficulties.forEach((value) => difficulty.add(new Option(value, value)));
      const status = App.el('p', { className: 'bank-search-status', role: 'status' });
      const results = App.el('div', { className: 'bank-search-results' });
      controls.append(topic, difficulty);

      const filter = () => {
        results.innerHTML = '';
        const matches = indexedQuestions.filter(({ question }) =>
          (topic.value === 'all' || question.topic === topic.value) &&
          (difficulty.value === 'all' || question.difficulty === difficulty.value)
        );
        status.textContent = matches.length
          ? `Showing ${matches.length} ${group.filterLabel}.`
          : 'No questions match the selected topic and difficulty.';
        matches.forEach(({ paper, question }) => {
          const card = App.el('article', { className: 'bank-search-result' },
            App.el('div', { className: 'bank-search-metadata' }, `${question.topic} · ${question.subtopic} · ${question.difficulty}`),
            App.el('div', { className: 'bank-search-question' }, App.renderBilingualText(question.q)),
            App.el('a', {
              className: 'btn btn-primary btn-sm',
              href: `test.html?paper=${encodeURIComponent(paper.id)}&question=${question.globalIndex}`,
            }, 'Open question')
          );
          results.appendChild(card);
        });
      };

      controls.addEventListener('change', filter);
      const searchSection = App.el('section', {
        className: 'bank-question-search glass it-question-bank',
        'aria-labelledby': `${group.id}-title`,
      },
        App.el('h2', { id: `${group.id}-title`, className: 'section-title' }, group.title),
        App.el('p', { className: 'text-muted' }, group.description),
        controls,
        status,
        results
      );
      const paperHeader = root.querySelector('.section-header');
      root.insertBefore(searchSection, paperHeader || null);
      filter();
    }
  }

  async function renderQuestionBankSearch(subject, papers) {
    const paperQuestions = await Promise.all(papers.map(async (paper) => {
      const data = await App.loadPaper(paper.file);
      return App.flattenQuestions(data).map((question) => ({ paper, question }));
    }));
    const indexedQuestions = App.filterGeneralQuestionPool(paperQuestions.flat());
    const input = App.el('input', {
      id: 'bank-question-search',
      type: 'search',
      placeholder: 'हिंदी / English, exam, subject, year, shift…',
      autocomplete: 'off',
      'aria-label': 'Search Hindi or English questions, options, exam, subject, year, or shift',
    });
    const status = App.el('p', { className: 'bank-search-status', role: 'status' }, 'Search questions and options in Hindi or English, or search by exam, subject, year, or shift.');
    const results = App.el('div', { className: 'bank-search-results' });
    const search = App.el('section', { className: 'bank-question-search glass', 'aria-labelledby': 'bank-search-title' },
      App.el('h2', { id: 'bank-search-title', className: 'section-title' }, `Search ${subject.title} question bank`),
      input,
      status,
      results
    );
    const paperHeader = root.querySelector('.section-header');
    root.insertBefore(search, paperHeader || null);

    input.addEventListener('input', () => {
      const query = input.value.trim().toLocaleLowerCase();
      results.innerHTML = '';
      if (!query) {
        status.textContent = 'Search questions and options in Hindi or English, or search by exam, subject, year, or shift.';
        return;
      }

      const matches = indexedQuestions.filter(({ paper, question }) =>
        App.getQuestionSearchText(question, paper).includes(query)
      );
      status.textContent = matches.length
        ? `Showing ${Math.min(matches.length, 50)} of ${matches.length} matching questions.`
        : 'No questions match this search.';
      matches.slice(0, 50).forEach(({ paper, question }) => {
        const card = App.el('article', { className: 'bank-search-result' });
        const metadata = [
          paper.title,
          question.sectionName,
          question.year,
          question.shift,
          question.sourceType,
        ].filter(Boolean).join(' · ');
        card.append(
          App.el('div', { className: 'bank-search-metadata' }, metadata),
          App.el('div', { className: 'bank-search-question' }, App.renderBilingualText(question.q))
        );
        const options = App.el('div', { className: 'bank-search-options' });
        question.options.forEach((option, index) => {
          options.appendChild(App.el('div', { className: 'bank-search-option' },
            `${String.fromCharCode(65 + index)}. `,
            App.renderBilingualText(option)
          ));
        });
        card.append(
          options,
          App.el('a', {
            className: 'btn btn-primary btn-sm',
            href: `test.html?paper=${encodeURIComponent(paper.id)}&question=${question.globalIndex}`,
          }, 'Open question')
        );
        results.appendChild(card);
      });
    });
    window.addEventListener(App.LANGUAGE_MODE_EVENT, () => {
      input.dispatchEvent(new Event('input'));
    });
  }
  function summary(stats) { const wrap = App.el('div', { className: 'summary-strip glass' }); stats.forEach(([v,l]) => wrap.appendChild(App.el('div', { className: 'summary-stat' }, App.el('span', { className: 'summary-stat-value' }, v), App.el('span', { className: 'summary-stat-label' }, l)))); return wrap; }
  function getStats(papers) { const states = papers.map((p) => App.getPaperState(p.id)).filter((s) => s?.status === 'submitted'); const values = states.map((s) => s.percentage || 0); return { completed: states.length, avg: values.length ? Math.round(values.reduce((a,b)=>a+b,0)/values.length*10)/10 : null, best: values.length ? Math.max(...values) : null }; }
  async function weakTopics(papers) { const all = {}; await Promise.all(papers.map(async (p) => { const state = App.getPaperState(p.id); if (state?.status !== 'submitted') return; const data = await App.loadPaper(p.file); (state.sectionStats || App.computeSectionStats(App.flattenQuestions(data), state.answers, p)).forEach((s) => { (all[s.name] ||= []).push(s.percentage); }); })); const topics = Object.entries(all).map(([name, vals]) => [name, Math.round(vals.reduce((a,b)=>a+b,0)/vals.length*10)/10]).sort((a,b)=>a[1]-b[1]).slice(0,3); const box = App.el('section', { className: 'weak-topics glass' }, App.el('h2', { className: 'section-title' }, 'Weak topics'), App.el('p', {}, 'Lowest average section scores across completed papers.')); const list = App.el('ul'); topics.forEach(([n,v]) => list.appendChild(App.el('li', {}, `${n}: ${v}%`))); box.appendChild(list); return box; }
  function renderCdsAnalysis(papers) {
    const realSources = papers.filter((paper) => paper.paperType === 'REAL_PYQ').length;
    const practicePapers = papers.filter((paper) => paper.contentMode !== 'EXTERNAL_SOURCE');
    const practiceQuestions = practicePapers.reduce((count, paper) => count + (paper.questionCount || 0), 0);
    const box = App.el('section', { className: 'glass weak-topics' },
      App.el('h2', { className: 'section-title' }, 'CDS PYQ Sources and Interactive Practice'),
      App.el('p', {}, `${realSources} official subject-paper source links are registered across four sessions. The PDFs open on the UPSC site; question text has not been copied into this site and cannot be attempted in the in-app timer or scoring engine.`)
    );
    box.append(
      App.el('p', {}, 'Each REAL PYQ record links to the original question-paper PDF published by UPSC. No answer key or question text is represented as internal content.'),
      App.el('h3', {}, 'In-app analysis status'),
      App.el('p', {}, 'No real-PYQ questions have been imported, so topic frequencies, difficulty trends and 10-year recurrence statistics are not yet available. Original practice papers below are interactive and independently scored.'),
      App.el('p', { className: 'text-muted' }, `Source-linked subject papers: ${realSources} · Imported real-PYQ questions: 0 · Interactive practice questions: ${practiceQuestions}`)
    );
    return box;
  }
  function renderCdsFilters(papers) {
    const controls = App.el('div', { className: 'cds-filters' });
    const type = App.el('select', { 'aria-label': 'Filter by paper type' },
      new Option('Type: All', 'all')
    );
    const typeLabels = { REAL_PYQ: 'REAL PYQ', PREDICTED: 'PREDICTED', PRACTICE: 'PRACTICE' };
    [...new Set(papers.map((paper) => paper.paperType).filter(Boolean))]
      .sort()
      .forEach((value) => type.add(new Option(typeLabels[value] || value, value)));
    const subject = App.el('select', { 'aria-label': 'Filter by subject' },
      new Option('Subject: All', 'all')
    );
    const year = App.el('select', { 'aria-label': 'Filter by year' },
      new Option('Year: All', 'all')
    );
    const session = App.el('select', { 'aria-label': 'Filter by session' },
      new Option('Session: All', 'all')
    );
    [...new Set(papers.map((paper) => paper.paperSubject).filter(Boolean))].sort().forEach((value) => {
      subject.add(new Option(value, value));
    });
    [...new Set(papers.map((paper) => String(paper.year)).filter(Boolean))].sort((a, b) => b.localeCompare(a)).forEach((value) => {
      year.add(new Option(value, value));
    });
    [...new Set(papers.map((paper) => paper.session).filter(Boolean))].sort().forEach((value) => {
      session.add(new Option(value, value));
    });
    controls.append(type, year, session, subject);
    controls.addEventListener('change', () => {
      const grid = App.qs('#cds-papers-grid');
      grid.innerHTML = '';
      const visible = papers.filter((p) =>
        (type.value === 'all' || p.paperType === type.value) &&
        (subject.value === 'all' || p.paperSubject === subject.value) &&
        (year.value === 'all' || String(p.year) === year.value) &&
        (session.value === 'all' || p.session === session.value)
      );
      visible.forEach((p) => grid.appendChild(paperCard(p)));
      if (!visible.length) grid.appendChild(App.el('p', { className: 'text-muted' }, 'No CDS papers match these filters.'));
    });
    return controls;
  }
  function paperCard(p) {
    const card = App.el('article', { className: 'paper-card glass' },
      App.el('div', { className: 'card-title' }, p.title),
      App.el('div', { className: 'card-subtitle' }, p.subtitle),
      App.el('div', { className: 'card-meta' },
        App.el('span', { className: 'meta-chip' }, p.paperType === 'REAL_PYQ' && p.sourceAuthority === 'UPSC' ? 'REAL UPSC PAPER' : p.paperType || 'Practice'),
        ...(p.durationMin ? [App.el('span', { className: 'meta-chip' }, `${p.timerOptional ? 'Optional ⏱ ' : '⏱ '}${p.durationMin} min`)] : []),
        ...(p.paperSubject ? [App.el('span', { className: 'meta-chip' }, p.paperSubject)] : []),
        ...(p.contentMode === 'EXTERNAL_SOURCE' ? [App.el('span', { className: 'meta-chip' }, 'External source · not in-app scored')] : []),
        ...(p.contentMode !== 'EXTERNAL_SOURCE' ? [App.el('span', { className: 'meta-chip' }, `+${p.correctMark} / −${p.negativeMark}`)] : [])
      )
    );
    if (p.contentMode === 'EXTERNAL_SOURCE') {
      card.appendChild(App.el('p', { className: 'text-muted' }, `Source: ${p.source}`));
      card.appendChild(App.el('p', { className: 'text-muted' }, 'Interactive attempt is unavailable: source questions have not been independently transcribed and verified for this site.'));
      card.appendChild(App.el('div', { className: 'card-actions' },
        App.el('a', {
          className: 'btn btn-primary',
          href: p.sourceUrl,
          target: '_blank',
          rel: 'noopener noreferrer'
        }, 'Open Original Paper')
      ));
      card.appendChild(App.el('p', { className: 'text-muted' }, p.verificationStatus));
      return card;
    }
    const state = App.getPaperState(p.id);
    if (state?.status === 'submitted') card.appendChild(App.el('div', { className: 'card-score' }, App.el('span', { className: 'card-score-value' }, `${state.score}/${state.totalMark}`), App.el('span', { className: 'card-score-label' }, `${state.percentage}%`)));
    const actions = App.el('div', { className: 'card-actions' },
      App.el('a', {
        className: 'btn btn-primary',
        href: state?.status === 'submitted' ? `result.html?paper=${p.id}` : `test.html?paper=${p.id}`,
      }, state?.status === 'submitted'
        ? '📊 View Result'
        : state?.status === 'in_progress'
          ? '↩ Resume'
          : p.exam === 'GATE CSE' ? 'Attempt Interactive Test' : '▶ Start')
    );
    actions.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        const identity = (() => {
          const text = `${p.title || ''} ${p.exam || ''} ${p.subject || ''}`.toLowerCase();
          if (text.includes('cds')) return 'cds';
          if (text.includes('capf')) return 'capf';
          if (text.includes('coast guard')) return 'coastGuard';
          if (text.includes('ssc cgl') || text.includes('cgl')) return 'ssc';
          if (text.includes('ssc chsl') || text.includes('chsl')) return 'ssc';
          if (text.includes('sbi') && text.includes('so')) return 'sbiSo';
          if (text.includes('ibps') && text.includes('so')) return 'ibpsSo';
          if (text.includes('bank') || text.includes('ibps') || text.includes('sbi')) return 'banking';
          if (text.includes('railway') || text.includes('rrb') || text.includes('alp')) return 'railway';
          if (text.includes('up police') || text.includes('police')) return 'upPolice';
          return 'paperStart';
        })();
        App.Sound?.play(state?.status === 'submitted' ? 'navigation' : identity);
      });
    });
    if (p.patternUrl && p.syllabusUrl) {
      actions.append(
        App.el('a', { className: 'btn btn-secondary', href: p.patternUrl, target: '_blank', rel: 'noopener noreferrer' }, 'Official Pattern'),
        App.el('a', { className: 'btn btn-secondary', href: p.syllabusUrl, target: '_blank', rel: 'noopener noreferrer' }, 'Official Syllabus')
      );
      card.appendChild(App.el('p', { className: 'text-muted' }, p.sourceNote));
    }
    card.appendChild(actions);
    return card;
  }
})();
