# Lakshya — Complete Architecture & Rebuild Blueprint (`README_FOR_AGENT.md`)

This document is the single source of truth for any AI agent or developer working on **Lakshya** (static competitive-exam mock-test, revision, and SSB preparation platform). It is detailed enough to **reconstruct the entire platform from scratch** if files are lost or reset.

> **Golden Rule:** Keep this platform **100% static, zero-build, and relative-path safe** so the repository root deploys directly to GitHub Pages sub-paths (`https://<username>.github.io/<repo-name>/`). Never use root-leading paths (`/css/...`, `/data/...`, `/test.html`).

---

## 1. Current Project Snapshot (Verified 26 Dec 2026)

| Metric | Current Value |
| --- | --- |
| Brand (`data/site.json`) | `Lakshya` — *"Mock tests for IBPS, CDS & SSB"* |
| Subjects (`data/subjects.json`) | **41** subjects |
| Registered Papers (`data/papers.json`) | **235** papers (**217** `INTERNAL`, **18** `EXTERNAL_SOURCE`) |
| Registered Question Count | **14,813** total (**13,453** internal in-app Qs) |
| Paper Types | `PRACTICE` (103), `REAL_PYQ` (18), `IMPORTED_SOURCE_PAPER` (15), `SPECIAL` (5), `AI_GENERATED` (5), `MEMORY_BASED_PAPER` (2), `PREDICTED_PRACTICE` (2), `PREDICTED` (1), `MASTER PRACTICE` (1), `WEBSITE_COPIED_MODEL_PAPER` (1), legacy/unspecified (82) |
| Revision Modules (`data/revision/`) | **29** JSON files / entries |
| SSB Datasets (`data/ssb/`) | **22** JSON datasets (**4,447** validated items) |
| HTML Pages | **9** (`index.html`, `subject.html`, `test.html`, `result.html`, `revision.html`, `ssb.html`, `ssb-target.html`, `study-fear.html`, `contact.html`) |
| JS Modules (`js/`) | **9** vanilla JS IIFE modules (no bundler, no framework) |
| Stylesheets (`css/`) | **3** (`style.css`, `ssb.css`, `contact.css`) |
| Build Step | **None** (`.nojekyll` in repo root) |

### Largest / Key Subject Buckets
- `latest-papers` — 12 papers (**10** full-length CDS English papers · 1,200 Qs + **1** Quant & Reasoning Mastery Workbook · 500 Qs + **1** CGCAT 550-Question Advanced Practice Paper · 550 Qs)
- `english-language` (26), `english-advanced` (23)
- `up-police-si` (18), `cds` (15), `rrb-alp` (15)
- `indian-coast-guard-cgcat` (11), `ibps-so-it` (10), `capf-ac` (9)
- `ai-ml-bigdata` (8), `cloud-computing` (7), `indian-polity` (6), `general-awareness` (6)
- `upsc-cse` (5), `computer-science-basic` (5), `special-papers` (5), `ssb-oir` (5)
- Custom-page subjects: `ssb-practice` (`ssb.html`), `ssb-target` (`ssb-target.html`), `study-fear` (`study-fear.html`)

---

## 2. Hard Architectural Invariants (Never Violate)

1. **Relative paths only:** Every `href`, `src`, `fetch()`, and JSON `file`/`img` path must be relative to the repo root (`css/style.css`, `data/papers.json`, `test.html?paper=<id>`).
2. **GitHub Pages compatibility:** Keep an empty `.nojekyll` file in the repo root. No server-side routes, no build step, no `node_modules` required to run the site.
3. **Preserve `localStorage` keys:** All user progress lives locally in the browser. Never rename these keys:
   - `ibps_mocktest_v1` — test attempts, answers, saved state, history (`js/app.js`)
   - `ibps_mocktest_theme` — light/dark theme (`js/app.js`)
   - `ibps_mocktest_language_mode` — `en` / `hi` / `both` display mode (`js/app.js`)
   - `ibps_mocktest_sound_v1` — UI audio toggle (`js/app.js`)
   - `ibps_mocktest_volume_v1` — UI audio volume (`js/app.js`)
   - `lakshay_ssb_progress` — SSB module sessions & completion (`js/ssb.js`)
4. **Honest provenance:** Never label practice/AI-generated/imported questions as official PYQs. Always keep `sourceType`, `sourceLabel`, `sourceAnswerKeyProvided`, and `verificationStatus` accurate.
5. **Preserve existing question files:** Do not delete, rewrite, or silently alter existing answers/text in `data/*.json` unless explicitly asked. Flag ambiguous/missing-diagram items with `reviewRequired: true` and `reviewReason: "..."`.
6. **Bilingual format integrity:** When content is bilingual, store `{ "hi": "...", "en": "..." }` on the **same** question object (`q`, `options`, `explanation`). Never duplicate a question just to add a second language.

