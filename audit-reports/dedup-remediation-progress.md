# LAKSHYA deduplication remediation progress

## Baseline and safety

- Gemini's pre-existing changes were retained.
- Priority-bank backup: `.dedup-backup-20261227/continuation-rrb-upsi/`.
- Duplicate occurrence maps: `maps/rrb-alp-duplicate-groups.json` and `maps/up-police-si-duplicate-groups.json`.
- Current active baseline: 25,197 internal instances; 21,030 normalized unique prompts; 4,167 normalized extra prompt occurrences.

## Completed batch: RRB ALP / `alp-cbt1-prediction-001`

- Replaced positions 1–10 of a predicted-practice paper; no official PYQ content was touched.
- Added stable IDs, topic/subtopic, difficulty, answers, explanations, and `AI_GENERATED` provenance.
- Migration entries are in `dedup-migration-map-20261227.json`. The replaced legacy records had no IDs, so their paper/section/index locations are recorded.

## Next controlled batches

1. Complete the remaining 65 positions in `alp-cbt1-prediction-001`, then rerun section-level uniqueness validation.
2. Replace cloned predicted/practice RRB ALP papers before considering any official-PYQ-labelled files.
3. Replace cloned UP Police SI predicted/practice papers in syllabus-balanced batches; preserve the two short historical-paper imports for manual provenance review.
4. Review remaining cross-section, semantic, visual-SSB, and passage findings before any deletion or merge.
