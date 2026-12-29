# SSC CPO SI audit • 29 December 2026

**Status: local review build. Acceptance remains open.** All 3,400 originals have an audit record. The 20 mocks retain their full length. The 300 subject-practice prompts are distinct within that bank. Reuse across forms means that subsequent scores may reflect prior exposure.

## Counts

| Audit metric | Actual count |
|---|---:|
| Original entries | 3,400 |
| Original records individually processed by calculation or content rule | 3,400 |
| Independent manual readings of all original variants | Not established |
| Fully verified under every acceptance criterion | 0 |
| Incorrect answer values or keys corrected in first pass | 296 |
| Demonstrably wrong explanations replaced, conservative count | 94 |
| Maths answer errors | 146 |
| English issues addressed, conservative count | 440 |
| Reasoning issues addressed, conservative count | 195 |
| General awareness incomplete questions fixed | 65 |
| Repeated slots replaced inside mocks | 1,290 |
| Redundant subject-practice records retired | 550 |
| Other mock slots broadened | 323 |
| Practice slots repurposed for coverage | 50 |
| New practice IDs for additional gaps | 50 |
| Known unsolved answer conflicts | 0 |
| Original records without a first pass | 0 |
| Active slots | 2,900 |
| Distinct active prompts including diagrams and passages | 452 |
| Distinct prompts pending full calibration | 452 |

Error categories overlap. The original working tree already included earlier repairs, which are excluded from these counts. The 296 key repairs comprise 117 incorrect means of consecutive integers, 29 truncated selling prices and 150 substitution items keyed to a definition. Of 706 changes in answer text, the remainder include rewritten stems and new choices. The conservative explanation count includes the 29 truncated prices and 65 unsupported visual rules. English counts include 140 agreement questions with defensible alternatives and 150 passage questions asking for a word while providing statements. Reasoning includes 65 each for unclear shifts, overlapping direction choices and unsupported visual sequences. The incomplete polity statements named the article instead of asking for it.

The first pass used topic-specific rules on each record, including all 650 original quantitative entries. The authoring pass replaced repeated material with new questions, solutions, complete passages, numbered blanks, diagrams and dated references. The independent regression script recomputes 653 active numerical, reasoning and diagram responses. It does not independently establish every new answer or difficulty rating. No original entry claimed REAL_PYQ. All active slots are labelled practice.

## Coverage, duplicates and difficulty

[Coverage matrix](ssc-cpo-coverage.md) · [Per-record checkpoint](ssc-cpo-final-audit-progress.json) · [Calibration queue](ssc-cpo-calibration.json) · [Similarity candidates](ssc-cpo-similarity.json)

The originals contained 3,200 repeated stems after removing paper and item labels and including passage context. Their labels masked repeats under literal equality. The original comparison did not incorporate visual assets. The final check includes passage and image identity, excludes option order and checks consistency of answer text. No identical prompt remains within one mock. There are 2,448 reuses across the 2,900 slots. Numerical variants and repeated reasoning patterns remain.

The cross-bank scan walked question and q string fields under data, excluding SSC CPO. It compared 25,634 distinct normalised external stems longer than 20 characters by token overlap. Shorter strings were included in the exact scan. There were no exact external matches under that normalisation, 27 external similarity candidates and 1,575 internal pairs after masking numbers and comparing word sets at a Jaccard threshold of 0.8. This scan misses paraphrases and can overmatch directional problems. Repeated choices, especially compass directions, are common. The similarity list requires adjudication. No claim of semantic uniqueness is made.

| Pool | Easy | Moderate | Hard | Distinct prompts |
|---|---:|---:|---:|---:|
| Paper I | 440 | 560 | 0 | 330 |
| Paper II | 386 | 1,214 | 0 | 366 |
| Subject practice | 172 | 128 | 0 | 300 |