---

## 3. Directory Map & Module Responsibilities

```text
Exam/
├── .nojekyll                      # Disables Jekyll on GitHub Pages
├── README.md                      # User/developer guide
├── README_FOR_AGENT.md            # This architecture & rebuild blueprint
├── manifest.webmanifest           # PWA manifest
├── index.html                     # Subject dashboard (loads js/app.js, js/home.js)
├── subject.html                   # Papers & section analytics for ?subject=<id>
├── test.html                      # Timed exam engine for ?paper=<id>
├── result.html                    # Score, section breakdown & answer review
├── revision.html                  # Revision notes viewer (data/revision/)
├── ssb.html                       # SSB Practice workspace (data/ssb/)
├── ssb-target.html                # Dedicated 6-month SSB roadmap
├── study-fear.html                # Bilingual Phobia / Philia / Studies module
├── contact.html                   # Contact Developer page (avatar + Gemini-style liquid glow, Mobile, Email, GitHub, Portfolio)
├── css/
│   ├── style.css                  # Main design system, themes, responsive UI, startup splash
│   ├── ssb.css                    # SSB workspace styles
│   └── contact.css                # Contact Developer styles (circular avatar, 3-layer flowing gradient glow, responsive cards)
├── js/
│   ├── app.js                     # window.App: storage, theme, sound, language mode, branding, fetch helpers, toast, startup splash
│   ├── home.js                    # Renders subject cards from data/subjects.json + stats
│   ├── subject.js                 # Filters data/papers.json by subject, weak sections, external links
│   ├── test.js                    # Timer, MCQ/MSQ/NAT/DESCRIPTIVE handling, passage grouping, palette, auto-save
│   ├── result.js                  # Scoring formula, section summary, review mode, explanations
│   ├── revision.js                # Loads data/revision/ index & topic notes
│   ├── ssb.js                     # SSB modules (roadmap, screening, psych, GTO, lecturette, interview, awareness, progress)
│   ├── ssb-target.js              # 6-month SSB target plan & tracker
│   └── study-fear.js              # Flashcards & quiz for Phobia/Philia/Studies
├── data/
│   ├── site.json                  # Branding: { name, tagline, footer }
│   ├── subjects.json              # Ordered array of 41 subject cards
│   ├── papers.json                # Master catalog of 235 papers + marking rules
│   ├── *.json                     # Question banks (1 file per internal paper)
│   ├── revision/                  # 29 revision note JSON files + index
│   └── ssb/                       # 22 SSB dataset JSON files (4,447 items)
├── images/                        # Favicons, PWA icons, soldier-run.svg, developer.jpg, optional question images
├── scripts/
│   ├── latest_papers/             # Builders for latest-papers (CDS English 01–10 + QR 500 workbook)
│   │   ├── common.py              # Shared schema/validation helpers for 120-Q CDS English papers
│   │   ├── build_paper_01.py..10  # 10 full-length CDS English papers (1,200 Qs)
│   │   ├── build_quant_reasoning_500.py
│   │   ├── qr500/                 # Modular data: sec_a_b.py, sec_c_d_e.py, sec_f_g.py
│   │   ├── build_cgcat_550.py     # CGCAT 550-Q Advanced Practice Paper builder
│   │   └── cgcat550/              # Modular data: sec1_english.py..sec4_gk.py
│   ├── import_bilingual_dataset.py # Safe bilingual updater (audit / template / import --apply)
│   ├── import_cgcat_papers.py     # CGCAT user-text importer
│   ├── validate_content.js        # Validates all 22 data/ssb/*.json datasets
│   ├── validate_master_papers.py  # Validates master papers
│   ├── validate_master_practice_bank.py
│   ├── validate_revision_section.py
│   ├── validate_current_affairs_2026.js
│   ├── validate_finance_extension_2026.js
│   ├── validate_study_fear.js
│   └── build_*.py / gen_*.py / build_*.js  # Content generator scripts
├── tests/
│   ├── test_import_bilingual_dataset.py
│   ├── test_oir_practice_bank.js
│   └── test_question_visibility.js
├── audit-reports/                 # Saved audit outputs (JSON & Markdown)
└── research/                      # Exam blueprints & quality audit notes (CGCAT, UPSC CSE)
```

---

## 4. Exact JSON Schemas

### 4.1 `data/site.json`
```json
{
  "name": "Lakshya",
  "tagline": "Mock tests for IBPS, CDS & SSB",
  "footer": "Practice smart. Aim higher."
}
```

