// Optional local regression suite. With Playwright and Chrome installed, serve the
// repository at localhost:4173 and run node tests/grammar-browser.cjs.
// Only the disposable browser context's local storage is changed.
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch({ channel: process.env.CHROME_CHANNEL || 'chrome' });
  try {
    const p = await browser.newPage({ baseURL: process.env.SITE_URL || 'http://127.0.0.1:4173' });
    p.setDefaultTimeout(15000);
    const errors = [];
    p.on('pageerror', (e) => errors.push(e.message));
    p.on('console', (m) => {
      if (m.type() === 'error' && !m.text().includes('ERR_')) console.log(m.text().slice(0, 200));
    });
    await p.route('https://**/*', (r) => r.abort());
    const click = (t) => p.getByText(t, { exact: true }).first().click();
    const open = (t) => p.locator('#grammar .grid section').filter({ hasText: t }).locator('button').click();
    const log = async () => {
      if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) throw Error('overflow');
      console.log(
        p.url(),
        await p.evaluate(() => [
          document.documentElement.scrollWidth,
          innerWidth,
          document.querySelector('#timer')?.textContent,
        ]),
      );
    };
    await p.goto('/index.html');
    await log();
    await p.click('#grammar-card a');
    await open('Practise Tenses');
    await click('Instant Learning');
    await p.locator('.answers button').first().click();
    await click('Next question →');
    await click('← Grammar home');
    if (await p.evaluate(() => Object.values(App.loadStore()).some((s) => s.grammar)))
      throw Error('practice leaked');
    await open('Mixed Grammar');
    await click('25 · 15 min');
    await p.waitForSelector('.option-item');
    const answers = await p.evaluate(async () => {
      const s = App.getPaperState(App.getParam('paper'));
      return App.flattenQuestions(await App.loadPaper(s.grammar.file)).map((q) => q.answer);
    });
    await p
      .locator('.option-item')
      .nth((answers[0] + 1) % 4)
      .click();
    await p.click('#btn-next');
    await p.locator('.option-item').nth(answers[1]).click();
    await log();
    await p.click('#btn-submit');
    await p.click('#modal-confirm');
    await p.waitForURL('**/result.html*');
    await p.waitForSelector('.result-stat');
    await log();
    const result = await p.evaluate(() => App.getPaperState(App.getParam('paper')));
    console.log(
      result.score,
      result.penalty,
      result.accuracy,
      result.unattempted,
      result.grammar.groups.length,
    );
    if (
      result.score !== 0.67 ||
      result.penalty !== 0.33 ||
      result.accuracy !== 50 ||
      result.unattempted !== 23 ||
      result.grammar.groups.length !== 7
    )
      throw Error('score');
    const totals = await p.evaluate(() => LakshyaReport.collectCumulative([]).totals);
    console.log('report', totals);
    if (totals.questionsAttempted !== 2 || totals.correct !== 1 || totals.incorrect !== 1)
      throw Error('report totals');
    await Promise.all([p.waitForEvent('download'), click('📄 Download Result PDF')]);
    console.log('individual pdf');
    await Promise.all([p.waitForEvent('download'), p.goto('/download-result.html')]);
    console.log('cumulative pdf');
    await p.goto('/performance-overview.html');
    await p.waitForFunction(() => document.body.innerText.includes('English Grammar Mastery'));
    await p.setViewportSize({ width: 375, height: 812 });
    await p.goto('/grammar.html');
    await open('Mistake Notebook');
    await click('Retry');
    await p.waitForSelector('.answers');
    await click('← Grammar home');
    await open('Weak Topic Practice');
    await p.waitForSelector('.answers');
    await click('← Grammar home');
    await open('Grammar Rulebook');
    await p.locator('summary').first().click();
    await click('Practise this rule');
    await p.waitForSelector('.answers');
    await click('← Grammar home');
    await p.click('#theme-toggle');
    await open('Practise Cloze');
    await log();
    await click('Start custom test');
    await p.waitForSelector('.cgcat-passage');
    await log();
    for (let i = 1; i <= 10; i++) {
      await p.waitForFunction((n) => document.querySelector('#q-text').textContent.includes('Blank ' + n), i);
      if (i < 10) await p.click('#btn-next-sticky');
    }
    console.log('ordered cloze');
    await p.goto('/grammar.html');
    for (const cat of ['Tenses', 'Voice', 'Narration', 'Verbs', 'Modals', 'Prepositions', 'Cloze Tests']) {
      await open('Practise ' + cat);
      await click('Instant Learning');
      await p.waitForSelector('.answers');
      if ((await p.locator('.answers button').count()) !== 4) throw Error('answer options');
      await log();
      await click('← Grammar home');
    }
    console.log('7 categories OK');
    await p.goto('/grammar.html');
    await open('Grammar Rulebook');
    await log();
    const ruleButtons = p.locator('table button');
    const n = await ruleButtons.count();
    for (let j = 0; j < n; j++) {
      await ruleButtons.nth(j).evaluate((b) => b.click());
      await p.waitForSelector('.answers');
      await p.getByText('← Grammar home').evaluate((b) => b.click());
      await p
        .locator('#grammar .grid section')
        .filter({ hasText: 'Grammar Rulebook' })
        .locator('button')
        .evaluate((b) => b.click());
    }
    console.log(n, 'rule links');
    await click('← Grammar home');
    await open('Practise Tenses');
    await click('10 · 7 min');
    await p.waitForSelector('.option-item');
    await p.evaluate(() => {
      const id = App.getParam('paper'),
        state = App.getPaperState(id);
      state.startedAt = new Date(Date.now() - 421000).toISOString();
      App.savePaperState(id, state);
    });
    await p.reload();
    await p.waitForURL('**/result.html*');
    await p.waitForSelector('.result-stat');
    const time = await p.evaluate(() => App.getPaperState(App.getParam('paper')).timeTakenSec);
    if (time !== 420) throw Error('timer');
    console.log('expired', time);
    await p.goto('/grammar.html');
    await open('Practise Modals');
    await p.locator('form input[type=number]').first().fill('3');
    await p.locator('form select').last().selectOption({ label: 'Hard' });
    await p.locator('form input[type=checkbox]').last().uncheck();
    await click('Start custom test');
    await p.waitForSelector('.option-item');
    const cfg = await p.evaluate(async () => {
      const s = App.getPaperState(App.getParam('paper'));
      const qs = App.flattenQuestions(await App.loadPaper(s.grammar.file));
      return [
        s.grammar.negativeMark,
        qs.length,
        qs.every((q) => q.difficulty === 'Hard' && q.category === 'Modals'),
      ];
    });
    if (String(cfg) !== '0,3,true') throw Error('filters');
    console.log('filtered custom, no penalty', cfg);
    for (const size of [50, 100]) {
      await p.goto('/grammar.html');
      await open('Mixed Grammar');
      await click(size + ' · ' + size * 0.6 + ' min');
      await p.waitForSelector('.option-item');
      const valid = await p.evaluate(async (n) => {
        const s = App.getPaperState(App.getParam('paper'));
        const qs = App.flattenQuestions(await App.loadPaper(s.grammar.file));
        const blanks = qs.filter((q) => q.passage);
        return (
          new Set(qs.map((q) => q.id)).size === n &&
          s.grammar.groups.length === 7 &&
          blanks.length >= 10 &&
          blanks.length % 10 === 0 &&
          blanks.every((q, i) => q.blank === 1 + (i % 10) && q.passageId === blanks[i - (i % 10)].passageId)
        );
      }, size);
      if (!valid) throw Error('mixed');
      console.log(size, 'mixed test OK');
    }
    await p.goto('/index.html');
    await p.waitForFunction(() =>
      document.querySelector('#grammar-progress').textContent.includes('1850 unique questions'),
    );
    await log();
    if (errors.length) throw Error(errors.join(' '));
  } finally {
    await browser.close();
  }
})();