These are editorial estimates. The [June 2024 third-party paper copy](https://cdn-images.prepp.in/public/image/SSC_CPO_2024_Tier_1_Question_Paper_with_Answer_Key_PDF_English_Jun_27_2024_Shift_3__c737f62cbbc44191c0d2fec6ac188261.pdf) provided a limited comparison for geometry and ratios. It was not used to label any item as an authentic PYQ. SSC calls for a higher level in Paper II. Its larger moderate share does not establish equivalence. The unsupported advanced labels were removed.

## Official scheme and historical data

The [SSC 2026 notice](https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_capf_2026.pdf), sections 12 and 16, confirms the saved counts and marks. No 2027 assumption is needed.

| Paper | Questions by reasoning, awareness, maths, English | Maximum | Minutes by part | Correct / error |
|---|---|---:|---|---|
| I | 25 / 25 / 25 / 25 | 100 | 15 / 15 / 15 / 15 | +1 / −0.25 |
| II | 20 / 20 / 20 / 100 | 320 | 20 / 20 / 20 / 60 | +2 / −0.50 |

The mock advances in listed order and locks other parts using elapsed wall time. SSC specifies sectional timing. Separate instructions confirming the exact navigation controls were not established. Qualifying floors before NCC are 30% UR, 25% OBC/EWS and 20% for other categories. Eligible NCC A, B and C add 2%, 3% and 5% of maximum marks respectively. Practice reports show raw scores. The app does not infer certificate eligibility, normalise scores or predict selection. Paper I shortlists for physical tests. Paper II determines further shortlisting and final merit with applicable bonus and preferences, subject to qualifying physical, medical and document requirements.

The central database includes 15 category/list values from the [2024 Paper I result](https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Appd%20SI%20CPO%202024%20Pre%20Write%20Up2924.pdf) and 58 regular category/post values from the [revised final result](https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/writeup_26112025.pdf). Unlisted values remain blank. No subtraction of 2024 cutoffs from 2026 mock scores is performed. The public reference tables are separate from personal reports. More cycles, horizontal reservations and a compatible official 2026 comparison remain open.

The [revision notes](../data/revision/defence/ssc-cpo-si-revision.md) include selection, eligibility, driving licence, physical and medical summaries, examples and historical vacancy references. They are a study overview. The controlling notification governs exceptions and post-specific rules.

## Verification

- Local smoke test passed 16 pages and parsed 268 JSON files. JavaScript syntax checks and git diff --check passed. Run python3 scripts/check_ssc_cpo.py from the project root to repeat the saved checks.
- Isolated headless Chrome exercised mock 01 in each stage, subject practice and a retake. One right and one wrong yielded 0.75/100 with 98 blank and 1.50/320 with 158 blank. Selection, clear, mark, next, palette, reload, transition, cross-part lock, restoration to English, expiry and automatic submission were exercised by moving the saved start timestamp.
- The overview showed distinct stage scores, weak topics matched wrong answers and a retake displayed two attempts. Checked 15 historical table rows. Both individual PDFs downloaded. The cumulative PDF downloaded and redirected to the homepage. First-page renders showed the maroon and gold summaries. Not every page or long-history layout was visually inspected.
- Tested widths 320, 360, 390, 430, 768, 1024, 1440 and 1920 CSS pixels at 850 pixels high, in both themes. Sampled the module tabs, both CBT pages, diagrams, English, results, performance overview and revision. No page overflow or uncaught page errors in the last run. This does not establish absence of every overlap or verify physical devices, external YouTube playback or all interactions on every width.
- The final eight content substitutions in Paper II mock 10 were covered by the data validator. Browser exercises used mock 01. The full 20-form browser matrix remains open.

## Files and handoff

The existing local working tree on main included military-study work and SSC CPO edits. Nothing was staged, committed or pushed. No authentication or backend was added. Modified areas include data/papers.json, data/subjects.json, data/exam-benchmarks.json, data/ssc-cpo-*.json, data/revision, images/ssc-cpo, ssc-cpo.html, css/ssc-cpo.css, css/style.css, js/ssc-cpo.js, js/test.js, js/result.js, js/revision.js, js/performance-overview.js, js/performance-report.js, scripts/check_ssc_cpo.py and reports.

Changed option order and content use versioned SSC CPO test-state keys. Existing attempts remain stored. Older in-progress answers are not resumed against new keys. Older history without question-level totals cannot supply reliable topic statistics.

The [source inventory](ssc-cpo-sources.json) includes SSC, India Code, RBI, NCERT, ISRO, PIB, NIST, Cambridge, Purdue OWL and British Council resources. Original snapshots are in cpo-originals. Batch files 01–34 contain 100 IDs each with initial answers, review decisions and final disposition. The retired, gap, mock and extra-coverage maps record substitutions. Continue at the first pending calibration entry, preserving completed batch records.
