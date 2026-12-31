(async () => {
  const { el, qs } = App;
  const root = qs('#grammar');
  const title = 'English Grammar Mastery';
  const key = 'grammar-learning';
  const learning = JSON.parse(localStorage.getItem(key) || '{}');
  const states = Object.values(App.loadStore()).filter((s) => s?.grammar);
  const bank = root
    ? await App.fetchJSON('data/grammar.json')
    : (await App.fetchJSON('data/grammar-index.json')).map(([id, category, ruleId, answer]) => ({
        id,
        category,
        ruleId,
        answer,
      }));
  // Interleave source batches for instant learning. A reading passage stays contiguous.
  if (root) {
    const offsets = new Map();
    const order = new Map();
    for (const q of bank) {
      const batch = q.id.split('-')[1];
      const position = offsets.get(batch) || 0;
      order.set(q.id, q.passageId ? bank.length : position);
      if (!q.passageId) offsets.set(batch, position + 1);
    }
    bank.sort((a, b) => order.get(a.id) - order.get(b.id));
  }
  const lookup = new Map(bank.map((q) => [q.id, q]));
  const categories = ['Tenses', 'Voice', 'Narration', 'Verbs', 'Modals', 'Prepositions', 'Cloze'];
  const text = (s) => el('p', {}, s);
  const box = (...children) => el('section', { className: 'glass section-box' }, ...children);
  const button = (s, onclick, primary = false) =>
    el('button', { className: 'btn btn-' + (primary ? 'primary' : 'secondary'), onclick }, s);
  const link = (s, href) => el('a', { href, className: 'btn btn-secondary' }, s);
  const mastered = (r) => r.total >= 3 && r.right / r.total >= 0.8;
  const weak = (r) => r.total && r.right / r.total < 0.7;

  function record(store, q, answer, date) {
    const r = (store[q.id] ||= { total: 0, right: 0 });
    r.total++;
    if (App.isAnswerCorrect(q, answer)) r.right++;
    else if (!r.errorDate || r.errorDate <= date) Object.assign(r, { errorDate: date, selected: answer });
    if (!r.date || r.date <= date) r.date = date;
  }

  function stats() {
    const rows = JSON.parse(JSON.stringify(learning));
    for (const s of states.filter((s) => s.status === 'submitted')) {
      const ids = s.grammar.groups.flatMap((g) => g.ids);
      for (const [index, answer] of Object.entries(s.answers)) {
        const q = lookup.get(ids[index]);
        if (q && answer != null && answer !== '') record(rows, q, answer, s.submittedAt);
      }
    }
    let total = 0,
      right = 0;
    const rules = {};
    for (const q of bank) {
      const r = rows[q.id];
      if (!r) continue;
      const t = (rules[q.ruleId] ||= { total: 0, right: 0 });
      t.total += r.total;
      t.right += r.right;
      total += r.total;
      right += r.right;
    }
    const list = Object.values(rules);
    const summary = [
      bank.length + ' unique questions',
      categories.length + ' categories',
      Object.keys(rows).length + ' attempted',
      (total ? Math.round((right * 100) / total) + '%' : '—') + ' accuracy',
      list.filter(mastered).length + ' mastered rules',
      list.filter(weak).length + ' weak rules',
    ].join(' · ');
    return { rows, rules, summary };
  }
  if (!root) {
    const current = states.filter((s) => s.status === 'in_progress').at(-1);
    window.addEventListener('pageshow', (event) => {
      if (event.persisted) location.reload();
    });
    if (current)
      qs('#grammar-card').append(
        link('Resume ' + current.grammar.title, 'test.html?paper=' + current.grammar.id),
      );
    qs('#grammar-progress').textContent = stats().summary;
    return;
  }
  App.initTheme();
  App.applyBranding();
  const toggle = qs('#theme-toggle');
  toggle.onclick = () => {
    toggle.textContent = App.toggleTheme() === 'dark' ? '☀️' : '🌙';
  };
  toggle.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙';
  const start = (heading) => {
    root.replaceChildren(button('← Grammar home', home), el('h1', {}, heading));
    window.scrollTo(0, 0);
  };
  function home() {
    history.replaceState(null, '', location.pathname);
    const { summary, rows, rules } = stats();
    const grid = el('div', { className: 'grid' });
    root.replaceChildren(
      box(
        el('h1', {}, title.toUpperCase()),
        text('Master the Rules. Understand the Exceptions. Eliminate the Errors.'),
        text(summary),
        text('Mastery requires 80% over at least three responses. Below 70% counts as weak.'),
        ...states
          .filter((s) => s.status !== 'submitted')
          .map((s) =>
            link(
              'Resume · ' + s.grammar.title + ' · ' + new Date(s.startedAt).toLocaleDateString(),
              'test.html?paper=' + s.grammar.id,
            ),
          ),
      ),
      grid,
    );
    const card = (name, detail, action) =>
      grid.append(box(el('h2', {}, name), text(detail), button('Open →', action, true)));
    for (const c of categories) {
      const pool = bank.filter((q) => q.category === c);
      card(
        'Practise ' + (c === 'Cloze' ? 'Cloze Tests' : c),
        pool.filter((q) => rows[q.id]).length + ' of ' + pool.length + ' attempted',
        () => setup(c),
      );
    }
    card('Mixed Grammar Challenge', 'All seven categories · 25, 50 or 100 questions', () => setup('Mixed'));
    card('Grammar Rulebook', 'Review solved examples and practise each rule.', rulebook);
    card('Mistake Notebook', 'Review your answers and retry missed questions.', () => mistakes());
    const targets = bank.filter(
      (q) =>
        (rows[q.id]?.errorDate && !mastered(rows[q.id])) || (rules[q.ruleId] && !mastered(rules[q.ruleId])),
    );
    card(
      'Weak Topic Practice',
      targets.length
        ? targets.length + ' questions across developing and weak rules.'
        : 'No outstanding rules. Attempt questions to build your history.',
      () => {
        if (targets.length)
          learn(
            complete(
              targets.sort((a, b) => Number(!!rows[b.id]?.errorDate) - Number(!!rows[a.id]?.errorDate)),
            ),
          );
        else setup('Mixed');
      },
    );
    const past = states.filter((s) => s.status === 'submitted').reverse();
    if (past.length)
      root.append(
        el(
          'details',
          { className: 'section-box glass' },
          el('summary', {}, 'Scored history · ' + past.length),
          ...past.map((s) =>
            link(
              s.grammar.title +
                ' · ' +
                s.accuracy +
                '% accuracy · ' +
                new Date(s.submittedAt).toLocaleString(),
              'result.html?paper=' + s.grammar.id,
            ),
          ),
        ),
      );
    window.scrollTo(0, 0);
  }
  function complete(pool) {
    const ids = new Set();
    return pool.flatMap((q) => {
      if (!q.passageId) return [q];
      if (ids.has(q.passageId)) return [];
      ids.add(q.passageId);
      return bank.filter((x) => x.passageId === q.passageId);
    });
  }
  function passage(q) {
    if (!q.passage) return null;
    const part = '(' + q.blank + ') ___';
    const [before, after] = q.passage.split(part);
    return box(el('h3', {}, q.passageTitle), el('p', {}, before, el('mark', {}, part), after));
  }
  function review(q) {
    return box(
      el('h3', {}, q.subtopic),
      text(q.rule),
      text(q.corrected),
      ...Object.entries(q.incorrect).map(([option, reason]) => text(option + ' — ' + reason + '.')),
    );
  }
  function learn(pool, i = 0) {
    const q = pool[i];
    if (!q) return home();
    start('Instant Learning · ' + (i + 1) + ' / ' + pool.length);
    const answers = el('div', { className: 'answers' });
    root.append(box(text(q.category + ' · ' + q.difficulty), passage(q), el('h2', {}, q.q), answers));
    q.options.forEach((option, index) =>
      answers.append(
        button(option, () => {
          for (const b of answers.children) b.disabled = true;
          record(learning, q, index, new Date().toISOString());
          localStorage.setItem(key, JSON.stringify(learning));
          const ok = index === q.answer;
          const feedback = el(
            'h2',
            { role: 'status' },
            (ok ? 'Correct' : 'Incorrect') + ' · ' + q.options[q.answer],
          );
          root.append(
            feedback,
            review(q),
            button(i + 1 === pool.length ? 'Finish' : 'Next question →', () => learn(pool, i + 1), true),
          );
          feedback.scrollIntoView({ block: 'nearest' });
        }),
      ),
    );
  }
  function mistakes(c = 'Mixed') {
    start('Mistake Notebook');
    const { rows } = stats();
    const missed = bank.filter((q) => rows[q.id]?.errorDate && (c === 'Mixed' || q.category === c));
    if (!missed.length) root.append(text('No mistakes recorded.'));
    for (const q of missed) {
      const r = rows[q.id];
      root.append(
        box(
          passage(q),
          el('h3', {}, q.q),
          text('Last wrong answer · ' + q.options[r.selected]),
          text('Correct · ' + q.options[q.answer]),
          text(
            r.total -
              r.right +
              ' incorrect attempts · Last attempted ' +
              new Date(r.date).toLocaleString() +
              (mastered(r) ? ' · Mastered' : ' · Review'),
          ),
          review(q),
          button('Retry', () => learn(complete([q]))),
        ),
      );
    }
  }
  function rulebook() {
    start('Grammar Rulebook');
    root.append(
      text('Compare the forms below. Open a rule for the worked example and alternatives.'),
      link('Cambridge · English Grammar Today', 'https://dictionary.cambridge.org/grammar/british-grammar/'),
      link('British Council · Grammar', 'https://learnenglish.britishcouncil.org/grammar'),
    );
    const tables = {
      Tenses: [
        ['Present simple', 'base verb or verb + s', 'Routine or timetable'],
        ['Present continuous', 'am / is / are + -ing', 'In progress now'],
        ['Present perfect', 'have / has + participle', 'Past event relevant now'],
        ['Present perfect continuous', 'have / has been + -ing', 'Activity extending to now'],
        ['Past simple', 'past form', 'Completed past event'],
        ['Past continuous', 'was / were + -ing', 'Past background'],
        ['Past perfect', 'had + participle', 'Before a past point'],
        ['Past perfect continuous', 'had been + -ing', 'Duration leading up to a past point'],
        ['Future simple', 'will + base verb', 'Promise or prediction'],
        ['Future continuous', 'will be + -ing', 'In progress at a future point'],
        ['Future perfect', 'will have + participle', 'Complete by a deadline'],
        ['Future perfect continuous', 'will have been + -ing', 'Duration up to a future point'],
      ],
      Voice: [
        ['Present simple', 'checks', 'is checked'],
        ['Past simple', 'checked', 'was checked'],
        ['Present continuous', 'is checking', 'is being checked'],
        ['Past continuous', 'was checking', 'was being checked'],
        ['Present perfect', 'has checked', 'has been checked'],
        ['Past perfect', 'had checked', 'had been checked'],
        ['Future simple', 'will check', 'will be checked'],
        ['Future perfect', 'will have checked', 'will have been checked'],
        ['Modal perfect passive', 'should have checked', 'should have been checked'],
        ['Passive infinitive', 'to check', 'to be checked'],
        ['Passive gerund', 'checking', 'being checked'],
        ['Causative', 'made her check', 'she was made to check'],
      ],
      Narration: [
        ['Backshift', '“I will come tomorrow.”', 'She said she would come the following day.'],
        ['Embedded questions', '“Where are you?”', 'She asked where I was.'],
        ['Warnings', '“Do not wait.”', 'She warned me not to wait.'],
        ['Suggestions', '“Let us stop.”', 'She suggested that we stop.'],
        [
          'Unreal conditions',
          '“Had I seen it, I would have stopped.”',
          'She said that if she had seen it, she would have stopped.',
        ],
        ['General truths', '“Ice floats.”', 'She said that ice floats.'],
      ],
      Modals: [
        ['Prohibition', 'must not leave', 'Leaving is forbidden.'],
        [
          'Past necessity',
          'need not have left',
          'Left unnecessarily. Did not need to leave leaves the action uncertain.',
        ],
        ['Deduction', 'must have left', 'Strong inference about the past.'],
        [
          'Past possibility',
          'might have left',
          'An uncertain guess. Could have left can also refer to an unused opportunity.',
        ],
        ['Past ability', 'was able to leave', 'A particular success. Could often expresses general ability.'],
        ['Preference', 'would rather leave', 'A preference. Had better leave gives advice.'],
        ['Past states', 'used to own', 'A former state. Would suits repeated actions.'],
      ],
    };
    const notes = {
      Voice:
        'कर्म को कर्ता की जगह रखें। काल और क्रिया की अवस्था बनाए रखने के लिए be का उचित रूप लगाएँ। Perfect continuous passives such as “has been being checked” are possible but awkward. A natural rewrite often keeps the active voice.',
      Narration:
        'समय और स्थान के शब्द बोलने वाले की स्थिति के अनुसार बदलते हैं। जब बात अभी भी सच हो तो काल बदलना हमेशा ज़रूरी नहीं है।',
      Verbs:
        'The list of entries are missing → The list of entries is missing. मुख्य संज्ञा list एकवचन है। Stop working ends an activity. Stop to work interrupts another activity.',
      Modals: 'Must have left अनुमान दिखाता है। Should have left पहले के कर्तव्य या अपेक्षा का संकेत देता है।',
      Prepositions:
        'Discuss about the budget → Discuss the budget. Discuss takes a direct object. In look forward to hearing, to is a preposition, so a gerund follows.',
    };
    for (const c of categories) {
      root.append(el('h2', {}, c));
      if (notes[c]) root.append(text(notes[c]));
      if (tables[c]) {
        const headings = {
          Tenses: ['Structure', 'Use'],
          Voice: ['Active', 'Passive'],
          Narration: ['Direct', 'Reported'],
          Modals: ['Form', 'Meaning'],
        };
        const table = el(
          'table',
          {},
          el('thead', {}, el('tr', {}, ...['Practise', ...headings[c]].map((x) => el('th', {}, x)))),
        );
        const body = el('tbody');
        for (const [topic, a, b] of tables[c]) {
          const examples = bank.filter((q) => q.category === c && q.subtopic === topic);
          body.append(
            el(
              'tr',
              {},
              el(
                'td',
                {},
                button(topic, () => learn(examples)),
              ),
              el('td', {}, a),
              el('td', {}, b),
            ),
          );
        }
        table.append(body);
        root.append(table);
      }
      const pool = bank.filter((q) => q.category === c);
      for (const topic of new Set(pool.map((q) => q.subtopic))) {
        const group = pool.filter((q) => q.subtopic === topic);
        const q = group[0];
        const examples =
          c === 'Prepositions'
            ? group.slice(1).map((item) => el('p', {}, item.rule, ' ', item.corrected))
            : [];
        root.append(
          el(
            'details',
            { className: 'glass section-box' },
            el('summary', {}, topic),
            passage(q),
            text(q.q),
            review(q),
            ...examples,
            button('Practise this rule', () => learn(complete(group))),
          ),
        );
      }
    }
  }
  function shuffle(list) {
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    return list;
  }
  function selectSet(pool, n, mixed) {
    const passages = shuffle([...new Set(pool.map((q) => q.passageId).filter(Boolean))]);
    const singles = shuffle(pool.filter((q) => !q.passageId));
    const blocks = Math.max(
      mixed ? Math.max(1, Math.round(n / 70)) : 0,
      Math.ceil((n - singles.length) / 10),
      passages.length && n >= 10 && (!mixed || n >= 25) && (!singles.length || n > 10) ? 1 : 0,
    );
    if (blocks > passages.length) return [];
    const chosen = passages.slice(0, blocks).flatMap((id) => pool.filter((q) => q.passageId === id));
    if (mixed)
      for (const c of categories.filter((c) => c !== 'Cloze')) {
        const index = singles.findIndex((q) => q.category === c);
        if (index < 0) return [];
        chosen.push(...singles.splice(index, 1));
      }
    if (chosen.length > n) return [];
    // Spread remaining places across the selected categories before repeating a category.
    const buckets = categories.map((c) => singles.filter((q) => q.category === c)).filter((b) => b.length);
    while (chosen.length < n && buckets.length) {
      for (const bucket of shuffle(buckets)) {
        chosen.push(bucket.pop());
        if (chosen.length === n) break;
      }
      for (let i = buckets.length - 1; i >= 0; i--) if (!buckets[i].length) buckets.splice(i, 1);
    }
    return chosen;
  }
  function setup(c) {
    start(c === 'Mixed' ? 'Mixed Grammar Challenge' : 'Practise ' + c);
    const pool = bank.filter((q) => c === 'Mixed' || q.category === c);
    const notice = el('p', { role: 'alert' });
    const clozeSize = c === 'Cloze' ? ' • Complete passages only. Choose a multiple of ten.' : '';
    const timed = box(
      el('h2', {}, 'Timed Challenge'),
      text('Practice only · +1 correct, −⅓ wrong, 0 skipped. Two extra minutes per passage.'),
    );
    const launch = (rows, n, min, penalty, mixed) => {
      const set = selectSet(rows, n, mixed);
      if (!n || set.length !== n) {
        notice.textContent =
          'Cannot form this set from ' +
          rows.length +
          ' eligible questions. Choose a smaller size or adjust filters. Each passage needs ten places.';
        notice.scrollIntoView({ block: 'nearest' });
        return;
      }
      const groups = categories
        .map((name) => ({ name, ids: set.filter((q) => q.category === name).map((q) => q.id) }))
        .filter((g) => g.ids.length);
      const id = 'egm-' + Date.now();
      const durationMin = min ? min + set.filter((q) => q.blank === 1).length * 2 : 0;
      const grammar = {
        groups,
        id,
        title: (mixed ? 'Mixed' : groups.map((g) => g.name).join(' + ')) + ' · ' + n,
        subject: title,
        paperSubject: title,
        exam: title,
        file: 'grammar:' + id,
        correctMark: 1,
        negativeMark: penalty,
        durationMin,
        questionCount: n,
      };
      App.savePaperState(id, {
        grammar,
        status: 'in_progress',
        answers: {},
        marked: [],
        visited: [],
        currentQuestion: 0,
        startedAt: new Date().toISOString(),
        totalQuestions: n,
        attempts: [],
      });
      if (!App.getPaperState(id)?.grammar) {
        notice.textContent = 'Browser storage is full or unavailable. Your test could not be saved.';
        notice.scrollIntoView({ block: 'nearest' });
        return;
      }
      location.href = 'test.html?paper=' + id;
    };
    for (const [size, min] of [
      [10, 7],
      [25, 15],
      [50, 30],
      [100, 60],
    ]) {
      if ((c === 'Mixed' && size === 10) || (c === 'Cloze' && size === 25)) continue;
      const b = button(
        size +
          ' · ' +
          (c === 'Cloze' ? min + size / 5 : min) +
          ' min' +
          (c === 'Cloze' ? ' incl. reading' : ''),
        () => launch(pool, size, min, 1 / 3, c === 'Mixed'),
      );
      b.disabled = size > pool.length;
      timed.append(b);
    }
    const checks = categories.map((name) =>
      Object.assign(el('input', { type: 'checkbox', value: name }), { checked: c === 'Mixed' || c === name }),
    );
    const select = (items) => el('select', {}, ...items.map((x) => el('option', {}, x)));
    const topic = select(['All rules']);
    function refreshTopics() {
      const active = checks.filter((check) => check.checked).map((check) => check.value);
      const topics = new Set(bank.filter((q) => active.includes(q.category)).map((q) => q.topic));
      const previous = topic.value;
      topic.replaceChildren(...['All rules', ...topics].map((name) => el('option', {}, name)));
      if (topics.has(previous)) topic.value = previous;
    }
    checks.forEach((check) => (check.onchange = refreshTopics));
    refreshTopics();
    const level = select(['All levels', 'Basic', 'Moderate', 'Hard', 'Very Hard']);
    const count = el('input', { type: 'number', min: 1, max: 100, value: Math.min(pool.length, 10) });
    const minutes = el('input', { type: 'number', min: 0, max: 240, value: 0 });
    const negative = el('input', { type: 'checkbox', checked: '' });
    const field = (label, input) => el('label', {}, label + ' ', input);
    const form = el(
      'form',
      {
        onsubmit: (event) => {
          event.preventDefault();
          const names = checks.filter((x) => x.checked).map((x) => x.value);
          const rows = complete(
            bank.filter(
              (q) =>
                names.includes(q.category) &&
                (!topic.selectedIndex || topic.value === q.topic) &&
                (!level.selectedIndex || level.value === q.difficulty),
            ),
          );
          const all = names.length === categories.length && !topic.selectedIndex && !level.selectedIndex;
          launch(rows, +count.value, +minutes.value, negative.checked ? 1 / 3 : 0, all && +count.value >= 16);
        },
      },
      ...checks.map((x) => field(x.value, x)),
      el('br'),
      field('Subtopic', topic),
      field('Difficulty', level),
      field('Questions', count),
      field('Minutes (0 for untimed)', minutes),
      field('−⅓ per error', negative),
      text('A matching blank includes its entire passage, including other levels and rules.'),
      el('button', { className: 'btn btn-primary' }, 'Start custom test'),
    );
    const { rows, rules: progress } = stats();
    const next = pool.findIndex((q) => !rows[q.id]);

    const weakItems = pool.filter(
      (q) =>
        (rows[q.id]?.errorDate && !mastered(rows[q.id])) ||
        (progress[q.ruleId] && !mastered(progress[q.ruleId])),
    );
    const extras = el(
      'div',
      {},
      button('Mistake Notebook', () => mistakes(c)),
    );
    if (weakItems.length) extras.append(button('Weak Topic Practice', () => learn(complete(weakItems))));
    root.append(
      box(
        text(pool.length + ' questions available' + clozeSize),
        button('Instant Learning', () => learn(pool), true),
        next > 0 ? button('Continue Practice', () => learn(pool, next)) : null,
      ),
      timed,
      notice,
      box(el('h2', {}, 'Custom Test'), form),
      extras,
    );
  }
  window.addEventListener('pageshow', (event) => {
    if (event.persisted) location.reload();
  });
  if (location.hash === '#mistakes') mistakes();
  else home();
})().catch((error) => App.showToast(error.message, 'error'));
