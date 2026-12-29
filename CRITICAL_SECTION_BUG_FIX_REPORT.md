# Critical Section Bug Fix Report

## Root cause

The newly implemented arsenal modules called `App.qsAll(...)`, but `js/app.js` exported:

- `App.qs(...)`
- `App.qsa(...)`

It did not export `App.qsAll(...)`.

This was the direct cause of `TypeError: App.qsAll is not a function`. It was not a data-loading or JSON issue. The failure occurred before each arsenal module could initialize its content.

## Shared utility fix

Added the intended shared DOM helper:

- `function qsAll(selector, parent = document)`
- Exported `qsAll` on `window.App`

`qsAll` is implemented consistently through the existing `qsa` helper and returns an array, matching all `.forEach(...)` call sites.

An App API inventory found no remaining referenced methods missing from the export after this fix.

## Browser validation

Tested in Chromium through the integrated browser:

- Vocabulary Arsenal loaded 1,300 words and rendered 4-option instant-learning questions.
- An instant answer produced immediate feedback and enabled Next.
- Idiom Arsenal loaded 150 expressions and rendered dictionary and timed-challenge controls.
- Idiom dictionary loaded 150 entries.
- Professional Interview Arsenal loaded 23 subjects, 115 Q&A entries and 345 MCQs.
- Professional instant learning, interview Q&A and flashcards rendered correctly.

No browser console errors were observed in the tested arsenal pages.

## Regression test

Added:

- `scripts/site_smoke_test.py`

The test:

- Discovers registered static subject-page links from `data/subjects.json`
- Tests page HTTP availability
- Checks local script, stylesheet and image references
- Detects visible loading-failure markup
- Parses every top-level JSON file

Smoke result:

- 12 registered pages passed
- 0 pages failed
- 241 JSON files valid
- 0 invalid JSON files

## Syntax and data validation

- All `js/*.js` files passed `node --check`
- 241 top-level JSON datasets passed parsing
- Vocabulary data: 1,300 entries
- Idiom data: 150 entries and 450 questions
- Professional interview data: 23 subjects, 115 Q&A entries and 345 MCQs

## UI fix

Added a positioned stacking context to `.vocab-shell` so arsenal content remains above the shared national-flag watermark and cannot be visually swallowed by background layers.

The shared topbar remains sticky and does not require absolute offsets. The arsenal shell already reserves normal-flow spacing.

The national flag and chakra remain pointer-events-free and operate only as subtle fixed background watermarks.

## Files modified

- `js/app.js`
- `css/vocabulary-arsenal.css`
- `scripts/site_smoke_test.py`

## Remaining issues

- Full multi-browser automation for Firefox and WebKit is not available through the current integrated browser runner.
- Chromium desktop browser testing passed.
- The long-form Professional Interview Arsenal expansion targets remain intentionally pending; the core implementation is complete and the manifest identifies the remaining work.