### 4.2 `data/subjects.json`
Array of subject card objects (order = homepage card order):
```json
{
  "id": "latest-papers",
  "title": "Latest Papers",
  "description": "Recently added CDS English papers (10 papers · 1,200 Qs), Quant & Reasoning Mastery (500 Qs) & CGCAT Advanced (550 Qs)",
  "icon": "🆕",
  "href": "optional-custom-page.html"
}
```
If `href` is omitted, cards link to `subject.html?subject=<id>`.

### 4.3 `data/papers.json`
Array of paper metadata objects:
```json
{
  "id": "unique-paper-id",
  "subject": "existing-subject-id",
  "paperSubject": "English",
  "title": "Display Title",
  "subtitle": "Short description / question count",
  "file": "data/unique-paper-id.json",
  "questionCount": 120,
  "durationMin": 120,
  "correctMark": 0.83,
  "negativeMark": 0.28,
  "exam": "CDS — Combined Defence Services (English)",
  "paperType": "IMPORTED_SOURCE_PAPER",
  "contentMode": "INTERNAL",
  "sourceType": "PDF_IMPORTED",
  "sourceLabel": "USER_PROVIDED_PDF",
  "realPyqCount": 0,
  "source": "Source citation",
  "sourceAnswerKeyProvided": false,
  "verificationStatus": "PDF_IMPORTED_SOLVED_NO_OFFICIAL_KEY",
  "sourceNote": "Optional provenance note"
}
```
- For **external official PDFs**, set `"contentMode": "EXTERNAL_SOURCE"` and provide `"sourceUrl"` (omit `"file"`).
- For **descriptive Mains/Essay/Ethics papers**, set `"responseMode": "DESCRIPTIVE"`, `"correctMark": 0`, `"negativeMark": 0`.
- Scoring formula: `(correct × correctMark) − (wrong × negativeMark)` (per-question `marks` / `negativeMark` override paper defaults when present).

### 4.4 Individual Question Bank (`data/<paper-id>.json`)
```json
{
  "id": "unique-paper-id",
  "title": "Display Title",
  "subtitle": "Subtitle",
  "exam": "Exam name",
  "paperSubject": "Subject",
  "sourceType": "PDF_IMPORTED",
  "sourceLabel": "USER_PROVIDED_PDF",
  "source": "Citation",
  "sourceAnswerKeyProvided": false,
  "answerSourceNote": "How answers were derived",
  "verificationStatus": "PDF_IMPORTED_SOLVED_NO_OFFICIAL_KEY",
  "questionCount": 120,
  "sections": [
    {
      "name": "Section Name",
      "questions": [
        {
          "id": "unique-paper-id-q-001",
          "type": "MCQ",
          "section": "Section Name",
          "topic": "Topic",
          "subtopic": "Subtopic",
          "difficulty": "EASY",
          "q": "Question text (or { \"hi\": \"...\", \"en\": \"...\" })",
          "options": ["Option A", "Option B", "Option C", "Option D"],
          "answer": 0,
          "explanation": "Concise solution",
          "passage": "Optional reading passage / caselet",
          "passageTitle": "Optional passage title",
          "img": "images/optional/path.png",
          "optionImgs": [null, null, null, null],
          "sourceType": "PDF_IMPORTED",
          "sourceLabel": "USER_PROVIDED_PDF",
          "exam": "Exam name",
          "sourceAnswerKeyProvided": false,
          "sourceAnswer": null,
          "verifiedAnswerIndex": 0,
          "reviewRequired": false,
          "reviewReason": null
        }
      ]
    }
  ]
}
```
Supported question `type` values:
- `MCQ` (default) — `answer` is 0-based integer option index (`0..3`)
- `MSQ` — `answer` is array of 0-based integer option indices
- `NAT` — `answer` is numeric, optional `tolerance`

---

## 5. How to Rebuild From Scratch (Disaster Recovery Recipe)

If you ever need to reconstruct the platform from zero using only this document:

1. **Create base layout:** Empty `.nojekyll`, `manifest.webmanifest`, `images/` icons + `soldier-run.svg`.
2. **Create `css/`:** `style.css` (CSS variables for light/dark themes, topbar, responsive cards, exam palette, result breakdown, startup splash), `ssb.css`, `contact.css`.
3. **Create `js/app.js`:** Expose `window.App` implementing:
   - Storage wrappers on `ibps_mocktest_v1`
   - Theme toggle on `ibps_mocktest_theme`
   - Language mode (`en`/`hi`/`both`) on `ibps_mocktest_language_mode`
   - Sound toggle/volume on `ibps_mocktest_sound_v1` / `ibps_mocktest_volume_v1`
   - Branding loader (`data/site.json`), JSON fetch helpers, toast notifications, `finishStartup()`
