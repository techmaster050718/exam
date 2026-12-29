"""Check saved SSC CPO audit decisions, calculations and section boundaries."""
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'reports'


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def solve(q):
    stem = q['q']
    numbers = list(map(int, re.findall(r'\d+', stem)))
    if stem.startswith('What is the mean of'):
        length, start = numbers
        return f'{(2 * start + length - 1) / 2:g}'
    if stem.startswith('An article costs'):
        cost, percent = numbers
        return f'₹{cost + cost * percent / 100:g}'
    if stem.startswith('Simplify:'):
        a, b, c, d, e = numbers
        return str((a+b)*(c-d)+e)
    if stem.startswith('Find the total surface area'):
        r, h = numbers[:2]
        return str(round(Fraction(22, 7) * (2*r*r + 2*r*h)))
    if stem.startswith('A vehicle covers'):
        distance, hours = numbers
        return f'{distance/hours:.2f} km/h'
    if stem.startswith('Find the next number:'):
        steps = {y-x for x, y in zip(numbers, numbers[1:])}
        assert len(steps) == 1
        return str(numbers[-1] + steps.pop())
    if stem.startswith('Missing number:'):
        return str(2*numbers[2] - numbers[-1])
    if stem.startswith('With no ties'):
        return str(sum(numbers)-1)
    if stem.startswith('A is 2 ranks'):
        a, b, c = numbers
        return f'{b+c-a} ranks above A'
    if stem.startswith('Each letter moves'):
        letter = stem.split('does ')[1][0]
        return chr(ord(letter)+3)
    if q['topic'] == 'Clock':
        hour, minute = numbers
        delta = (30*hour - 5.5*minute) % 360
        return f'{min(delta,360-delta):g}'
    if q['topic'] == 'Visual Series':
        tree = ElementTree.parse(ROOT / q['img'])
        rotations = [int(re.search(r'rotate\((\d+)\)', p.attrib['transform'])[1])
                     for p in tree.findall('{*}path')]
        steps = {(b-a) % 360 for a, b in zip(rotations, rotations[1:])}
        assert len(rotations) == 4 and len(steps) == 1
        return ['up', 'right', 'down', 'left'][((rotations[-1]+steps.pop()) % 360)//90]
    return None


def main():
    batches = [load(f) for f in sorted(REPORTS.glob('cpo-batch-*.json'))]
    assert len(batches) == 34 and all(len(b) == 100 for b in batches)
    original = {r['id']: r for batch in batches for r in batch}
    retired = load(REPORTS / 'ssc-cpo-retired-repeats.json')
    assert len(original) == 3400
    added = {r['canonicalId'] for r in load(REPORTS / 'ssc-cpo-extra-coverage.json')}
    active, prompts = set(), {}
    difficulty, distribution = Counter(), Counter()
    topics = defaultdict(lambda: [0, 0, 0])
    sources = load(REPORTS / 'ssc-cpo-sources.json')
    papers = [p for p in load(ROOT / 'data/papers.json') if p.get('sscCpo')]
    solved = 0
    for paper in papers:
        doc = load(ROOT / paper['file'])
        stage = {'Paper-I': 0, 'Paper-II': 1, None: 2}[doc.get('paperType')]
        distribution[stage] += 1
        sections = doc['sections']
        sizes = [len(s['questions']) for s in sections]
        assert len(sizes) == 4 and sum(sizes) == paper['questionCount']
        if stage < 2:
            assert sizes == [[25]*4, [20, 20, 20, 100]][stage]
            assert [s['durationMin'] for s in sections] == [[15]*4, [20, 20, 20, 60]][stage]
            assert (paper['durationMin'],paper['correctMark'],paper['negativeMark']) == [(60,1,.25),(120,2,.5)][stage]
        seen = set()
        for i, section in enumerate(sections):
            subject = ['Reasoning','General Awareness','Quantitative Aptitude','English'][i]
            for q in section['questions']:
                if q['id'] not in added:
                    assert original[q['id']]['subject'] == subject
                assert q['id'] not in active and q['id'] not in retired
                active.add(q['id'])
                assert q['sourceType'] == 'PRACTICE' and not q['reviewRequired']
                if i == 1 or 'referenceUrl' in q:
                    assert q['referenceUrl'] in sources
                assert q['q'].strip() and q['explanation'].strip()
                assert len(q['options']) == len({o.lower().strip() for o in q['options'] if o.strip()}) == 4
                assert 0 <= q['answer'] < 4
                if q['topic'] in ('Reading Comprehension','Cloze'):
                    assert q['passage'].strip()
                key = (q['q'], q.get('passage'), q.get('img'))
                assert key not in seen, q['id']
                seen.add(key)
                answer = q['options'][q['answer']]
                assert prompts.setdefault(key, answer) == answer
                expected = solve(q)
                if expected is not None:
                    assert expected == answer, (q['id'],expected,answer)
                    solved += 1
                difficulty[q['difficulty']] += 1
                topics[subject,q['topic']][stage] += 1
    assert distribution == {0:10,1:10,2:1}
    assert active | set(retired) == set(original) | added and set(retired.values()) <= active
    print('Active', len(active), 'Retired', len(retired), 'Distinct prompts', len(prompts))
    print('Independently recomputed active calculations and diagrams', solved)
    print('Difficulty', dict(difficulty))
    return topics


if __name__ == '__main__':
    main()
