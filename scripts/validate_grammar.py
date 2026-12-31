"""Offline consistency and near-duplicate checks. Does not certify linguistic correctness."""

import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

bank = json.loads(Path("data/grammar.json").read_text())
report = json.loads(Path("reports/english-grammar-mastery-progress.json").read_text())


def words(s):
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"\b[A-Z][a-z]+\b|\d+", " ", s)
    return tuple(re.findall("[a-zऀ-ॿ]+", s.lower()))


index = defaultdict(set)


def parts(s):
    seq = words(s)
    return set(zip(seq, seq[1:], seq[2:]))


def add(s):
    if not isinstance(s, str):
        return
    for part in parts(s):
        index[part].add(s)


def walk(v):
    if isinstance(v, list):
        for item in v:
            walk(item)
    elif isinstance(v, dict):
        for k, item in v.items():
            if k in ["q", "question", "questionText", "passage"]:
                add(item)
            elif isinstance(item, (dict, list)):
                walk(item)


for p in Path("data").rglob("*.json"):
    if p.name != "grammar.json":
        walk(json.loads(p.read_text(encoding="utf-8-sig")))


def check(s):
    tokens = parts(s)
    if len(tokens) < 5:
        return
    hits = Counter(t for part in tokens for t in index.get(part, ()))
    for other, n in hits.most_common(5):
        if n >= 0.87 * len(tokens) and len(tokens) > 6:
            raise AssertionError((s, other[:160]))


keys = Counter()
groups = defaultdict(list)
seen = set()
for q in bank:
    stem = q["q"]
    assert stem not in seen
    seen.add(stem)
    assert (
        len(set(q["options"])) == 4 and q["options"][q["answer"]] not in q["incorrect"]
    )
    assert len(q["incorrect"]) == 3 and all(q["incorrect"].values())
    assert q["corrected"] and q["rule"] and q["sourceType"] == "ADVANCED_PRACTICE"
    keys[q["answer"]] += 1
    if "passage" in q:
        groups[q["passageId"]].append(q)
        continue
    raw = re.split(r" Show | Express ", stem)[0].removeprefix(
        "Select the passive preserving the original meaning and verb form. "
    )
    check(raw)
    check(q["corrected"])
    add(raw)
    if len(words(q["corrected"])) >= 9:
        add(q["corrected"])
for title, qs in groups.items():
    passage = qs[0]["passage"]
    assert all(q["passage"] == passage for q in qs)
    for i, q in enumerate(qs, 1):
        assert q["blank"] == i
        passage = passage.replace(f"({i}) ___", q["options"][q["answer"]])
    assert len(qs) == 10 and "___" not in passage
    check(passage)
    add(passage)
    assert 180 <= len(passage.split()) <= 350, (title, len(passage.split()))
    print(title, len(passage.split()))
assert len(bank) == len({q["id"] for q in bank}) == report["accepted"]
assert Counter(q["category"] for q in bank) == report["counts"]
assert max(keys.values()) - min(keys.values()) <= 1
print(len(bank), "structurally valid questions", keys)

assert len(groups) == 30
assert Counter(q["difficulty"] for q in bank) == report["difficulty"]
assert not any(report["pendingByCategory"].values())
assert len(bank) == 1850
expected = [[q["id"], q["category"], q["ruleId"], q["answer"]] for q in bank]
assert expected == json.loads(Path("data/grammar-index.json").read_text())
for q in bank:
    key = q["options"][q["answer"]]
    assert all(
        k in q["explanation"] and why in q["explanation"]
        for k, why in q["incorrect"].items()
    )
    assert q["corrected"] in q["explanation"]
    assert not any(token in q["corrected"] for token in ["@@", "___", "*", "#"])
    if q.get("passageId"):
        assert key in q["corrected"]
    if q["q"].count("___") > 1:
        assert key == q["corrected"]
    if q["q"].startswith("Locate the error"):
        parts = re.split(r"\[[ABC]\] ", q["q"])[1:]
        current = " ".join(v.removesuffix(" / ") for v in parts)
        if key == "No error":
            assert current == q["corrected"]
        else:
            idx = "ABC".index(key)
            assert current != q["corrected"]
            for i, part in enumerate(parts):
                if i != idx:
                    assert part.removesuffix(" / ") in q["corrected"], q["id"]
print("Index, totals, answer explanations and corrected segments passed")


# Flag substantial content-word overlap even where word order differs.
def concepts(question):
    sample = question["corrected"]
    if len(sample.split()) < 4 and question["category"] != "Tenses":
        sample = question["q"]
    return {
        re.sub("(ing|ed|s)$", "", token)
        for token in re.findall("[a-z]+", sample.lower())
        if len(token) > 3
    }


features = [concepts(q) for q in bank]
frequency = Counter(token for sample in features for token in sample)
content = [{token for token in sample if frequency[token] < 45} for sample in features]
for i, terms in enumerate(content):
    for j, other in enumerate(content[:i]):
        if bank[i].get("passageId", "-") == bank[j].get("passageId", ""):
            continue
        overlap = len(terms & other)
        if overlap >= 2 and overlap > 0.58 * len(terms | other):
            raise AssertionError(
                ("Review semantic overlap", bank[i]["id"], bank[j]["id"])
            )
print("No flagged content-word overlaps")
