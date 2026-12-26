# Lakshya — Competitive Exam Mock Test & Preparation Platform

A fast, static, multi-subject MCQ practice, revision, and SSB preparation platform built with **HTML, CSS, and vanilla JavaScript**.  
There is **no build step and no backend** — all progress, bookmarks, theme, language, and audio preferences stay safely in the browser via `localStorage`.

> For the complete rebuild blueprint, JSON schemas, `localStorage` keys, and AI-agent rules, see [README_FOR_AGENT.md](README_FOR_AGENT.md).

---

## Platform Snapshot

- **41** Subjects
- **235** Registered Papers (**217** in-app interactive papers, **18** official external PYQ PDF links)
- **14,813** Registered Questions (**13,453** internal in-app questions)
- **29** Revision Note modules (`data/revision/`)
- **22** SSB Preparation datasets (`data/ssb/`, **4,447** validated items)

### Featured Sections
- **Latest Papers** — 10 full-length CDS English papers (1,200 Qs) + Quantitative Aptitude & Reasoning Mastery Workbook (500 Qs: 125 Easy / 150 Medium / 225 Hard) + Indian Coast Guard (CGCAT) 550-Question Advanced Practice Paper (550 Qs)
- **Defence & CAPF** — CDS, CAPF AC, Indian Coast Guard (CGCAT), SSB Practice (`ssb.html`), SSB 6-Month Target (`ssb-target.html`)
- **Banking & SSC / Railways** — IBPS SO IT, IBPS Aptitude & Reasoning, SBI SO IT, UP Police SI, RRB ALP
- **Engineering & Civil Services** — UPSC CSE, GATE CSE, ISRO ICRB, NIC, DRDO, BARC, POWERGRID, Cloud Computing, AI/ML & Big Data
- **Core Subjects & Skills** — English Language & Advanced, Geometry, Polity, History, Geography, Economics, Biology, General Science, Current Affairs, Study & Fear (`study-fear.html`), Full Forms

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
# Validate SSB datasets (22 files / 4,447 items)
node scripts/validate_content.js

# Bilingual dataset audit / template / dry-run / apply
python3 scripts/import_bilingual_dataset.py audit
python3 scripts/import_bilingual_dataset.py template --output /path/to/authorized-bilingual.json
python3 scripts/import_bilingual_dataset.py import /path/to/authorized-bilingual.json
python3 scripts/import_bilingual_dataset.py import /path/to/authorized-bilingual.json --apply

# Rebuild latest papers (CDS English + Quant & Reasoning 500 + CGCAT 550)
python3 scripts/latest_papers/build_quant_reasoning_500.py
python3 scripts/latest_papers/build_cgcat_550.py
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
