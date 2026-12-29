import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = Path('/Users/abhayojha/Desktop/lakshya_exam_patterns_and_sectional_cutoffs.csv')

EXAMINATION_MAP = {
    'UPSC CDS': ('cds', 'UPSC CDS', ['CDS', 'Combined Defence Services'], True),
    'UPSC CAPF AC': ('capf-ac', 'UPSC CAPF AC', ['CAPF AC', 'Central Armed Police Forces Assistant Commandant'], True),
    'AFCAT': ('afcat', 'AFCAT', ['AFCAT', 'Air Force Common Admission Test'], False),
    'UPSC NDA & NA': ('nda-na', 'UPSC NDA & NA', ['NDA', 'NDA & NA', 'National Defence Academy'], False),
    'IBPS SO IT Officer': ('ibps-so-it', 'IBPS SO IT Officer', ['IBPS SO IT', 'IT Officer Scale I', 'IBPS SO'], True),
    'IBPS PO': ('ibps-po', 'IBPS PO', ['IBPS PO', 'Probationary Officer'], False),
    'SBI PO': ('sbi-po', 'SBI PO', ['SBI PO', 'State Bank of India Probationary Officer'], False),
    'UPSC CSE': ('upsc-cse', 'UPSC CSE', ['UPSC CSE', 'Civil Services Examination'], True),
    'UPPSC PCS': ('uppsc-pcs', 'UPPSC PCS', ['UPPSC PCS', 'Provincial Civil Services'], False),
    'BPSC CCE': ('bpsc-cce', 'BPSC CCE', ['BPSC CCE', 'Combined Competitive Examination'], False),
    'SSC CGL': ('ssc-cgl', 'SSC CGL', ['SSC CGL', 'Combined Graduate Level'], False),
    'SSC CHSL': ('ssc-chsl', 'SSC CHSL', ['SSC CHSL', 'Combined Higher Secondary Level'], False),
    'SSC CPO / DP SI': ('ssc-cpo-dp-si', 'SSC CPO / DP SI', ['SSC CPO', 'DP SI', 'Delhi Police Sub-Inspector'], False),
    'UP Police Constable': ('up-police-constable', 'UP Police Constable', ['UP Police Constable', 'UP Constable'], False),
    'RRB ALP': ('rrb-alp', 'RRB ALP', ['RRB ALP', 'Assistant Loco Pilot'], True),
    'RRB NTPC Graduate': ('rrb-ntpc', 'RRB NTPC Graduate', ['RRB NTPC', 'NTPC Graduate'], False),
    'GATE CS / DA': ('gate-cse', 'GATE CS / DA', ['GATE CSE', 'GATE CS', 'GATE DA', 'Computer Science and Information Technology'], True),
}

OFFICIAL_SOURCES = {
    'UPSC CDS': 'https://upsc.gov.in/examinations/revised-final-result',
    'UPSC CAPF AC': 'https://upsc.gov.in/examinations/revised-final-result',
    'AFCAT': 'https://afcat.cdac.in/AFCAT/',
    'UPSC NDA & NA': 'https://upsc.gov.in/examinations/revised-final-result',
    'IBPS SO IT Officer': 'https://www.ibps.in/',
    'IBPS PO': 'https://www.ibps.in/',
    'SBI PO': 'https://sbi.co.in/web/careers',
    'UPSC CSE': 'https://upsc.gov.in/examinations/cut-off-marks',
    'UPPSC PCS': 'https://uppsc.up.nic.in/',
    'BPSC CCE': 'https://bpsc.bihar.gov.in/',
    'SSC CGL': 'https://ssc.gov.in/',
    'SSC CHSL': 'https://ssc.gov.in/',
    'SSC CPO / DP SI': 'https://ssc.gov.in/',
    'UP Police Constable': 'https://uppbpb.gov.in/',
    'RRB ALP': 'https://www.rrbcdg.gov.in/',
    'RRB NTPC Graduate': 'https://www.rrbcdg.gov.in/',
    'GATE CS / DA': 'https://gate.iitr.ac.in/',
}

def parse_number(value):
    if not value:
        return None
    value = value.strip()
    match = re.search(r'[-+]?\d+(?:\.\d+)?', value.replace(',', ''))
    return float(match.group(0)) if match else None

def slug(value):
    return re.sub(r'[^a-z0-9]+', '-', value.lower()).strip('-')


