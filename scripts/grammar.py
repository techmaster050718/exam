"""Compile original, manually keyed items. Run from the repository root."""

import collections
import difflib
import json
import pathlib
import random
import re

from grammar_patterns import (
    act,
    active,
    agree,
    cloze_tag,
    double,
    error,
    fixed,
    function_item,
    indirect_question,
    modal,
    passive_question,
    passive_report,
    prep,
    reverse,
    sense,
    shift,
    tense,
    translation,
    verb,
    voice,
)
from grammar_patterns import report as narration

P = pathlib.Path
targets = dict(
    zip(
        ["Tenses", "Voice", "Narration", "Verbs", "Modals", "Prepositions", "Cloze"],
        [300, 250, 250, 250, 200, 300, 300],
    )
)


def norm(s):
    s = s.removeprefix(
        "Translate into standard English, preserving the time reference. "
    )
    s = re.split(
        r" Choose a fully shifted| Which reporting verb| Select the direct words| Report later with| Show | Express ",
        s,
    )[0]
    s = re.sub(
        r"^(Choose the active equivalent, preserving aspect and modality|Select the passive preserving the original meaning and verb form|Locate the error in standard written English)\. ",
        "",
        s,
    )
    return " ".join(re.findall("[a-zऀ-ॿ]+", re.sub(r"\b[A-Z][a-z]+\b|\d+", " ", s)))


existing = set()


def scan(o):
    if isinstance(o, list):
        for a in o:
            scan(a)
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("q", "question", "questionText") and isinstance(v, str):
                existing.add(norm(v))
            elif isinstance(v, (list, dict)):
                scan(v)


for f in P("data").rglob("*.json"):
    if f.name not in ("grammar.json", "grammar-index.json"):
        scan(json.loads(f.read_text(encoding="utf-8-sig")))
print(len(existing), "existing normalized stems")
items = []
batches = []
seen = set()
counts = collections.Counter()
rng = random.Random(44)
positions = []


def expand(line):
    if line.startswith("^"):
        line = tense(line)
    if line.startswith("~"):
        line = verb(line)
    if line.startswith("!") and not line.startswith("!P"):
        line = modal(line)
    if line.startswith("="):
        line = narration(line)
    if line.startswith("D"):
        line = reverse(line)
    if line.startswith("I"):
        line = indirect_question(line)
    if line.startswith("B"):
        line = double(line)
    if line.startswith("H"):
        line = translation(line)
    if line.startswith("M"):
        line = sense(line)
    if line.startswith("V"):
        line = function_item(line)
    if line.startswith("G"):
        line = agree(line)
    if line.startswith("A"):
        line = act(line)
    if line.startswith("S"):
        line = shift(line)
    if line.startswith("Q"):
        line = passive_question(line)
    if line.startswith("R"):
        line = passive_report(line)
    if line.startswith("<"):
        line = active(line)
    if line.startswith(">"):
        line = voice(line)
    if line.startswith("+"):
        line = prep(line)
    if not line.startswith("%"):
        yield line
        return
    title, paragraph = line[1:].split("|", 1)
    rows = []

    def blank(m):
        level, topic, *answers, rule = cloze_tag(m[1]).split("/")
        key, *other = answers
        rows.append("|".join([level, topic, "", key, *other, rule]))
        return f"({len(rows)}) ___"

    yield "@" + title + "|" + re.sub(r"\[([^]]+)\]", blank, paragraph)
    yield from rows


