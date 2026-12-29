# Idiom Arsenal Implementation Report

## Content coverage

- Primary supplied expressions: 150
- Verified canonical expressions: 150
- Unique canonical expression IDs: 150
- Expansion expressions available in implementation context: 613-list source was not available as a machine-readable attachment, so no expansion expressions were imported
- Duplicate canonical expressions: 0

## Category coverage

- HAND: 15
- MONEY: 15
- TIME: 15
- WORD: 15
- MIND: 15
- FOOT: 15
- FACE: 15
- HEART: 15
- HEAD: 15
- EYE: 15

## Question bank

- Unique MCQs: 450
- Three meaningful variations per expression:
  - Direct Meaning
  - Contextual Application
  - Advanced Usage
- Invalid answer keys: 0
- Duplicate question IDs: 0

## Verification status

The supplied primary meanings were used and standardized into one canonical dataset. Entries retain source metadata and a verification status. The implementation does not fabricate Cambridge, Oxford, Collins or Merriam-Webster citations. Several clearly incomplete or ambiguous source forms should receive a final dictionary-editor pass before claiming full external verification.

Example source corrections applied during implementation:

- `Upper hand` is normalized to the standard adjective/noun form `the upper hand`.
- `Have your hands full` is presented in the standard personal form.
- `Get cold feet` is retained with its standard verb form.
- `Hand in glove` is described as close association, which may carry an unfavourable implication in context.
- `Turn a blind eye` is described as deliberate disregard.
- `Have one foot in the grave` is retained as an informal expression.

## Implementation

- Independent page: `idiom-arsenal.html`
- Application logic: `js/idiom-arsenal.js`
- Styles: `css/idiom-arsenal.css`
- Canonical expression dataset: `data/idiom-arsenal.json`
- Canonical question bank: `data/idiom-arsenal-questions.json`
- Dataset generator: `scripts/generate_idiom_arsenal.py`
- Top-level navigation entry: `data/subjects.json`

## Subsections

1. Instant Learning
2. Timed Idiom Challenge
3. Idiom Dictionary
4. Weak Idioms & Smart Revision

Timed configurations:

- Quick Challenge: 15 questions, 5 minutes
- Idiom Sprint: 25 questions, 10 minutes
- Standard Challenge: 50 questions, 20 minutes
- Advanced Challenge: 100 questions, 40 minutes
- Master Challenge: 150 questions, 60 minutes
- Custom Challenge: selectable count, category, difficulty and time

## Progress

Progress is stored separately from Vocabulary Arsenal under `lakshya_idiom_arsenal_v1`.

Tracked state includes:

- Encountered, learning, mastered and revision expressions
- Practised, correct and incorrect counts
- Daily activity
- Instant-learning position
- Bookmarks
- Spaced-repetition dates
- Timed test history

Marking scheme:

- Correct: +1
- Incorrect: −1/3
- Unattempted: 0

## Validation

- JavaScript syntax: passed
- Canonical expression JSON: valid
- Question-bank JSON: valid
- 150 expressions with 150 unique IDs: passed
- 450 questions with 450 unique IDs: passed
- Invalid answer keys: 0
- Category distribution: 15 expressions in each of 10 categories
