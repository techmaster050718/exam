# Examination Cutoff Database Integration Report

## Supplied data

The supplied file `lakshya_exam_patterns_and_sectional_cutoffs.csv` contained 19 examination pattern records plus a header, across:

- UPSC CDS
- UPSC CAPF AC
- AFCAT
- UPSC NDA & NA
- IBPS SO IT Officer
- IBPS PO
- SBI PO
- UPSC CSE
- UPPSC PCS
- BPSC CCE
- SSC CGL
- SSC CHSL
- SSC CPO / DP SI
- UP Police Constable
- RRB ALP
- RRB NTPC Graduate
- GATE CS / DA

The CSV provides examination stages, question counts, maximum marks, durations, marking schemes and sectional requirements. It does not provide historical numerical cutoff marks or a complete examination-year/category cutoff table.

## Central database

Created:

- `data/exam-benchmarks.json`
- `scripts/import_exam_benchmarks.py`

Database totals:

- Received records: 19
- Unique records: 19
- Official historical cutoff records: 0
- Pattern/unverified records: 19
- LAKSHYA preparation targets: 19

Official cutoff marks are stored as `null`. The database clearly marks values as `SECONDARY_SOURCE_UNVERIFIED` and `EXAMINATION_PATTERN`.

## Registration matching

The importer matched 10 records to examinations already registered in the current project:

- CDS
- CAPF AC
- IBPS SO IT
- UPSC CSE
- RRB ALP
- GATE CSE
- Other available paper metadata matches by alias

Nine records are preserved as inactive/future records and do not create homepage sections or papers:

- AFCAT
- NDA/NA
- IBPS PO
- SBI PO
- UPPSC PCS
- BPSC CCE
- SSC CGL
- SSC CHSL
- SSC CPO/DP SI
- UP Police Constable
- RRB NTPC Graduate

The exact count of extra records is determined by registration metadata; they remain available for future reuse.

## Comparability safeguards

The database records stage, maximum marks, marking scheme, sectional requirement, pattern changes and source URL. It does not allow direct cutoff comparison because official historical cutoff values are unavailable.

The PDF and Detailed Overview display only examinations that have a submitted, scored local result. Topic quizzes are not compared against full examination cutoffs.

## Category preference

Detailed Performance Overview stores the selected category in `lakshya_benchmark_category`.

Supported selections include:

- General/UR
- EWS
- OBC-NCL
- SC
- ST
- PwBD
- Ex-servicemen

No category is assumed in the PDF; General/UR is the default reference label.

## Official sources

The central database includes official authority portal links where available:

- UPSC
- AFCAT/CDAC
- IBPS
- SBI Careers
- UPPSC
- BPSC
- SSC
- UP Police Recruitment Board
- Railway Recruitment Board
- GATE IIT authority portal

Numeric official historical values should remain unavailable until independently verified from specific official documents.

## Browser and syntax validation

- Central JSON syntax validation: passed
- JavaScript syntax validation: passed
- Site smoke test: passed