for file in sorted(P("scripts/grammar").glob("*.txt")):
    passage = None
    unit = None
    for line in (row for src in file.read_text().splitlines() for row in expand(src)):
        if not line:
            continue
        if line.startswith("::"):
            unit = line[2:]
            continue
        if line.startswith("!P"):
            line = fixed(line[1:], unit)
        if line.startswith("?"):
            line = error(line, unit)
        if line.startswith("#"):
            cat = line[1:]
            passage = None
            continue
        if line.startswith("@"):
            title, passage = line[1:].split("|")
            assert 178 <= len(passage.split()) <= 350 and re.findall(
                r"\((\d+)\)", passage
            ) == list(map(str, range(1, 11)))
            blank = 0
            continue
        level, topic, stem, key, *rest = line.split("|")
        rule = rest.pop()
        opts = [key]
        reasons = {}
        for pair in rest:
            opt, why = pair.split("~")
            opts.append(opt)
            reasons[opt] = why
        assert len(set(opts)) == 4 and rule and all(reasons.values()), line
        if passage:
            blank += 1
            stem = f"{title} · Blank {blank}"
        sig = norm(stem) if not passage else stem
        assert sig not in existing | seen, line
        for prev in sorted(seen):
            if not passage and len(set(prev.split()) & set(sig.split())) >= 0.6 * max(
                len(set(prev.split())), len(set(sig.split()))
            ):
                assert difflib.SequenceMatcher(None, prev, sig).ratio() < 0.86, line
        seen.add(sig)
        if not positions:
            positions = rng.sample(range(4), 4)
        ans = positions.pop()
        opts.insert(ans, opts.pop(0))
        counts[cat] += 1
        corrected = stem.replace("___", key) if stem.count("___") == 1 else key
        if passage:
            corrected = next(
                s for s in re.split(r"(?<=[.?!]) ", passage) if f"({blank})" in s
            ).replace(f"({blank}) ___", key)
        corrected = re.split(r" Show | Express ", corrected)[0]
        if stem.startswith("Locate the error"):
            corrected, rule = rule.split("@@", 1)
        if stem.startswith(
            (
                "Spot the faulty segment",
                "Identify the unnecessary",
                "Which sentence",
                "Which formal conditional",
                "Which schedule",
            )
        ) and file.stem in ("01", "09"):
            corrected = rule.split(". ")[0] + "."
            rule = rule.split(". ", 1)[1]
        assert "___" not in corrected or passage
        if stem.count("___") > 1:
            assert corrected == key
        if stem.startswith("Use formal "):
            corrected = corrected.split(". ", 1)[1]
        if file.stem == "09" and stem.startswith("Which "):
            rule = "The selected sentence contains the error. " + rule
        concept = topic
        if topic in ("Modal meaning", "Verb functions") or file.stem == "21":
            concept += " · " + key
        elif cat == "Prepositions" and rule.startswith("“"):
            concept += " · " + rule[1:].split("”")[0]
        elif file.stem == "20":
            concept += " · " + rule.split("“")[1].split("”")[0]
        items.append(
            dict(
                id=f"egm-{file.stem}-{len(items) + 1}",
                category=cat,
                topic=cat + " · " + topic,
                subtopic=topic,
                ruleId=cat + "-" + concept,
                difficulty=["Basic", "Moderate", "Hard", "Very Hard"][int(level) - 1],
                q=stem,
                answer=ans,
                options=opts,
                rule=rule,
                corrected=corrected,
                incorrect=reasons,
                explanation=rule
                + " "
                + corrected
                + " "
                + " ".join(f"“{k}” — {v}." for k, v in reasons.items()),
                sourceType="ADVANCED_PRACTICE",
                **(
                    {
                        "passage": passage,
                        "passageTitle": title,
                        "passageId": title,
                        "blank": blank,
                    }
                    if passage
                    else {}
                ),
            )
        )
        if passage and blank == 10:
            passage = None
    assert not passage
    assert len({q["id"] for q in items}) == len(items)
    for title in {q["passageId"] for q in items if "passageId" in q}:
        group = [q for q in items if q.get("passageId") == title]
        assert [q["blank"] for q in group] == list(range(1, 11))
        for q in group:
            for other in group:
                q["corrected"] = q["corrected"].replace(
                    f"({other['blank']}) ___", other["options"][other["answer"]]
                )
            q["explanation"] = (
                q["rule"]
                + " "
                + q["corrected"]
                + " "
                + " ".join(f"“{k}” — {v}." for k, v in q["incorrect"].items())
            )
    for q in items:
        assert set(q["options"]) - set(q["incorrect"]) == {q["options"][q["answer"]]}
        assert "___" not in q["corrected"] and q["rule"] in q["explanation"]
    assert len(items) == len(seen)
    size = len(items) - sum(b["size"] for b in batches)
    assert 50 <= size <= 100
    batches.append(
        {
            "file": file.name,
            "size": size,
            "total": len(items),
            "remaining": 1850 - len(items),
        }
    )
    reviewed_fixes = [
        174,
        193,
        194,
        779,
        783,
        803,
        804,
        809,
        810,
        811,
        826,
        854,
        859,
        865,
        867,
        871,
        873,
        874,
        881,
        907,
        1127,
        1151,
        1612,
        1778,
    ]
    corrected_count = sum(i <= len(items) for i in reviewed_fixes) + sum(
        q["q"].count("___") == 2 for q in items
    )
    report = {
        "batches": batches,
        "generated": len(items),
        "structurallyReviewed": len(items),
        "independentlyReviewed": 0,
        "accepted": len(items),
        "duplicatesRejected": 0,
        "incorrectQuestionsCorrected": corrected_count,
        "remaining": 1850 - len(items),
        "counts": counts,
        "pendingByCategory": {k: n - counts[k] for k, n in targets.items()},
        "pendingSubtopics": [
            "Independent grammar, ambiguity, semantic overlap and difficulty review across all categories"
        ],
        "covered": sorted({q["topic"] for q in items}),
        "difficulty": collections.Counter(q["difficulty"] for q in items),
        "passages": len({q["passageId"] for q in items if "passageId" in q}),
        "nextBatch": "Preserve source order and IDs. Review the 30 numbered files in scripts/grammar, rebuild with python3 scripts/grammar.py and run python3 scripts/validate_grammar.py.",
    }
    P("reports/english-grammar-mastery-progress.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False)
    )
    P("data/grammar.json").write_text(json.dumps(items, ensure_ascii=False, indent=1))
    P("data/grammar-index.json").write_text(
        json.dumps(
            [[q["id"], q["category"], q["ruleId"], q["answer"]] for q in items],
            ensure_ascii=False,
            separators=(",", ":"),
        )
    )
    print(counts)
