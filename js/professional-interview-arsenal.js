(function () {
  'use strict';
  const STORAGE_KEY = 'lakshya_professional_interview_v1';
  const { App } = window;
  let data = null;
  let progress = loadProgress();
  let activeTab = 'dashboard';
  let subjectFilter = '';
  let qaIndex = 0;
  let mcqIndex = 0;
  let flashIndex = 0;
  let timed = null;

  function loadProgress() {
    try {
      return { ...{ practised: 0, correct: 0, incorrect: 0, flashcards: 0, topics: {}, testHistory: [], bookmarks: [] }, ...JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') };
    } catch {
      return { practised: 0, correct: 0, incorrect: 0, flashcards: 0, topics: {}, testHistory: [], bookmarks: [] };
    }
  }

  function saveProgress() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  }

  function shuffle(items) {
    const copy = [...items];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  async function init() {
    App.initTheme();
    App.applyBranding().catch(() => {});
    const toggle = App.qs('#theme-toggle');
    toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
    toggle.addEventListener('click', () => toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙');
    try {
      data = await fetch('data/professional-interview-arsenal.json').then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json();
      });
      renderHero();
      bindTabs();
      renderActive();
    } catch (error) {
      App.showError(App.qs('#interview-content'), 'Could not load Professional Interview Arsenal', error.message);
    }
    App.finishStartup();
  }

  function renderHero() {
    const accuracy = progress.practised ? Math.round(progress.correct / progress.practised * 100) : 0;
    App.qs('#interview-hero-stats').innerHTML = `
      <div><strong>${data.subjectCount}</strong><span>Subjects</span></div>
      <div><strong>${data.interviewQuestions.length}</strong><span>Interview Q&A</span></div>
      <div><strong>${data.mcqs.length}</strong><span>MCQs</span></div>
      <div><strong>${accuracy}%</strong><span>Accuracy</span></div>`;
  }

  function bindTabs() {
    App.qsAll('#interview-tabs .vocab-tab').forEach((tab) => tab.addEventListener('click', () => activateTab(tab.dataset.tab)));
  }

  function activateTab(tab) {
    activeTab = tab;
    App.qsAll('#interview-tabs .vocab-tab').forEach((item) => item.classList.toggle('active', item.dataset.tab === tab));
    renderActive();
  }

  function renderActive() {
    const routes = {
      dashboard: renderDashboard,
      learning: renderLearning,
      qa: renderQA,
      code: renderCode,
      design: renderDesign,
      flashcards: renderFlashcards,
      roles: renderRoles,
      timed: renderTimedSetup,
      hr: renderHR,
    };
    routes[activeTab]();
  }

  function subjectFilterMarkup() {
    return `<div class="subject-filter"><button data-subject="" class="${subjectFilter ? '' : 'active'}">All subjects</button>${data.subjects.map((subject) => `<button data-subject="${subject.name}" class="${subjectFilter === subject.name ? 'active' : ''}">${subject.name}</button>`).join('')}</div>`;
  }

  function bindSubjectFilters(callback) {
    App.qsAll('[data-subject]').forEach((button) => button.addEventListener('click', () => {
      subjectFilter = button.dataset.subject;
      callback();
    }));
  }

  function renderDashboard() {
    const subjectCount = Object.keys(progress.topics).length;
    const readiness = [
      ['Backend', 'Backend/APIs'],
      ['Python', 'Python'],
      ['DevOps', 'Docker'],
      ['Cloud', 'Cloud/AWS'],
      ['Flutter', 'Flutter'],
      ['SRE', 'Monitoring/SRE'],
    ].map(([label, subject]) => {
      const topic = progress.topics[subject];
      return [label, topic ? Math.round(topic.correct / Math.max(topic.seen, 1) * 100) : 0];
    });
    App.qs('#interview-content').innerHTML = `
      <section class="glass" style="padding:20px;border-radius:18px">
        <h2>Interview Readiness Dashboard</h2>
        <div class="interview-dashboard-grid">
          <div><strong>${progress.practised}</strong><span>Questions practised</span></div>
          <div><strong>${progress.correct}</strong><span>Correct answers</span></div>
          <div><strong>${subjectCount}</strong><span>Subjects covered</span></div>
          <div><strong>${progress.flashcards}</strong><span>Flashcards reviewed</span></div>
        </div>
        <h3 style="margin-top:18px">Role readiness</h3>
        ${readiness.map(([label, score]) => `<div class="readiness-row"><span>${label}</span><div class="readiness-bar"><i style="width:${score}%"></i></div><strong>${score}%</strong></div>`).join('')}
        <p class="idiom-source-note">Readiness is calculated only from your measured practice and does not guarantee interview success.</p>
      </section>
      <h2 style="margin-top:18px">Technical Subject Coverage</h2>
      <div class="interview-subject-grid">${data.subjects.map((subject) => `<article class="interview-card"><h3>${subject.name}</h3><p>${subject.description}</p><span class="idiom-source-note">${subject.topics.length} core topics</span></article>`).join('')}</div>`;
  }

  function learningPool() {
    const pool = data.mcqs;
    return subjectFilter ? pool.filter((question) => question.subject === subjectFilter) : pool;
  }

  function renderLearning() {
    const pool = shuffle(learningPool());
    if (!pool.length) {
      App.qs('#interview-content').innerHTML = '<div class="vocab-empty glass">No questions match this subject.</div>';
      return;
    }
    mcqIndex = Math.min(mcqIndex, pool.length - 1);
    const question = pool[mcqIndex];
    App.qs('#interview-content').innerHTML = `
      ${subjectFilterMarkup()}
      <div class="instant-layout">
        <aside class="learning-sidebar glass"><h2>Learning Progress</h2><div class="learning-stat-grid"><div><strong>${progress.practised}</strong><span>Practised</span></div><div><strong>${progress.correct}</strong><span>Correct</span></div><div><strong>${progress.incorrect}</strong><span>Incorrect</span></div><div><strong>${progress.practised ? Math.round(progress.correct/progress.practised*100) : 0}%</strong><span>Accuracy</span></div></div></aside>
        <article class="learning-card glass">
          <div class="learning-card-head"><span class="difficulty-chip">${question.difficulty}</span><button class="bookmark-btn" id="interview-bookmark">${progress.bookmarks.includes(question.id) ? '★' : '☆'} Bookmark</button></div>
          <p class="question-type">${question.subject} · ${question.topic} · ${question.format}</p><h2>${question.question}</h2>
          <div class="option-grid" id="interview-options">${question.options.map((option, index) => `<button class="learning-option interview-answer-option" data-index="${index}"><span class="option-letter">${String.fromCharCode(65 + index)}</span><span>${option}</span></button>`).join('')}</div>
          <div class="interview-answer" id="interview-feedback" hidden></div>
          <div class="learning-actions"><button class="btn btn-secondary" id="interview-prev">← Previous</button><button class="btn btn-primary" id="interview-next" disabled>Next Question →</button></div>
        </article>
      </div>`;
    bindSubjectFilters(renderLearning);
    App.qsAll('#interview-options .interview-answer-option').forEach((button) => button.addEventListener('click', () => answerLearning(Number(button.dataset.index), question)));
    App.qs('#interview-prev').addEventListener('click', () => { mcqIndex = Math.max(0, mcqIndex - 1); renderLearning(); });
    App.qs('#interview-next').addEventListener('click', () => { mcqIndex = (mcqIndex + 1) % pool.length; renderLearning(); });
    App.qs('#interview-bookmark').addEventListener('click', () => {
      progress.bookmarks = progress.bookmarks.includes(question.id) ? progress.bookmarks.filter((id) => id !== question.id) : [...progress.bookmarks, question.id];
      saveProgress();
      renderLearning();
    });
  }

  function answerLearning(selected, question) {
    const correct = selected === question.answer;
    App.qsAll('#interview-options .interview-answer-option').forEach((button, index) => {
      button.disabled = true;
      if (index === question.answer) button.classList.add('correct');
      if (index === selected && !correct) button.classList.add('incorrect');
    });
    progress.practised += 1;
    progress.correct += correct ? 1 : 0;
    progress.incorrect += correct ? 0 : 1;
    if (!progress.topics[question.subject]) progress.topics[question.subject] = { seen: 0, correct: 0 };
    progress.topics[question.subject].seen += 1;
    progress.topics[question.subject].correct += correct ? 1 : 0;
    saveProgress();
    renderHero();
    const feedback = App.qs('#interview-feedback');
    feedback.hidden = false;
    feedback.innerHTML = `<strong>${correct ? 'Correct!' : 'Not quite.'}</strong><p>${question.explanation}</p><p><b>Why the answer is valid:</b> ${question.distractorExplanations.join(' ')}</p>`;
    App.qs('#interview-next').disabled = false;
  }

  function renderQA() {
    let pool = data.interviewQuestions;
    if (subjectFilter) pool = pool.filter((item) => item.subject === subjectFilter);
    qaIndex = Math.min(qaIndex, Math.max(0, pool.length - 1));
    const item = pool[qaIndex];
    App.qs('#interview-content').innerHTML = `${subjectFilterMarkup()}<article class="interview-qa-card glass">${item ? `
      <p class="question-type">${item.subject} · ${item.topic} · ${item.difficulty}</p><h2>${item.question}</h2>
      <button class="btn btn-primary" id="reveal-interview-answer">Reveal Answer</button>
      <div class="interview-answer" id="interview-model-answer" hidden>
        <p><b>30-second answer:</b> ${item.answer}</p><p><b>Detailed explanation:</b> ${item.detailedExplanation}</p><p><b>Practical example:</b> ${item.practicalExample}</p><p><b>Common follow-ups:</b> ${item.followUps.join(' · ')}</p><p><b>Common incorrect answers:</b> ${item.commonIncorrectAnswers.join(' · ')}</p><p class="idiom-source-note">Source classification: ${item.sourceClassification}. ${item.sourceReference}</p>
      </div>
      <div class="learning-actions"><button class="btn btn-secondary" id="qa-prev">← Previous</button><button class="btn btn-ghost" id="qa-bookmark">${progress.bookmarks.includes(item.id) ? '★ Bookmarked' : '☆ Bookmark'}</button><button class="btn btn-primary" id="qa-next">Next →</button></div>` : '<p>No interview questions match this subject.</p>'}</article>`;
    bindSubjectFilters(renderQA);
    if (!item) return;
    App.qs('#reveal-interview-answer').addEventListener('click', () => {
      const answer = App.qs('#interview-model-answer');
      answer.hidden = false;
      App.qs('#reveal-interview-answer').disabled = true;
    });
    App.qs('#qa-prev').addEventListener('click', () => { qaIndex = Math.max(0, qaIndex - 1); renderQA(); });
    App.qs('#qa-next').addEventListener('click', () => { qaIndex = (qaIndex + 1) % pool.length; renderQA(); });
    App.qs('#qa-bookmark').addEventListener('click', () => {
      progress.bookmarks = progress.bookmarks.includes(item.id) ? progress.bookmarks.filter((id) => id !== item.id) : [...progress.bookmarks, item.id];
      saveProgress();
      renderQA();
    });
  }

  function renderCode() {
    App.qs('#interview-content').innerHTML = `${subjectFilterMarkup()}<div class="interview-card-grid">${data.codeSnippets.filter((item) => !subjectFilter || item.subject === subjectFilter).map((item) => `
      <article class="code-lab-card"><p class="question-type">${item.subject} · ${item.language}</p><h3>${item.question}</h3><div class="code-block"><button class="copy-code" data-copy="${item.id}">Copy</button><pre><code>${escapeHtml(item.code)}</code></pre></div><details><summary>Reveal answer</summary><p><b>Answer:</b> ${item.answer}</p><p>${item.explanation}</p><p class="idiom-source-note">${item.verification}</p></details></article>`).join('')}</div>`;
    bindSubjectFilters(renderCode);
    App.qsAll('[data-copy]').forEach((button) => button.addEventListener('click', async () => {
      const snippet = data.codeSnippets.find((item) => item.id === button.dataset.copy);
      await navigator.clipboard?.writeText(snippet.code);
      button.textContent = 'Copied';
    }));
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[char]));
  }

  function renderDesign() {
    App.qs('#interview-content').innerHTML = `<div class="interview-card-grid">${data.systemDesignCases.map((item) => `
      <article class="design-card"><p class="question-type">System Design</p><h2>${item.title}</h2><p><b>Requirements:</b> ${item.requirements.join('; ')}</p><p><b>Architecture:</b> ${item.architecture}</p><p><b>Database:</b> ${item.database}</p><details><summary>View trade-offs and follow-ups</summary><p><b>Scaling:</b> ${item.scaling.join('; ')}</p><p><b>Failures:</b> ${item.failure.join('; ')}</p><p><b>Trade-offs:</b> ${item.tradeoffs.join('; ')}</p><p><b>Follow-ups:</b> ${item.followUps.join(' · ')}</p></details></article>`).join('')}</div>
      <h3 style="margin-top:16px">Practical Troubleshooting</h3><div class="interview-card-grid">${data.troubleshooting.map((item) => `<article class="interview-card"><h3>${item.title}</h3><p><b>Symptoms:</b> ${item.symptoms.join('; ')}</p><details><summary>Diagnostic plan</summary><p><b>Commands/checks:</b> ${item.diagnosis.join(' · ')}</p><p><b>Possible causes:</b> ${item.rootCauses.join('; ')}</p><p><b>Remediation:</b> ${item.remediation.join('; ')}</p><p><b>Verify:</b> ${item.verification.join('; ')}</p></details></article>`).join('')}</div>`;
  }

  function renderFlashcards() {
    const pool = subjectFilter ? data.flashcards.filter((card) => card.subject === subjectFilter) : data.flashcards;
    if (!pool.length) {
      App.qs('#interview-content').innerHTML = `${subjectFilterMarkup()}<div class="vocab-empty glass">No flashcards match this subject.</div>`;
      bindSubjectFilters(renderFlashcards);
      return;
    }
    flashIndex = Math.min(flashIndex, pool.length - 1);
    const card = pool[flashIndex];
    App.qs('#interview-content').innerHTML = `${subjectFilterMarkup()}<article class="flashcard-wrap glass" id="interview-flashcard"><div><p class="question-type">${card.subject} · ${card.topic}</p><h2 class="front">${card.front}</h2><div class="back"><h2>${card.back}</h2><p>${card.example}</p></div></div></article><div class="learning-actions"><button class="btn btn-secondary" id="flash-prev">← Previous</button><button class="btn btn-primary" id="flash-again">Again</button><button class="btn btn-primary" id="flash-good">Good</button><button class="btn btn-primary" id="flash-next">Next →</button></div>`;
    bindSubjectFilters(renderFlashcards);
    App.qs('#interview-flashcard').addEventListener('click', () => App.qs('#interview-flashcard').classList.toggle('flipped'));
    App.qs('#flash-prev').addEventListener('click', () => { flashIndex = Math.max(0, flashIndex - 1); renderFlashcards(); });
    App.qs('#flash-next').addEventListener('click', nextFlash);
    App.qs('#flash-good').addEventListener('click', nextFlash);
    App.qs('#flash-again').addEventListener('click', nextFlash);
  }

  function nextFlash() {
    progress.flashcards += 1;
    saveProgress();
    renderHero();
    flashIndex = (flashIndex + 1) % data.flashcards.length;
    renderFlashcards();
  }

  function renderRoles() {
    App.qs('#interview-content').innerHTML = `<div class="interview-role-grid">${data.roles.map((role) => `<article class="role-track"><h3>${role.name}</h3><p><b>Subjects:</b> ${role.subjects.join(', ')}</p><h4>Readiness checklist</h4><ul>${role.checklist.map((item) => `<li>${item}</li>`).join('')}</ul></article>`).join('')}</div>`;
  }

  function renderTimedSetup() {
    App.qs('#interview-content').innerHTML = `
      <div class="timed-layout"><section><h2>Timed Technical Tests</h2><div class="challenge-grid">${data.testConfigs.map((test) => `<button class="challenge-card glass" data-count="${test.questions}" data-minutes="${test.minutes}"><span class="challenge-icon">⏱️</span><strong>${test.name}</strong><span>${test.questions} questions · ${test.minutes} minutes</span><em>Start Test →</em></button>`).join('')}</div></section><aside class="glass test-history"><h3>Test History</h3>${progress.testHistory.length ? progress.testHistory.slice(-5).reverse().map((test) => `<div><strong>${test.title}</strong><span>${test.score}/${test.maxMarks} · ${test.accuracy}% accuracy</span></div>`).join('') : '<p>No timed tests completed yet.</p>'}</aside></div>`;
    App.qsAll('.challenge-card').forEach((button) => button.addEventListener('click', () => startTimed(Number(button.dataset.count), Number(button.dataset.minutes), 'Professional Technical Test')));
  }

  function startTimed(count, minutes, title) {
    timed = { title, questions: shuffle(data.mcqs).slice(0, count), answers: {}, marked: [], current: 0, secondsLeft: minutes * 60, timerId: null };
    renderTimedTest();
    timed.timerId = setInterval(() => {
      timed.secondsLeft -= 1;
      if (App.qs('#interview-timer')) App.qs('#interview-timer').textContent = `${String(Math.floor(timed.secondsLeft/60)).padStart(2,'0')}:${String(timed.secondsLeft%60).padStart(2,'0')}`;
      if (timed.secondsLeft <= 0) submitTimed();
    }, 1000);
  }

  function renderTimedTest() {
    const question = timed.questions[timed.current];
    App.qs('#interview-content').innerHTML = `<div class="test-shell"><header class="test-header"><div><strong>${timed.title}</strong><span>${timed.current+1}/${timed.questions.length}</span></div><div class="vocab-timer" id="interview-timer">${String(Math.floor(timed.secondsLeft/60)).padStart(2,'0')}:${String(timed.secondsLeft%60).padStart(2,'0')}</div></header><div class="test-body"><article class="timed-question glass"><p class="question-type">${question.subject} · ${question.topic}</p><h2>${question.question}</h2><div class="option-grid">${question.options.map((option,index)=>`<button class="learning-option ${timed.answers[timed.current]===index?'selected':''}" data-option="${index}"><span class="option-letter">${String.fromCharCode(65+index)}</span><span>${option}</span></button>`).join('')}</div><div class="timed-actions"><button class="btn btn-secondary" id="technical-prev">← Prev</button><button class="btn btn-ghost" id="technical-clear">Clear</button><button class="btn btn-mark" id="technical-mark">${timed.marked.includes(timed.current)?'◆ Marked':'◇ Mark'}</button><button class="btn btn-primary" id="technical-next">${timed.current===timed.questions.length-1?'Submit Test':'Save & Next →'}</button></div></article><aside class="timed-palette glass"><h3>Question Palette</h3><div class="palette-grid">${timed.questions.map((_,index)=>`<button data-palette="${index}" class="${timed.answers[index]!==undefined?'answered':''} ${timed.marked.includes(index)?'marked':''} ${index===timed.current?'active':''}">${index+1}</button>`).join('')}</div></aside></div></div>`;
    App.qsAll('[data-option]').forEach((button) => button.addEventListener('click', () => { timed.answers[timed.current]=Number(button.dataset.option); renderTimedTest(); }));
    App.qsAll('[data-palette]').forEach((button)=>button.addEventListener('click',()=>{timed.current=Number(button.dataset.palette);renderTimedTest();}));
    App.qs('#technical-prev').addEventListener('click',()=>{timed.current=Math.max(0,timed.current-1);renderTimedTest();});
    App.qs('#technical-clear').addEventListener('click',()=>{delete timed.answers[timed.current];renderTimedTest();});
    App.qs('#technical-mark').addEventListener('click',()=>{const i=timed.marked.indexOf(timed.current);i>=0?timed.marked.splice(i,1):timed.marked.push(timed.current);renderTimedTest();});
    App.qs('#technical-next').addEventListener('click',()=>timed.current===timed.questions.length-1?(confirm('Submit this technical test?')&&submitTimed()):(timed.current++,renderTimedTest()));
  }

  function submitTimed() {
    clearInterval(timed.timerId);
    let correct=0, incorrect=0, unattempted=0;
    const review=[];
    timed.questions.forEach((question,index)=>{
      const selected=timed.answers[index];
      const isCorrect=selected!==undefined&&selected===question.answer;
      if(selected===undefined)unattempted++;
      else if(isCorrect)correct++;
      else incorrect++;
      progress.practised++;
      progress.correct+=isCorrect?1:0;
      progress.incorrect+=isCorrect?0:(selected!==undefined?1:0);
      review.push({question,selected});
    });
    const score=correct-incorrect/3;
    const result={title:timed.title,score:Math.round(score*100)/100,maxMarks:timed.questions.length,accuracy:correct+incorrect?Math.round(correct/(correct+incorrect)*100):0};
    progress.testHistory.push(result);
    saveProgress();
    renderHero();
    App.qs('#interview-content').innerHTML=`<div class="results-layout"><article class="glass results-summary"><p class="question-type">Technical test submitted</p><h2>${timed.title}</h2><div class="idiom-results-grid"><div><strong>${result.score}</strong><span>Score</span></div><div><strong>${result.maxMarks}</strong><span>Maximum</span></div><div><strong>${Math.round(result.score/result.maxMarks*100)}%</strong><span>Percentage</span></div><div><strong>${result.accuracy}%</strong><span>Accuracy</span></div><div><strong>${correct}</strong><span>Correct</span></div><div><strong>${incorrect}</strong><span>Incorrect</span></div><div><strong>${unattempted}</strong><span>Unattempted</span></div><div><strong>${Math.round(incorrect/3*100)/100}</strong><span>Negative marks</span></div></div><button class="btn btn-primary" id="technical-back">Back to Tests</button></article><article class="glass detailed-review"><h3>Question Review</h3>${review.map((item,index)=>`<section class="review-item ${item.selected===item.question.answer?'correct':'incorrect'}"><strong>${index+1}. ${item.question.question}</strong><p><b>Your answer:</b> ${item.selected===undefined?'Unattempted':item.question.options[item.selected]}</p><p><b>Correct:</b> ${item.question.options[item.question.answer]}</p><p>${item.question.explanation}</p></section>`).join('')}</article></div>`;
    App.qs('#technical-back').addEventListener('click',renderTimedSetup);
  }

  function renderHR() {
    App.qs('#interview-content').innerHTML=`<div class="interview-card-grid">${data.hrQuestions.map((item)=>`<article class="interview-qa-card"><p class="question-type">HR & Behavioural</p><h3>${item.question}</h3><details><summary>View answer framework</summary><p><b>Framework:</b> ${item.framework}</p><p><b>Fresher example:</b> ${item.sample}</p></details></article>`).join('')}</div>`;
  }

  document.addEventListener('DOMContentLoaded', init);
})();
