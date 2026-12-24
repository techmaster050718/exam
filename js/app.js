/**
 * js/app.js
 * Shared helpers: storage, scoring, paper loading, theme, utilities.
 * Uses a simple IIFE module pattern exposed on window.App.
 */
(function () {
  'use strict';

  const startupSplash = document.getElementById('startup-splash');
  const startupStartedAt = performance.now();
  const startupMinimumDuration = 780;
  let startupFinished = false;
  let startupFallbackTimer;

  if (startupSplash) {
    startupSplash.querySelectorAll('img').forEach((image) => {
      image.addEventListener('error', () => {
        image.hidden = true;
        console.warn(`Startup splash asset failed to load: ${image.getAttribute('src')}`);
      }, { once: true });
    });
    startupFallbackTimer = window.setTimeout(finishStartup, 4500);
  }

  function finishStartup() {
    if (!startupSplash || startupFinished) return;
    startupFinished = true;
    window.clearTimeout(startupFallbackTimer);
    const remaining = Math.max(0, startupMinimumDuration - (performance.now() - startupStartedAt));
    window.setTimeout(() => {
      document.body.classList.remove('startup-pending');
      startupSplash.classList.add('is-dismissed');
      window.setTimeout(() => startupSplash.remove(), 520);
    }, remaining);
  }

  /* ── Storage Key ────────────────────────────────────────── */
  const STORAGE_KEY = 'ibps_mocktest_v1';
  const THEME_KEY   = 'ibps_mocktest_theme';
  const LANGUAGE_MODE_KEY = 'ibps_mocktest_language_mode';
  const LANGUAGE_MODE_EVENT = 'app:language-mode-change';
  const LANGUAGE_MODES = ['hi', 'en', 'both'];
  const SIGNATURE_TEXT = 'OWNED AND MANAGED BY ABHAY OJHA';

  function createSignatureMarquee() {
    const marquee = document.createElement('div');
    marquee.className = 'signature-marquee';
    marquee.setAttribute('aria-hidden', 'true');

    const track = document.createElement('div');
    track.className = 'signature-marquee-track';
    for (let groupIndex = 0; groupIndex < 2; groupIndex++) {
      const group = document.createElement('div');
      group.className = 'signature-marquee-group';
      for (let messageIndex = 0; messageIndex < 6; messageIndex++) {
        const message = document.createElement('span');
        message.className = 'signature-marquee-message';
        message.textContent = SIGNATURE_TEXT;
        group.appendChild(message);
      }
      track.appendChild(group);
    }
    marquee.appendChild(track);
    return marquee;
  }

  function setSignatureFooter(footer, preservedChildren = []) {
    footer.removeAttribute('style');
    footer.classList.add('signature-footer');
    footer.setAttribute('aria-label', SIGNATURE_TEXT);
    footer.replaceChildren(createSignatureMarquee(), ...preservedChildren);
    if (footer.classList.contains('home-footer')) {
      document.body.classList.add('has-fixed-signature-footer');
      const reserveFooterSpace = () => {
        document.documentElement.style.setProperty(
          '--home-signature-footer-space',
          `${footer.getBoundingClientRect().height}px`
        );
      };
      new ResizeObserver(reserveFooterSpace).observe(footer);
      requestAnimationFrame(reserveFooterSpace);
    }
  }

  document.querySelectorAll('[data-site-footer]').forEach((footer) => setSignatureFooter(footer));
  if (!document.querySelector('[data-site-footer]') && !document.querySelector('#app')) {
    const footer = document.createElement('footer');
    setSignatureFooter(footer);
    document.body.appendChild(footer);
  }

  /* ── Storage Helpers ────────────────────────────────────── */
  function loadStore() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      return raw ? JSON.parse(raw) : {};
    } catch {
      return {};
    }
  }

  function saveStore(store) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
    } catch (e) {
      console.warn('localStorage write failed:', e);
    }
  }

  function getPaperState(paperId) {
    const store = loadStore();
    return store[paperId] || null;
  }

  function savePaperState(paperId, state) {
    const store = loadStore();
    store[paperId] = state;
    saveStore(store);
  }

  function clearPaperState(paperId) {
    const store = loadStore();
    delete store[paperId];
    saveStore(store);
  }

  function resetAll() {
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem(THEME_KEY);
    localStorage.removeItem(LANGUAGE_MODE_KEY);
  }

  /* ── Paper Loader ───────────────────────────────────────── */
  async function loadPapersList() {
    return await fetchJSON('data/papers.json');
  }

  async function loadSubjects() { return await fetchJSON('data/subjects.json'); }
  async function loadAnswerKey(filePath) { return await fetchJSON(filePath); }

  function mergeAnswerKey(paperData, answerKey) {
    if (!answerKey || !Array.isArray(answerKey.answers) || !paperData?.sections) return;
    const byId = new Map(answerKey.answers.map((entry) => [entry.id, entry]));
    paperData.sections.forEach((section) => {
      section.questions.forEach((question) => {
        const entry = byId.get(question.id);
        if (!entry) return;
        const optionIndex = { A: 0, B: 1, C: 2, D: 3, E: 4 }[entry.correct_answer];
        question.answer = optionIndex;
        question.explanation = entry.explanation;
      });
    });
  }
  async function loadSite() { return await fetchJSON('data/site.json'); }

  async function applyBranding() {
    const site = await loadSite();
    document.querySelectorAll('[data-site-name]').forEach((el) => { el.textContent = site.name; });
    document.querySelectorAll('[data-site-tagline]').forEach((el) => { el.textContent = site.tagline; });
    const prefix = document.body.dataset.pageTitle;
    document.title = prefix ? `${prefix} – ${site.name}` : site.name;
    return site;
  }

  function normaliseSubjects(subjects, papers) {
    const listed = Array.isArray(subjects) ? subjects : [];
    const ids = new Set(listed.map((s) => s.id));
    if (papers.some((p) => !p.subject || !ids.has(p.subject))) {
      listed.push({ id: 'general', title: 'General', description: 'General practice papers', icon: '📚' });
    }
    return listed;
  }

  function subjectIdFor(paper, subjects) {
    return paper.subject && subjects.some((s) => s.id === paper.subject) ? paper.subject : 'general';
  }

  async function loadPaper(filePath) {
    return await fetchJSON(filePath);
  }

  async function fetchJSON(url) {
    let response;
    try {
      const separator = url.includes('?') ? '&' : '?';
      response = await fetch(`${url}${separator}v=${Date.now()}`, { cache: 'no-store' });
    } catch (err) {
      throw new FetchError(
        `Could not load "${url}".\n\nThis site uses fetch() which requires a local server on file:// URLs.\n\nPlease open this project with VS Code Live Server or run:\n  python -m http.server\nthen visit http://localhost:8000`,
        err
      );
    }
    if (!response.ok) {
      throw new FetchError(`HTTP ${response.status} loading "${url}"`, null);
    }
    return response.json();
  }

  class FetchError extends Error {
    constructor(msg, cause) {
      super(msg);
      this.name = 'FetchError';
      this.cause = cause;
    }
  }

  /* ── Question Flattening ────────────────────────────────── */
  /**
   * Returns flat array of question objects each with extra fields:
   * { sectionName, sectionIndex, localIndex, globalIndex, q, options, answer }
   */
  function flattenQuestions(paperData) {
    const flat = [];
    let globalIdx = 0;
    paperData.sections.forEach((section, sectionIndex) => {
      section.questions.forEach((q, localIndex) => {
        flat.push({
          ...q,
          type: q.type || 'MCQ',
          sectionName: section.name,
          sectionIndex,
          localIndex,
          globalIndex: globalIdx++,
        });
      });
    });
    return flat;
  }

  function filterQuestionSections(paperData, sectionIndex, topic) {
    const selectedSection = sectionIndex === null || sectionIndex === undefined || sectionIndex === ''
      ? null
      : Number(sectionIndex);
    const selectedTopic = typeof topic === 'string' && topic ? topic : null;
    return {
      ...paperData,
      sections: paperData.sections
        .map((section, index) => ({
          ...section,
          questions: section.questions.filter((question) =>
            (selectedSection === null || index === selectedSection) &&
            (selectedTopic === null || question.topic === selectedTopic)
          ),
        }))
        .filter((section) => section.questions.length > 0),
    };
  }

  function getPracticeStateKey(paperId, sectionIndex, topic, timed) {
    if (sectionIndex === null && !topic && !timed) return paperId;
    return `${paperId}::${sectionIndex ?? 'all'}::${topic || 'all'}::${timed ? 'timed' : 'practice'}`;
  }

  function svgNode(tag, attrs = {}) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    Object.entries(attrs).forEach(([name, value]) => node.setAttribute(name, String(value)));
    return node;
  }

  function renderOirFigure(group, token, size) {
    const prefix = token.slice(0, 1);
    const variant = Number(token.slice(1)) || 0;
    const center = size / 2;
    const add = (tag, attrs) => {
      const shape = svgNode(tag, attrs);
      group.appendChild(shape);
      return shape;
    };
    const polygon = (sides, filled = false, rotation = -90) => {
      const radius = size * 0.32;
      const points = Array.from({ length: sides }, (_, index) => {
        const angle = ((rotation + index * 360 / sides) * Math.PI) / 180;
        return `${center + radius * Math.cos(angle)},${center + radius * Math.sin(angle)}`;
      }).join(' ');
      add('polygon', {
        points,
        fill: filled ? 'currentColor' : 'none',
        stroke: 'currentColor',
        'stroke-width': 2.5,
        'stroke-linejoin': 'round',
      });
    };
    const markerPositions = [
      [center - size * 0.15, center - size * 0.15],
      [center + size * 0.15, center - size * 0.15],
      [center + size * 0.15, center + size * 0.15],
      [center - size * 0.15, center + size * 0.15],
    ];
    const marker = (point) => add('circle', {
      cx: point[0], cy: point[1], r: 3.5, fill: 'currentColor',
    });

    if (prefix === 'A') {
      const directions = [[0, -1], [1, 0], [0, 1], [-1, 0]];
      const [dx, dy] = directions[variant % 4];
      const startX = center - dx * size * 0.2;
      const startY = center - dy * size * 0.2;
      const endX = center + dx * size * 0.22;
      const endY = center + dy * size * 0.22;
      add('line', { x1: startX, y1: startY, x2: endX, y2: endY, stroke: 'currentColor', 'stroke-width': 3 });
      add('polygon', {
        points: dx === 0
          ? `${endX},${endY + dy * 6} ${endX - 6},${endY - dy * 5} ${endX + 6},${endY - dy * 5}`
          : `${endX + dx * 6},${endY} ${endX - dx * 5},${endY - 6} ${endX - dx * 5},${endY + 6}`,
        fill: 'currentColor',
      });
    } else if (prefix === 'S') {
      add('rect', {
        x: size * 0.18, y: size * 0.18, width: size * 0.64, height: size * 0.64,
        fill: 'none', stroke: 'currentColor', 'stroke-width': 2.5,
      });
      marker(markerPositions[variant % 4]);
    } else if (prefix === 'C') {
      add('circle', {
        cx: center, cy: center, r: size * 0.31,
        fill: 'none', stroke: 'currentColor', 'stroke-width': 2.5,
      });
      const positions = [[center, center - size * 0.16], [center + size * 0.16, center], [center, center + size * 0.16], [center - size * 0.16, center]];
      marker(positions[variant % 4]);
    } else if (prefix === 'T' || prefix === 'U' || prefix === 'F') {
      const rotation = -90 + (variant % 4) * 90;
      polygon(3, prefix === 'F', rotation);
    } else if (prefix === 'D') {
      const directions = [
        [0.2, -0.2], [0.2, 0.2], [-0.2, 0.2], [-0.2, -0.2],
      ];
      const [dx, dy] = directions[variant % 4];
      const startX = center - dx * size;
      const startY = center - dy * size;
      const endX = center + dx * size;
      const endY = center + dy * size;
      add('line', { x1: startX, y1: startY, x2: endX, y2: endY, stroke: 'currentColor', 'stroke-width': 3 });
      add('polygon', {
        points: `${endX},${endY} ${endX - dx * 7 - dy * 4},${endY - dy * 7 + dx * 4} ${endX - dx * 7 + dy * 4},${endY - dy * 7 - dx * 4}`,
        fill: 'currentColor',
      });
    } else if (prefix === 'L') {
      polygon(Math.min(3 + variant, 8));
    } else if (prefix === 'X') {
      const lineCount = Math.min(variant, 6);
      for (let index = 0; index < lineCount; index++) {
        const angle = (index * Math.PI) / lineCount;
        const dx = Math.cos(angle) * size * 0.3;
        const dy = Math.sin(angle) * size * 0.3;
        add('line', {
          x1: center - dx, y1: center - dy, x2: center + dx, y2: center + dy,
          stroke: 'currentColor', 'stroke-width': 2.5,
        });
      }
    } else if (token.startsWith('PF')) {
      const pattern = token.slice(2);
      const foldedTwice = pattern.startsWith('2');
      const paperX = size * 0.24;
      const paperY = size * (foldedTwice ? 0.24 : 0.13);
      const paperWidth = size * 0.52;
      const paperHeight = size * (foldedTwice ? 0.52 : 0.74);
      add('rect', {
        x: paperX, y: paperY, width: paperWidth, height: paperHeight,
        fill: 'none', stroke: 'currentColor', 'stroke-width': 2,
      });
      add('line', {
        x1: center, y1: paperY, x2: center, y2: paperY + paperHeight,
        stroke: 'currentColor', 'stroke-width': 1.5, 'stroke-dasharray': '3 3',
      });
      if (foldedTwice) {
        add('line', {
          x1: paperX, y1: center, x2: paperX + paperWidth, y2: center,
          stroke: 'currentColor', 'stroke-width': 1.5, 'stroke-dasharray': '3 3',
        });
      }
      const holes = pattern === '12'
        ? [[0.38, 0.36], [0.62, 0.64]]
        : [[pattern === '1C' ? 0.5 : 0.62, pattern === '1C' ? 0.5 : 0.38]];
      holes.forEach(([hx, hy]) => add('circle', {
        cx: size * hx, cy: size * hy, r: 3, fill: 'currentColor',
      }));
    } else if (token.startsWith('PO')) {
      const count = Number(token.slice(2)) || 1;
      add('rect', {
        x: size * 0.12, y: size * 0.12, width: size * 0.76, height: size * 0.76,
        fill: 'none', stroke: 'currentColor', 'stroke-width': 2,
      });
      const layouts = {
        1: [[0.5, 0.5]],
        2: [[0.35, 0.5], [0.65, 0.5]],
        3: [[0.3, 0.3], [0.7, 0.3], [0.5, 0.7]],
        4: [[0.35, 0.35], [0.65, 0.35], [0.35, 0.65], [0.65, 0.65]],
      };
      (layouts[count] || layouts[1]).forEach(([hx, hy]) => add('circle', {
        cx: size * hx, cy: size * hy, r: 3, fill: 'currentColor',
      }));
    } else if (/^E[TSDF]/.test(token)) {
      const kind = token[1];
      const variant = Number(token.slice(2)) || 0;
      add('rect', {
        x: size * 0.08, y: size * 0.08, width: size * 0.84, height: size * 0.84,
        fill: 'none', stroke: 'currentColor', 'stroke-width': 1.5,
      });
      if (kind === 'T') {
        add('path', {
          d: variant === 0 ? 'M 12 38 L 32 8 L 52 38 Z M 22 38 L 32 23 L 42 38 Z' : variant === 1
            ? 'M 12 38 L 32 8 L 52 38 M 12 38 L 42 38'
            : variant === 2 ? 'M 12 10 L 52 10 L 32 38 Z' : 'M 12 10 L 32 38 L 52 10',
          fill: 'none', stroke: 'currentColor', 'stroke-width': 2.4, transform: `scale(${size / 64})`,
        });
        return;
      }
      if (kind === 'D') {
        const paths = ['M 12 40 L 40 12', 'M 12 12 L 40 40', 'M 12 32 L 48 32', 'M 32 12 L 32 48'];
        add('path', {
          d: paths[variant % paths.length], fill: 'none', stroke: 'currentColor', 'stroke-width': 3,
          transform: `scale(${size / 64})`,
        });
        if (variant === 1) {
          add('path', {
            d: 'M 40 40 L 31 37 L 37 31 Z',
            fill: 'currentColor',
            transform: `scale(${size / 64})`,
          });
        }
        return;
      }
      if (kind === 'S') {
        add('rect', {
          x: size * 0.24, y: size * 0.24, width: size * 0.52, height: size * 0.52,
          fill: 'none', stroke: 'currentColor', 'stroke-width': 2,
        });
        marker(markerPositions[variant % 4]);
        add('path', {
          d: variant === 0 ? 'M 10 10 L 54 54' : variant === 1
            ? 'M 10 54 L 54 10' : variant === 2 ? 'M 10 32 L 54 32' : 'M 32 10 L 32 54',
          fill: 'none', stroke: 'currentColor', 'stroke-width': 1.4,
        });
        return;
      }
      polygon(3, true, -90 + variant * 90);
    } else {
      add('circle', { cx: center, cy: center, r: size * 0.27, fill: 'none', stroke: 'currentColor', 'stroke-width': 2.5 });
    }
  }

  function renderOirVisual(question) {
    if (!question?.visual && !Array.isArray(question?.optionVisuals)) return null;
    const svg = svgNode('svg', {
      class: 'oir-visual-svg',
      viewBox: '0 0 640 174',
      role: 'img',
      'aria-label': 'Question figure followed by four visual answer choices',
    });
    const groups = [];
    if (question.visual) {
      const visual = String(question.visual);
      if (visual.includes('>')) {
        const items = [];
        visual.split(';').forEach((relation, index) => {
          const [left, right] = relation.split('>').map((token) => token.trim());
          if (index) items.push({ text: '::' });
          if (left) items.push({ token: left });
          if (right !== undefined) {
            items.push({ text: '→' });
            items.push(right === '?' ? { placeholder: true } : { token: right });
          }
        });
        groups.push({ label: 'Question figure', items });
      } else {
        groups.push({
          label: 'Question figure',
          items: visual.split(',').map((token) => ({ token: token.trim() })).filter((item) => item.token),
        });
      }
    }
    const choices = Array.isArray(question.optionVisuals) ? question.optionVisuals : [];
    if (choices.length) groups.push({
      label: 'Answer figures',
      items: choices.map((token) => ({ token: String(token) })),
    });

    let y = 8;
    groups.forEach((row) => {
      const cellWidth = 72;
      const gap = 12;
      const widths = row.items.map((item) => item.token || item.placeholder ? cellWidth : 24);
      const rowWidth = widths.reduce((total, width) => total + width, 0) + Math.max(0, widths.length - 1) * gap;
      const startX = Math.max(8, (640 - rowWidth) / 2);
      const title = svgNode('text', { x: 12, y: y + 12, class: 'oir-visual-caption' });
      title.textContent = row.label;
      svg.appendChild(title);
      const itemY = y + 21;
      let x = startX;
      let figureIndex = 0;
      row.items.forEach((item, index) => {
        const width = widths[index];
        if (item.text) {
          const separator = svgNode('text', {
            x: x + width / 2,
            y: itemY + 36,
            'text-anchor': 'middle',
            class: 'oir-visual-separator',
          });
          separator.textContent = item.text;
          svg.appendChild(separator);
          x += width + gap;
          return;
        }
        svg.appendChild(svgNode('rect', {
          x, y: itemY, width, height: 58, rx: 8, class: 'oir-visual-cell',
        }));
        if (item.placeholder) {
          const placeholder = svgNode('text', {
            x: x + width / 2,
            y: itemY + 38,
            'text-anchor': 'middle',
            class: 'oir-visual-placeholder',
          });
          placeholder.textContent = '?';
          svg.appendChild(placeholder);
        } else {
          const figure = svgNode('g', {
            transform: `translate(${x + 15},${itemY + 4})`,
            class: 'oir-visual-figure',
          });
          renderOirFigure(figure, item.token, 42);
          svg.appendChild(figure);
        }
        const label = svgNode('text', {
          x: x + width / 2, y: itemY + 75, 'text-anchor': 'middle', class: 'oir-visual-option-label',
        });
        label.textContent = row.label === 'Answer figures'
          ? String.fromCharCode(65 + figureIndex)
          : item.placeholder ? '' : String(figureIndex + 1);
        svg.appendChild(label);
        figureIndex++;
        x += width + gap;
      });
      y += 96;
    });
    svg.setAttribute('viewBox', `0 0 640 ${Math.max(110, y + 12)}`);
    const wrapper = el('div', { className: 'oir-visual', 'aria-label': 'OIR visual reasoning diagram' });
    wrapper.appendChild(svg);
    return wrapper;
  }

  function getQuestionSearchText(question, paperMeta = {}) {
    const values = [
      question.q,
      question.options,
      question.sectionName,
      question.exam,
      question.subject,
      question.topic,
      question.year,
      question.shift,
      question.sourceType,
      question.sourceName,
      question.abbreviation,
      question.fullForm,
      question.sector,
      question.subsector,
      question.difficulty,
      paperMeta.title,
      paperMeta.subtitle,
      paperMeta.subject,
    ];
    return values.flat(Infinity).flatMap((value) => {
      if (typeof value === 'string' || typeof value === 'number') return [String(value)];
      if (value && typeof value === 'object') return Object.values(value).filter((entry) => typeof entry === 'string');
      return [];
    }).join(' ').toLocaleLowerCase();
  }

  function questionVisibilityKey(question, paperMeta = {}) {
    function normalise(value) {
      if (typeof value === 'string') {
        return value.normalize('NFKC')
          .toLocaleLowerCase()
          .replace(/[‘’]/g, "'")
          .replace(/[“”]/g, '"')
          .replace(/[\u2010-\u2015]/g, '-')
          .replace(/\s*\((?:choose the correct option|सही विकल्प चुनिए)\)\s*$/i, '')
          .replace(/\s+([,.;:!?])/g, '$1')
          .replace(/[.?!]+$/g, '')
          .replace(/\s+/g, ' ')
          .trim();
      }
      if (Array.isArray(value)) return value.map(normalise);
      if (value && typeof value === 'object') {
        return Object.keys(value).sort().reduce((result, key) => {
          result[key] = normalise(value[key]);
          return result;
        }, {});
      }
      return value ?? null;
    }

    return JSON.stringify([
      paperMeta.subject || question.subject || '',
      normalise(question.q),
      normalise(question.options || []),
    ]);
  }

  function filterGeneralQuestionPool(indexedQuestions) {
    const pyqTypes = new Set([
      'OFFICIAL_PYQ',
      'MEMORY_BASED_PYQ',
      'MEMORY_BASED_PAPER',
      'PYQ',
      'REAL_PYQ',
    ]);
    const isPyq = ({ paper, question }) => [
      question.sourceType,
      question.source_type,
      question.sourceLabel,
      question.source_label,
      question.category,
      question.source?.type,
      question.source?.sourceType,
      question.source?.source_type,
      question.source?.label,
      question.source?.source_label,
      paper.paperType,
      paper.sourceType,
      paper.source_type,
      paper.sourceLabel,
      paper.source_label,
      paper.category,
      paper.source?.type,
      paper.source?.sourceType,
      paper.source?.source_type,
      paper.source?.label,
      paper.source?.source_label,
    ].some((type) => pyqTypes.has(String(type || '').trim().toUpperCase()));
    const pyqKeys = new Set(
      indexedQuestions
        .filter(isPyq)
        .map(({ paper, question }) => questionVisibilityKey(question, paper))
    );

    return indexedQuestions.filter(({ paper, question }) =>
      !isPyq({ paper, question }) &&
      !pyqKeys.has(questionVisibilityKey(question, paper))
    );
  }

  /* ── Scoring ────────────────────────────────────────────── */
  function isAnswerCorrect(question, chosen) {
    if (chosen === undefined || chosen === null || chosen === '') return false;
    if (question.answer === undefined || question.answer === null) return false;
    const type = question.type || 'MCQ';

    if (type === 'MSQ') {
      if (!Array.isArray(chosen) || !Array.isArray(question.answer)) return false;
      const selected = [...new Set(chosen.map(Number))].sort((a, b) => a - b);
      const expected = [...new Set(question.answer.map(Number))].sort((a, b) => a - b);
      return selected.length === expected.length && selected.every((value, index) => value === expected[index]);
    }

    if (type === 'NAT') {
      const value = Number(String(chosen).trim());
      const expected = Number(question.answer);
      if (!Number.isFinite(value) || !Number.isFinite(expected)) return false;
      const tolerance = Number(question.tolerance ?? 0);
      return Math.abs(value - expected) <= Math.max(tolerance, Number.EPSILON * Math.max(1, Math.abs(expected)) * 4);
    }

    return Number(chosen) === Number(question.answer);
  }

  function hasAnswer(answer) {
    return Array.isArray(answer) ? answer.length > 0 : answer !== undefined && answer !== null && answer !== '';
  }

  function computeScore(questions, answers, paperMeta) {
    const correctMark  = paperMeta.correctMark  ?? 1;
    const negativeMark = paperMeta.negativeMark ?? 0.25;
    const totalMark    = questions.reduce((total, question) => total + (question.marks ?? correctMark), 0);

    let correct = 0, wrong = 0, unattempted = 0;
    let score = 0, penalty = 0;

    questions.forEach((q) => {
      const chosen = answers[q.globalIndex] ?? answers[String(q.globalIndex)];
      const marks = q.marks ?? correctMark;
      if (!hasAnswer(chosen) || q.answer === null || q.answer === undefined) {
        unattempted++;
      } else if (isAnswerCorrect(q, chosen)) {
        correct++;
        score += marks;
      } else {
        wrong++;
        if ((q.type || 'MCQ') === 'MCQ') {
          const deduction = q.negativeMark ?? negativeMark;
          score -= deduction;
          penalty += deduction;
        }
      }
    });

    score = Math.round(score * 100) / 100;
    penalty = Math.round(penalty * 100) / 100;
    const percentage  = totalMark > 0 ? Math.round((score / totalMark) * 10000) / 100 : 0;
    const attempted   = correct + wrong;
    const accuracy    = attempted > 0 ? Math.round((correct / attempted) * 10000) / 100 : 0;

    return { score, totalMark, percentage, correct, wrong, unattempted, penalty, accuracy, attempted };
  }

  function computeSectionStats(questions, answers, paperMeta) {
    const correctMark  = paperMeta.correctMark  ?? 1;
    const negativeMark = paperMeta.negativeMark ?? 0.25;
    const sections = {};

    questions.forEach((q) => {
      const name = q.sectionName;
      if (!sections[name]) {
        sections[name] = { name, total: 0, correct: 0, wrong: 0, unattempted: 0, marks: 0 };
      }
      const s = sections[name];
      s.total++;
      const chosen = answers[q.globalIndex] ?? answers[String(q.globalIndex)];
      const marks = q.marks ?? correctMark;
      if (!hasAnswer(chosen) || q.answer === null || q.answer === undefined) {
        s.unattempted++;
      } else if (isAnswerCorrect(q, chosen)) {
        s.correct++;
        s.marks += marks;
      } else {
        s.wrong++;
        if ((q.type || 'MCQ') === 'MCQ') s.marks -= q.negativeMark ?? negativeMark;
      }
    });

    return Object.values(sections).map((s) => {
      const totalMarks = questions.filter((question) => question.sectionName === s.name)
        .reduce((total, question) => total + (question.marks ?? correctMark), 0);
      return {
        ...s,
        marks:      Math.round(s.marks * 100) / 100,
        totalMarks,
        attempted:  s.correct + s.wrong,
        percentage: totalMarks > 0
          ? Math.round((Math.max(s.marks, 0) / totalMarks) * 10000) / 100
          : 0,
      };
    });
  }

  /* ── Time Helpers ───────────────────────────────────────── */
  function formatTime(totalSeconds) {
    const s = Math.max(0, Math.round(totalSeconds));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    if (h > 0) return `${pad(h)}:${pad(m)}:${pad(sec)}`;
    return `${pad(m)}:${pad(sec)}`;
  }

  function pad(n) { return String(n).padStart(2, '0'); }

  function formatDuration(totalSeconds) {
    const s = Math.max(0, Math.round(totalSeconds));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    const parts = [];
    if (h) parts.push(`${h}h`);
    if (m) parts.push(`${m}m`);
    if (sec || !parts.length) parts.push(`${sec}s`);
    return parts.join(' ');
  }

  function formatDate(isoString) {
    if (!isoString) return '—';
    const d = new Date(isoString);
    return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) +
      ' ' + d.toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' });
  }

  /* ── Text Sanitisation & Rendering ─────────────────────── */
  /**
   * Safely renders question text. Escapes HTML, then converts:
   *   ^x or ^10 or ^(expr)  ->  <sup>...</sup>
   */
  function renderText(raw) {
    if (!raw) return '';
    // Escape HTML special characters
    const escaped = String(raw)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
    // Convert superscripts: ^(expression) or ^alphanumeric
    return escaped
      .replace(/\^\(([^)]+)\)/g, '<sup>$1</sup>')
      .replace(/\^([A-Za-z0-9]+)/g, '<sup>$1</sup>');
  }

  /* ── DOM Helpers ────────────────────────────────────────── */
  function qs(selector, parent = document) { return parent.querySelector(selector); }
  function qsa(selector, parent = document) { return [...parent.querySelectorAll(selector)]; }

  function el(tag, attrs = {}, ...children) {
    const elem = document.createElement(tag);
    Object.entries(attrs).forEach(([k, v]) => {
      if (k === 'className') elem.className = v;
      else if (k === 'dataset') Object.assign(elem.dataset, v);
      else if (k === 'style') Object.assign(elem.style, v);
      else if (k.startsWith('on')) elem.addEventListener(k.slice(2).toLowerCase(), v);
      else elem.setAttribute(k, v);
    });
    children.forEach((c) => {
      if (c === null || c === undefined) return;
      if (typeof c === 'string' || typeof c === 'number') {
        elem.appendChild(document.createTextNode(String(c)));
      } else {
        elem.appendChild(c);
      }
    });
    return elem;
  }

  function renderBilingualText(raw) {
    const wrapper = el('span', { className: 'bilingual-text' });
    if (typeof raw === 'string') {
      const source = el('span', { className: 'bilingual-line' },
        el('span', { className: 'bilingual-label' }, 'Source'),
        el('span', { className: 'bilingual-value' })
      );
      source.querySelector('.bilingual-value').innerHTML = renderText(raw);
      wrapper.classList.add('translation-pending');
      wrapper.append(
        source,
        el('span', { className: 'translation-status', role: 'note' }, 'Hindi + English translation pending')
      );
      return wrapper;
    }

    const hindi = typeof raw?.hi === 'string' && raw.hi.trim() ? raw.hi : null;
    const english = typeof raw?.en === 'string' && raw.en.trim() ? raw.en : null;
    const mode = getLanguageMode();
    const makeLine = (language, value, missing) => {
      const label = language === 'hi' ? 'हिंदी' : language === 'en' ? 'English' : 'Source';
      const line = el('span', { className: `bilingual-line${language === 'source' ? '' : ` language-${language}`}` },
        el('span', { className: 'bilingual-label' }, label),
        el('span', { className: value ? 'bilingual-value' : 'bilingual-value translation-missing' })
      );
      line.querySelector('.bilingual-value').innerHTML = renderText(value || missing);
      return line;
    };

    if (mode !== 'both') {
      const preferred = mode === 'hi' ? hindi : english;
      const fallbackLanguage = mode === 'hi' ? 'en' : 'hi';
      const fallback = fallbackLanguage === 'hi' ? hindi : english;
      const language = preferred ? mode : fallback ? fallbackLanguage : mode;
      const value = preferred || fallback;
      wrapper.appendChild(
        makeLine(language, value, mode === 'hi' ? 'हिंदी अनुवाद उपलब्ध नहीं' : 'English translation unavailable')
      );
      if (!preferred && value) wrapper.classList.add('language-fallback');
      if (!value) wrapper.classList.add('translation-pending');
      return wrapper;
    }

    [
      ['hi', hindi, 'हिंदी अनुवाद उपलब्ध नहीं'],
      ['en', english, 'English translation unavailable'],
    ].forEach(([language, value, missing]) => wrapper.appendChild(makeLine(language, value, missing)));
    if (!hindi || !english) wrapper.classList.add('translation-pending');
    return wrapper;
  }

  function showError(container, title, message, extra = '') {
    container.innerHTML = `
      <div class="error-screen">
        <div class="error-icon">⚠️</div>
        <div class="error-title">${title}</div>
        <div class="error-message">${message}</div>
        ${extra ? `<pre class="error-code">${extra}</pre>` : ''}
        <a href="index.html" class="btn btn-primary">← Back to Home</a>
      </div>`;
  }

  function showLoading(container, message = 'Loading…') {
    container.innerHTML = `
      <div class="loading-screen">
        <div class="spinner" role="status" aria-label="Loading"></div>
        <div class="loading-text">${message}</div>
      </div>`;
  }

  /* ── Toast ──────────────────────────────────────────────── */
  let toastContainer = null;
  function ensureToastContainer() {
    if (!toastContainer) {
      toastContainer = el('div', { className: 'toast-container', 'aria-live': 'polite' });
      document.body.appendChild(toastContainer);
    }
  }

  function showToast(message, type = '', duration = 2800) {
    ensureToastContainer();
    const t = el('div', { className: `toast ${type ? 'toast-' + type : ''}` });
    t.textContent = message;
    toastContainer.appendChild(t);
    setTimeout(() => {
      t.classList.add('toast-out');
      t.addEventListener('animationend', () => t.remove(), { once: true });
    }, duration);
  }

  /* ── Theme ──────────────────────────────────────────────── */
  function initTheme() {
    const saved = localStorage.getItem(THEME_KEY);
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const theme = saved || (prefersDark ? 'dark' : 'light');
    document.documentElement.dataset.theme = theme;
    return theme;
  }

  function toggleTheme() {
    const current = document.documentElement.dataset.theme;
    const next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    localStorage.setItem(THEME_KEY, next);
    return next;
  }

  function getTheme() { return document.documentElement.dataset.theme || 'light'; }

  function getLanguageMode() {
    const saved = localStorage.getItem(LANGUAGE_MODE_KEY);
    return LANGUAGE_MODES.includes(saved) ? saved : 'both';
  }

  function initLanguageMode() {
    const mode = getLanguageMode();
    document.documentElement.dataset.languageMode = mode;
    const selector = qs('#language-mode');
    if (!selector) return mode;
    selector.value = mode;
    selector.addEventListener('change', () => {
      const next = selector.value;
      if (!LANGUAGE_MODES.includes(next)) {
        selector.value = getLanguageMode();
        return;
      }
      localStorage.setItem(LANGUAGE_MODE_KEY, next);
      document.documentElement.dataset.languageMode = next;
      window.dispatchEvent(new CustomEvent(LANGUAGE_MODE_EVENT, { detail: { mode: next } }));
    });
    return mode;
  }

  /* ── URL Helpers ────────────────────────────────────────── */
  function getParam(name) {
    return new URLSearchParams(window.location.search).get(name);
  }

  /* ── Progress Calculations ──────────────────────────────── */
  function getOverallProgress(papersList) {
    const store = loadStore();
    const practicePapers = papersList.filter((paper) => paper.contentMode !== 'EXTERNAL_SOURCE' && paper.file);
    let completed = 0, totalPct = 0, bestPaper = null, bestPct = -Infinity;

    practicePapers.forEach((p) => {
      const state = store[p.id];
      if (state && state.status === 'submitted') {
        completed++;
        totalPct += state.percentage || 0;
        if ((state.percentage || 0) > bestPct) {
          bestPct = state.percentage || 0;
          bestPaper = { title: p.title, pct: state.percentage };
        }
      }
    });

    const avg = completed > 0 ? Math.round((totalPct / completed) * 10) / 10 : 0;
    return { completed, total: practicePapers.length, avg, bestPaper };
  }

  /* ── Expose ─────────────────────────────────────────────── */
  window.App = {
    // Storage
    loadStore, saveStore, getPaperState, savePaperState, clearPaperState,
    resetAll,
    // Data
    loadPapersList, loadPaper, loadSubjects, loadSite, loadAnswerKey, mergeAnswerKey, fetchJSON, applyBranding, normaliseSubjects, subjectIdFor, flattenQuestions, filterQuestionSections, getPracticeStateKey, renderOirVisual, getQuestionSearchText, questionVisibilityKey, filterGeneralQuestionPool,
    // Scoring
    computeScore, computeSectionStats, isAnswerCorrect,
    // Time
    formatTime, formatDuration, formatDate, pad,
    // Text
    renderText, renderBilingualText, getLanguageMode, initLanguageMode,
    // DOM
    qs, qsa, el, showError, showLoading,
    setSignatureFooter,
    finishStartup,
    // Toast
    showToast,
    // Theme
    initTheme, toggleTheme, getTheme,
    LANGUAGE_MODE_EVENT,
    // URL
    getParam,
    // Progress
    getOverallProgress,
    // Errors
    FetchError,
  };
})();
