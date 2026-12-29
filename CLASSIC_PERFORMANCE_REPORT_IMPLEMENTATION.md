# Classic Performance Report Implementation

## Files modified or created

Created:

- `performance-overview.html`
- `css/performance-overview.css`
- `js/performance-overview.js`
- `data/official-cutoff-benchmarks.json`
- `data/learning-resource-search-links.json`
- `vendor/fonts/NotoSansDevanagari-Regular.ttf`
- `vendor/fonts/OFL.txt`

Modified:

- `index.html`
- `js/home.js`
- `css/style.css`
- `js/performance-report.js`
- `js/download-result.js`
- `js/result.js`
- `scripts/site_smoke_test.py`

## Classic design

The PDF uses the requested academic palette:

- Primary maroon: `#650F24`
- Deep maroon: `#400B19`
- Antique gold: `#B89646`
- Muted gold: `#D4B76A`
- Ivory: `#FAF7EF`
- Primary text: `#25211D`
- Secondary text: `#61594E`
- Weak performance: `#922B32`
- Positive performance: `#315C3B`

The PDF uses locally available Times Roman serif styling for the report and a bundled Noto Sans Devanagari TTF for optional Hindi character support.

The font is distributed under the SIL Open Font License included at `vendor/fonts/OFL.txt`.

## Empty-result popup

The homepage download control now checks the existing `ibps_mocktest_v1` store before navigation.

Learning-only storage, open tests and in-progress states do not qualify. A submitted result with an actual score or percentage qualifies.

The accessible modal:

- Displays the required heading and message
- Provides Start Practising, Close and close-icon actions
- Supports Escape
- Traps keyboard focus
- Restores focus to the Download button after closing
- Does not navigate to the PDF page when empty

## Detailed overview

`performance-overview.html` loads current browser data and shows:

- Topic attempt, correct and incorrect counts
- Accuracy-based status
- Examination, subject, classification and period filters
- Lowest/highest accuracy and attempted-question sorting
- Weak and developing improvement recommendations
- Topic-specific YouTube search or listed resource links
- Existing revision and subject-practice links
- Official cutoff-source links

Classification requires at least 10 topic attempts before regular mastery, strong, developing or weak classification. Mastered additionally requires at least two recorded practice sessions.

## Cutoff safeguards

The cutoff dataset contains official portal or authority links for:

- UPSC/CDS
- AFCAT
- IBPS
- SSC
- Regional Railways
- UP Police
- Indian Coast Guard

No unverified numeric cutoff values are published. Comparisons remain unavailable until a verified matching stage, category, academy/post and marking scheme is established.

This prevents topic quizzes and English-only papers from being incorrectly compared with full examination cutoffs.

## Validation

- JavaScript syntax checks passed
- Cutoff and resource JSON passed parsing
- Site smoke test passed 14 registered pages
- 243 JSON files validated
- Homepage empty-result modal verified in Chromium
- Detailed overview loaded and rendered topic statistics with a submitted test record
- PDF route with valid local data reached ready state and redirected to the homepage

## Remaining limitations

- Numeric official cutoff values are intentionally not included until a maintained source-record process can verify cycle, stage, category and academy/post values.
- Topic-level recent-performance analysis uses submitted-paper timestamps because the existing question-state format does not always record question-level attempt timestamps.
- Some topic labels are generated from registered question metadata and may be shown as `General` if a paper lacks topic/subtopic fields.