rows = []
with CSV_PATH.open(newline='', encoding='utf-8-sig') as handle:
    source_rows = list(csv.DictReader(handle))

registered_ids = set()
for name in ('subjects.json',):
    data = json.loads((ROOT / 'data' / name).read_text(encoding='utf-8'))
    registered_ids.update(item.get('id', '') for item in data)

paper_registry = json.loads((ROOT / 'data' / 'papers.json').read_text(encoding='utf-8'))
paper_aliases = set()
for paper in paper_registry:
    paper_aliases.update(str(paper.get(k, '')).lower() for k in ('subject', 'paperSubject', 'exam') if paper.get(k))

for index, row in enumerate(source_rows, 1):
    name = row['Examination'].strip()
    mapping = EXAMINATION_MAP.get(name)
    if mapping:
        exam_id, exam_name, aliases, registered_by_mapping = mapping
    else:
        exam_id = slug(name)
        exam_name = name
        aliases = [name]
        registered_by_mapping = False

    alias_text = ' '.join([exam_name, *aliases]).lower()
    registered = registered_by_mapping or any(alias.lower() in ' '.join(paper_aliases) for alias in aliases)

    maximum_marks = parse_number(row['Maximum Marks'])
    correct_marks = parse_number(row['Correct Answer Marks'])
    negative_mark = parse_number(row['Negative Marking'])
    questions = parse_number(row['Questions'])

    rows.append({
        'recordId': f'exam-pattern-{exam_id}-{slug(row["Stage"])}',
        'examinationId': exam_id,
        'examinationName': exam_name,
        'alternativeNames': aliases,
        'registered': bool(registered),
        'sourceDataset': 'lakshya_exam_patterns_and_sectional_cutoffs.csv',
        'examinationYear': None,
        'recruitmentCycle': None,
        'stage': row['Stage'].strip(),
        'post': None,
        'branch': None,
        'academy': None,
        'category': 'All applicable categories',
        'gender': None,
        'state': None,
        'region': None,
        'questions': row['Questions'].strip(),
        'maximumMarks': maximum_marks,
        'officialCutoffMarks': None,
        'officialCutoffPercentage': None,
        'sectionalCutoff': row['Sectional Qualifying Requirement'].strip(),
        'minimumQualifyingMarks': None,
        'scoreType': 'Raw or stage-specific score - verify before direct comparison',
        'markingScheme': {
            'correctAnswerMarks': row['Correct Answer Marks'].strip(),
            'negativeMarking': row['Negative Marking'].strip(),
        },
        'normalisationRequirements': 'Check official notice; normalisation is stage-specific',
        'historicalPatternChanges': row['Historical Pattern Changes (2022-2026)'].strip(),
        'duration': row['Duration'].strip(),
        'preparationTarget': {
            'status': 'LAKSHYA_PREPARATION_TARGET',
            'percentage': 60.0,
            'value': None,
            'disclaimer': 'Not an official selection cutoff.',
        },
        'officialSourceUrl': OFFICIAL_SOURCES.get(name),
        'sourceDocument': row['Stage'].strip(),
        'verificationDate': '2026-12-29',
        'verificationStatus': 'SECONDARY_SOURCE_UNVERIFIED',
        'recordType': 'EXAMINATION_PATTERN',
        'comparisonRestrictions': [
            'Do not compare against a topic-wise quiz.',
            'Do not mix stages or maximum marks.',
            'Do not compare raw mock marks against normalised official marks.',
            'Do not predict qualification from a historical cutoff.',
        ],
    })

canonical = {
    'id': 'lakshya-exam-benchmarks',
    'version': '1.0.0',
    'verificationNote': 'The supplied CSV contains patterns and qualification requirements, not official yearly numerical cutoff values.',
    'receivedRecordCount': len(source_rows),
    'uniqueRecordCount': len({row['recordId'] for row in rows}),
    'officialHistoricalCutoffCount': 0,
    'secondarySourceUnverifiedCount': len(rows),
    'preparationTargetCount': len(rows),
    'records': rows,
}

out = ROOT / 'data' / 'exam-benchmarks.json'
out.write_text(json.dumps(canonical, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'received': len(source_rows), 'unique': len(rows), 'registered': sum(r['registered'] for r in rows), 'unregistered': sum(not r['registered'] for r in rows)}, ensure_ascii=False))
