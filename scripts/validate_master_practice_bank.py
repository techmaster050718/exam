#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path
import re

p=Path(__file__).resolve().parents[1]/'data/master-aptitude-reasoning-science.json'
d=json.loads(p.read_text(encoding='utf8')); q=[x for s in d['sections'] for x in s['questions']]
assert len(q)==2800, f'expected 2800, got {len(q)}'
assert len({x['id'] for x in q})==len(q), 'duplicate IDs'
assert all(len(x['options'])==4 and 0<=x['answer']<4 and x['explanation'].strip() for x in q), 'invalid options, answer or explanation'
normalise=lambda text: re.sub(r'\s+',' ',text.strip().lower())
assert len({normalise(x['q']) for x in q})==len(q), 'duplicate question text'
dist=Counter(x['difficulty'] for x in q)
assert dist=={'Easy':560,'Moderate':1120,'Hard':1120}, dist
assert all(x['topic'] and x['examTags'] and x['questionType'] for x in q), 'missing filter metadata'
report={'total':len(q),'by_category':{s['name']:len(s['questions']) for s in d['sections']},'difficulty':dict(dist),'topic_coverage':{s['name']:len({x['topic'] for x in s['questions']}) for s in d['sections']},'status':'PASS'}
out=Path(__file__).resolve().parents[1]/'audit-reports/master-practice-audit.json'; out.parent.mkdir(exist_ok=True); out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
