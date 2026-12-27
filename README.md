# Lakshya

### Competitive-exam practice for focused preparation

Lakshya is a fast, multi-subject practice platform for competitive-exam aspirants. It combines timed mock tests, detailed answer review, revision modules, SSB preparation, topic-wise performance insights, and a distraction-free study experience.

**Website:** [techmaster050718.github.io/exam](https://techmaster050718.github.io/exam/)

**Android APK releases:** [Download the latest Lakshya Android app](https://github.com/techmaster050718/laksya_app/releases/latest)
**Download Android APK:** [Open the installation guide](install-app.html)

This repository contains the static website, built with **HTML, CSS, and vanilla JavaScript**. There is no backend or build step: browser progress, bookmarks, theme, language, and sound preferences remain in `localStorage`.

> For the complete rebuild blueprint, JSON schemas, `localStorage` keys, and AI-agent rules, see [README_FOR_AGENT.md](README_FOR_AGENT.md).

---

## What You Can Practice

- **41** subjects
- **235** registered papers: **217** interactive/internal papers and **18** external official-PYQ sources
- **25,197** active internal question instances
- **29** revision-note modules
- **22** SSB preparation datasets

### Featured Sections

- **Latest Papers** — 10 full-length CDS English papers (1,200 Qs) + Quantitative Aptitude & Reasoning Mastery Workbook (500 Qs: 125 Easy / 150 Medium / 225 Hard) + Indian Coast Guard (CGCAT) 550-Question Advanced Practice Paper (550 Qs)
- **Defence & CAPF** — CDS, CAPF AC, Indian Coast Guard (CGCAT), SSB Practice (`ssb.html`), SSB 6-Month Target (`ssb-target.html`)
- **Banking & SSC / Railways** — IBPS SO IT, IBPS Aptitude & Reasoning, SBI SO IT, UP Police SI, RRB ALP
- **Engineering & Civil Services** — UPSC CSE, GATE CSE, ISRO ICRB, NIC, DRDO, BARC, POWERGRID, Cloud Computing, AI/ML & Big Data
- **Core Subjects & Skills** — English Language & Advanced, Geometry, Polity, History, Geography, Economics, Biology, General Science, Current Affairs, Study & Fear (`study-fear.html`), Full Forms

## Android App

Lakshya is also being extended as an Android application. Download its APK from [the official Lakshya Android releases page](https://github.com/techmaster050718/laksya_app/releases/latest).

To install the Android app:

1. Open the website’s [APK download guide](install-app.html).
2. Open the latest release on GitHub.
3. Under **Assets**, download the file ending in `.apk`.
4. Open the downloaded file and follow Android’s installation prompt.

Only download APK files from the official Lakshya GitHub repository or its linked Releases page.

---

## Run Locally

Because the app fetches JSON files from `data/`, run a local HTTP server instead of opening HTML files directly with `file://`:

```bash
cd /path/to/Exam
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

---

## Project Structure

```text
index.html              Subject dashboard
subject.html            Papers & weak-section analytics for one subject
test.html               Timed exam engine (MCQ, MSQ, NAT, Descriptive)
result.html             Score, section analysis, and answer review
revision.html           Revision notes viewer (data/revision/)
ssb.html                SSB Practice workspace (data/ssb/)
ssb-target.html         6-month SSB preparation roadmap
study-fear.html         Bilingual Phobia, Philia & Studies module
contact.html            Contact page
install-app.html        Android APK download and installation guide

data/site.json          Platform branding (name, tagline, footer)
data/subjects.json      Subject cards directory (41 subjects)
data/papers.json        Paper catalog & marking rules (235 papers)
data/*.json             Question banks
data/revision/          Revision note JSON modules (29)
data/ssb/               SSB practice datasets (22)

images/                 Icons, favicons, splash art, optional question images
js/                     Vanilla JS modules (no framework/bundler)
css/                    Stylesheets (style.css, ssb.css, contact.css)
scripts/                Content builders, importers & validators
tests/                  Automated verification tests
research/               Exam blueprints & quality audits
audit-reports/          Generated audit reports
```

---

## Content Formats & Scoring

### Adding a Paper

1. Put your question file at `data/<paper-id>.json`.
2. Register it in `data/papers.json` with `subject` matching an ID in `data/subjects.json`.
3. To create a new category on the homepage, add an entry to `data/subjects.json`.
4. Place any optional images under `images/` and reference them with **relative paths**.

No HTML, CSS, or JavaScript edits are needed to add new subjects or papers.

### Question Format

Questions default to `type: "MCQ"` (`answer` is a 0-based index). Supported formats also include:

- `type: "MSQ"` — `answer` is an array of correct 0-based option indices
- `type: "NAT"` — numeric `answer` with optional `tolerance`
- `responseMode: "DESCRIPTIVE"` — paper-level mode for Mains, Essay, and Ethics practice

For **bilingual** content, use `{ "hi": "...", "en": "..." }` on `q`, each option in `options`, and `explanation` (never duplicate a question just to add a second language). The language selector on practice, test, and result pages supports **English**, **Hindi**, or **Hindi + English**.

### Scoring Formula

For every objective paper:

```
score = (correct × correctMark) − (wrong × negativeMark)
```

Unattempted questions score `0`. Per-question `marks` and `negativeMark` override paper-level defaults when specified.

---

## Import & Validation Scripts

```bash
# Validate SSB datasets
node scripts/validate_content.js

# Bilingual dataset audit / template / dry-run / apply
python3 scripts/import_bilingual_dataset.py audit
python3 scripts/import_bilingual_dataset.py template --output /path/to/authorized-bilingual.json
python3 scripts/import_bilingual_dataset.py import /path/to/authorized-bilingual.json
python3 scripts/import_bilingual_dataset.py import /path/to/authorized-bilingual.json --apply

# Rebuild latest papers (CDS English + Quant & Reasoning 500 + CGCAT 550)
python3 scripts/latest_papers/build_quant_reasoning_500.py
python3 scripts/latest_papers/build_cgcat_550.py

# Audit active-paper uniqueness, answer-key joins and metadata
node scripts/audit_all_question_uniqueness.js
```

---

## Browser Storage

All user data stays local in the browser:

- `ibps_mocktest_v1` — attempts, saved state, history
- `ibps_mocktest_theme` — light/dark mode
- `ibps_mocktest_language_mode` — language preference
- `ibps_mocktest_sound_v1` & `ibps_mocktest_volume_v1` — sound preferences
- `lakshay_ssb_progress` — SSB practice sessions & module completion

---

## Deploy to GitHub Pages

All internal paths are relative, and `.nojekyll` is included for sub-path hosting (`https://<username>.github.io/<repo-name>/`).

```bash
git init
git add .
git commit -m "Update Lakshya platform"
git branch -M main
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

In GitHub: **Settings → Pages → Deploy from a branch → `main` / `/ (root)`**.