4. **Create the 9 HTML shells + matching JS modules:**
   - `index.html` + `js/home.js` → reads `data/subjects.json` and `data/papers.json`
   - `subject.html` + `js/subject.js` → lists papers for `?subject=<id>`, shows weak sections & external links
   - `test.html` + `js/test.js` → loads `?paper=<id>`, handles timer, passages, MCQ/MSQ/NAT/DESCRIPTIVE, save/resume
   - `result.html` + `js/result.js` → calculates score, section stats, answer review with explanations
   - `revision.html` + `js/revision.js` → reads `data/revision/`
   - `ssb.html` + `js/ssb.js` → reads `data/ssb/`, saves to `lakshay_ssb_progress`
   - `ssb-target.html` + `js/ssb-target.js` → 6-month roadmap
   - `study-fear.html` + `js/study-fear.js` → bilingual Phobia/Philia/Studies quiz
   - `contact.html` + `css/contact.css` + `images/developer.jpg` → Contact Developer page featuring circular portrait (`object-position: center 22%`) with a 3-layer Gemini-style flowing gradient glow (`.contact-avatar-glow`, `.contact-avatar-ring`, `::after` shimmer with `prefers-reduced-motion` support) and uniform `.contact-detail` cards for Mobile, Email, GitHub (`https://github.com/techmaster050718`), and Portfolio (`https://motionportfolio-wine.vercel.app/`).
5. **Restore or regenerate `data/`:**
   - Seed `data/site.json`, `data/subjects.json`, `data/papers.json`.
   - Run the generator scripts under `scripts/` (including `scripts/latest_papers/build_paper_01.py..10.py`, `scripts/latest_papers/build_quant_reasoning_500.py`, `scripts/generate_ssb_datasets.js`, etc.) to recreate datasets.
   - Register every internal paper JSON in `data/papers.json` with a matching `subject` ID.
6. **Verify everything** using the commands in Section 6.

---

## 6. Verification & QA Commands

Run these before finishing any content or architecture change:

```bash
# 1. Verify papers.json <-> subjects.json <-> data/*.json integrity
python3 - <<'EOF'
import json, os
subjects = {s["id"] for s in json.load(open("data/subjects.json"))}
papers = json.load(open("data/papers.json"))
assert len(papers) == len({p["id"] for p in papers}), "Duplicate paper IDs!"
errors = 0
for p in papers:
    if p["subject"] not in subjects:
        print("MISSING SUBJECT:", p["id"], p["subject"]); errors += 1
    if p.get("contentMode") != "EXTERNAL_SOURCE" and p.get("file") and not os.path.exists(p["file"]):
        print("MISSING FILE:", p["id"], p["file"]); errors += 1
print(f"OK: {len(papers)} papers, {len(subjects)} subjects, {errors} errors")
assert errors == 0
EOF

# 2. Validate SSB datasets (22 files / 4,447 items)
node scripts/validate_content.js

# 3. Validate bilingual importer & other checks (as applicable)
python3 scripts/import_bilingual_dataset.py audit
python3 scripts/validate_revision_section.py
python3 scripts/validate_master_papers.py
python3 scripts/validate_master_practice_bank.py
```

---

## 7. Known Open Maintenance Items (For Future Agents)

1. **CCGAT Imported Paper 03 (`data/cgcat-imported-paper-03.json`):** Exists in `data/` with 100 Qs, but needs a manual answer-key & explanation audit (several auto-assigned answers in Science & GK and generic placeholder explanations were spotted during review; Q44 has duplicate option `60 minutes` in C/D; Q54 wording needs cleanup).
2. **Latest Papers `reviewRequired` items:**
   - **15 items** across the 10 CDS English papers (`latest-cds-*.json`) flagged for PDF scan typos / missing ideal ordering options.
   - **10 items** in `latest-quant-reasoning-mastery-500.json` (Q236, Q237, Q255, Q256, Q406, Q424, Q439, Q440, Q442 missing diagrams; Q400 option mismatch).
   - **4 items** in `latest-cgcat-advanced-550.json` (Q121 blank alignment, Q342 Q3/Q4 tie, Q481 & Q483 time-sensitive 2026 sports/award facts).
3. **Legacy catalog cleanup:** 82 older entries in `data/papers.json` still lack an explicit `paperType` field; standardize gradually if touching those papers.
4. **No automated CI yet:** Consider adding a lightweight GitHub Action running the Python + Node validation commands above on push.

---

## 8. Adding New Content Checklist

1. Create `data/<new-paper-id>.json` following Section 4.4 (or add a reproducible builder under `scripts/`).
2. Add its entry to `data/papers.json` pointing to an existing `subject` ID (or add a new subject to `data/subjects.json`).
3. Put any images under `images/` with relative paths.
4. Mark any uncertain/diagram-missing questions with `"reviewRequired": true` and `"reviewReason"`.
5. Run the verification commands in Section 6.
6. Test locally via `python3 -m http.server 8000` (never `file://`).
