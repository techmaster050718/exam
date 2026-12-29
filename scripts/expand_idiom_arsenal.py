#!/usr/bin/env python3
"""Expand existing LAKSHYA Idiom Arsenal from the supplied 300-expression list.

Preserves all 150 existing canonical entries and all 450 existing questions.
Idempotent: running again replaces only expansion-owned data cleanly.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from idiom_expansion.cat1_everyday import ENTRIES as CAT1
from idiom_expansion.cat2_work_money import ENTRIES as CAT2
from idiom_expansion.cat3_feelings_people import ENTRIES as CAT3
from idiom_expansion.cat4_talking_thinking import ENTRIES as CAT4
from idiom_expansion.cat5_life_time_problems import ENTRIES as CAT5

CATEGORIES = {
    "Everyday Idioms": CAT1,
    "Work, Money & Success": CAT2,
    "Feelings & People": CAT3,
    "Talking & Thinking": CAT4,
    "Life, Time & Problems": CAT5,
}

CATEGORY_SLUGS = {
    "Everyday Idioms": "everyday",
    "Work, Money & Success": "work",
    "Feelings & People": "feelings",
    "Talking & Thinking": "talking",
    "Life, Time & Problems": "life",
}

# Exact matches already in data/idiom-arsenal.json (num -> existing id)
EXISTING_EXACT = {
    20: "ia-hand-give-someone-a-hand",
    26: "ia-eye-keep-an-eye-on",
    76: "ia-money-pay-through-the-nose",
    77: "ia-money-save-for-a-rainy-day",
    101: "ia-face-face-the-music",
    108: "ia-head-keep-your-head-above-water",
    151: "ia-eye-turn-a-blind-eye",
    152: "ia-heart-wear-your-heart-on-your-sleeve",
    184: "ia-word-in-other-words",
    189: "ia-word-have-a-word-with",
    207: "ia-mind-bear-in-mind",
    209: "ia-mind-change-your-mind",
    211: "ia-mind-cross-your-mind",
    215: "ia-mind-in-two-minds",
    218: "ia-mind-keep-in-mind",
    222: "ia-mind-out-of-your-mind",
    226: "ia-mind-slip-your-mind",
    234: "ia-heart-change-of-heart",
    245: "ia-time-behind-the-times",
    249: "ia-time-for-the-time-being",
    250: "ia-time-from-time-to-time",
    255: "ia-time-make-up-for-lost-time",
    258: "ia-time-pressed-for-time",
    281: "ia-head-keep-your-head",
}

# Canonical variant matches already in data/idiom-arsenal.json (num -> existing id)
EXISTING_VARIANTS = {
    135: "ia-heart-heart-of-gold",
    156: "ia-eye-apple-of-ones-eye",
    175: "ia-word-a-man-of-his-word",
    188: "ia-word-word-of-mouth",
    190: "ia-word-the-last-word",
}

# Internal duplicates merged inside the 300 supplied list (num -> canonical num)
INTERNAL_MERGES = {
    213: 48,   # Get your head around -> Wrap your head around
    269: 97,   # Burn your bridges -> Burn bridges
    214: 128,  # Have second thoughts -> Second thoughts
    285: 163,  # No use crying over spilt milk -> Cry over spilt milk
    186: 185,  # To cut a long story short -> Make a long story short
}

# Routed out (ordinary single vocabulary word already in data/vocabulary-arsenal.json)
ROUTED_VOCAB = {187: "data/vocabulary-arsenal.json"}

# Explicit corrections noted in the task brief (applied to supplied list)
CORRECTED_NUMS = {
    4, 9, 18, 30, 39, 56, 69, 71, 72, 73, 101, 166, 176, 179, 190, 193, 219, 233, 270, 272, 280
}


def slugify(text: str) -> str:
    s = text.lower().replace("’", "").replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def norm_expr(text: str) -> str:
    s = text.lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def mask_expression_in_sentence(sentence: str, candidates: list[str]) -> str | None:
    """Replace target idiom or inflected phrase inside a sentence with a blank."""
    for expr in candidates:
        # Build a slightly flexible pattern for simple verb/pronoun inflection
        words = expr.strip().split()
        if not words:
            continue
        pat_parts = []
        for idx, w in enumerate(words):
            lw = w.lower()
            if lw in ("someone", "someone's", "your", "yourself", "oneself", "one's", "their", "his", "her"):
                if lw in ("someone's", "one's"):
                    pat_parts.append(r"(?:my|your|his|her|our|their|someone's|one's|[a-z]+'s)")
                elif lw in ("your", "his", "her", "their"):
                    pat_parts.append(r"(?:my|your|his|her|our|their)")
                elif lw in ("yourself", "oneself"):
                    pat_parts.append(r"(?:myself|yourself|himself|herself|ourselves|themselves|oneself)")
                else:
                    pat_parts.append(r"(?:me|you|him|her|us|them|someone|[A-Z][a-z]+)")
            elif idx == 0 and lw.isalpha() and len(lw) >= 3:
                pat_parts.append(re.escape(w) + r"(?:s|es|ed|ing)?")
            else:
                pat_parts.append(re.escape(w))
        pattern = r"\b" + r"\s+".join(pat_parts) + r"\b"
        match = re.search(pattern, sentence, flags=re.IGNORECASE)
        if match:
            return sentence[: match.start()] + "______" + sentence[match.end() :]
    return None


def assign_balanced_difficulties(n: int, rng: random.Random) -> list[str]:
    """Exact target split: 10% Easy, 30% Moderate, 40% Difficult, 20% Very Difficult."""
    c_easy = round(n * 0.10)
    c_mod = round(n * 0.30)
    c_diff = round(n * 0.40)
    c_vdiff = n - c_easy - c_mod - c_diff
    pool = (
        ["Easy"] * c_easy
        + ["Moderate"] * c_mod
        + ["Difficult"] * c_diff
        + ["Very Difficult"] * c_vdiff
    )
    rng.shuffle(pool)
    return pool


def main() -> None:
    rng = random.Random(20261229)

    input_items = json.loads((ROOT / "scripts" / "idiom_expansion_300_input.json").read_text(encoding="utf-8"))
    input_by_num = {item["num"]: item for item in input_items}
    assert len(input_items) == 300, f"Expected 300 supplied items, got {len(input_items)}"

    idiom_path = ROOT / "data" / "idiom-arsenal.json"
    q_path = ROOT / "data" / "idiom-arsenal-questions.json"
    dict_data = json.loads(idiom_path.read_text(encoding="utf-8"))
    q_data = json.loads(q_path.read_text(encoding="utf-8"))

    # Keep ONLY original 150 entries and original 450 questions on idempotent reruns
    base_entries = [e for e in dict_data["entries"] if e.get("source") != "EXPANSION_300_SUPPLIED"]
    base_questions = [q for q in q_data["questions"] if q.get("source") != "EXPANSION_300_SUPPLIED"]
    base_by_id = {e["id"]: e for e in base_entries}
    assert len(base_entries) == 150, f"Expected 150 base entries, got {len(base_entries)}"
    assert len(base_questions) == 450, f"Expected 450 base questions, got {len(base_questions)}"

    # Ensure existing entries keep clean tags/variants and requested enrichments
    for e in base_entries:
        e.setdefault("categoryTags", [e["category"]])
        e.setdefault("variants", [])

    # Merge the 29 already-existing expressions (24 exact + 5 canonical variants)
    merged_existing_records = []
    for mapping, reason in ((EXISTING_EXACT, "EXACT_EXISTING"), (EXISTING_VARIANTS, "CANONICAL_VARIANT_OF_EXISTING")):
        for num, eid in sorted(mapping.items()):
            item = input_by_num[num]
            target = base_by_id[eid]
            cat = item["category"]
            if cat not in target["categoryTags"]:
                target["categoryTags"].append(cat)
            expr = item["expression"]
            if norm_expr(expr) != norm_expr(target["expression"]):
                if expr not in target["variants"]:
                    target["variants"].append(expr)
            if eid == "ia-face-face-the-music":
                target["englishMeaning"] = "Face and accept the unpleasant consequences of one's actions or mistakes."
                target["figurativeMeaning"] = target["englishMeaning"]
                target["usageNote"] = "Often used after wrongdoing, failure, or poor judgement when accountability cannot be avoided."
            elif eid == "ia-word-the-last-word":
                target["englishMeaning"] = "Make the final remark in an argument or hold the final authority in a decision (also: the latest/most advanced example)."
                target["figurativeMeaning"] = target["englishMeaning"]
            merged_existing_records.append({
                "num": num,
                "supplied": expr,
                "category": cat,
                "action": reason,
                "canonicalId": eid,
                "canonicalExpression": target["expression"],
            })

    # Build new entries (265 unique entries)
    new_entries = []
    new_entry_ids = set(base_by_id.keys())
    all_tuples = []
    for cat_name, rows in CATEGORIES.items():
        for row in rows:
            all_tuples.append((cat_name, row))
    all_tuples.sort(key=lambda pair: pair[1][0])

    # Assert complete coverage of all 300 numbers
    accounted_nums = (
        set(EXISTING_EXACT)
        | set(EXISTING_VARIANTS)
        | set(INTERNAL_MERGES)
        | set(ROUTED_VOCAB)
        | {row[0] for _, row in all_tuples}
    )
    missing = set(range(1, 301)) - accounted_nums
    assert not missing, f"Unaccounted item numbers: {sorted(missing)}"
    assert len(all_tuples) == 265, f"Expected 265 genuinely new entries, got {len(all_tuples)}"

    # Process in batches of 50 and save checkpoints
    audit_path = ROOT / "reports" / "idiom-expansion-audit.json"
    audit_path.parent.mkdir(parents=True, exist_ok=True)
    processed_new = []

    for batch_start in range(0, len(all_tuples), 50):
        batch = all_tuples[batch_start : batch_start + 50]
        for cat_name, row in batch:
            num, canonical, variants, cls, register, difficulty, en_mean, hi_mean, ex1, ex2, usage_note, mistake = row
            eid = f"ia-{CATEGORY_SLUGS[cat_name]}-{slugify(canonical)}"
            if eid in new_entry_ids:
                eid = f"{eid}-{num}"
            assert eid not in new_entry_ids, f"Duplicate ID: {eid}"
            new_entry_ids.add(eid)

            # Check if supplied form differed -> add supplied form to variants automatically
            supplied_expr = input_by_num[num]["expression"]
            all_variants = list(variants)
            if norm_expr(supplied_expr) != norm_expr(canonical) and all(
                norm_expr(v) != norm_expr(supplied_expr) for v in all_variants
            ):
                all_variants.append(supplied_expr)

            entry = {
                "id": eid,
                "expression": canonical,
                "variants": all_variants,
                "category": cat_name,
                "categoryTags": [cat_name],
                "type": cls,
                "englishMeaning": en_mean,
                "hindiMeaning": hi_mean,
                "literalMeaning": "",
                "figurativeMeaning": en_mean,
                "examples": [ex1, ex2],
                "usageNote": usage_note,
                "similar": [],
                "opposite": [],
                "mistakes": [mistake],
                "register": register,
                "source": "EXPANSION_300_SUPPLIED",
                "sourceNumber": num,
                "verificationStatus": "CORRECTED_AND_STANDARDIZED" if num in CORRECTED_NUMS else "STANDARDIZED_EXPANSION_ENTRY",
                "difficulty": difficulty,
            }
            new_entries.append(entry)
            processed_new.append({
                "num": num,
                "id": eid,
                "supplied": supplied_expr,
                "canonical": canonical,
                "category": cat_name,
                "type": cls,
                "corrected": num in CORRECTED_NUMS,
            })

        # Save batch checkpoint
        audit_checkpoint = {
            "status": "IN_PROGRESS",
            "suppliedTotal": 300,
            "batchesCompleted": (batch_start // 50) + 1,
            "processedNew": len(new_entries),
            "pendingNew": len(all_tuples) - len(new_entries),
        }
        audit_path.write_text(json.dumps(audit_checkpoint, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Group new entries by category for realistic distractors
    by_cat: dict[str, list[dict]] = {}
    for e in new_entries:
        by_cat.setdefault(e["category"], []).append(e)

    # Generate 4 distinct MCQs per new entry (265 * 4 = 1,060 new MCQs)
    new_questions = []
    difficulties = assign_balanced_difficulties(len(new_entries) * 4, rng)
    d_idx = 0

    for entry in new_entries:
        eid = entry["id"]
        expr = entry["expression"]
        cat = entry["category"]
        mean = entry["englishMeaning"].rstrip(".")
        short_mean = mean.split(";")[0].strip()
        peers = [p for p in by_cat[cat] if p["id"] != eid]
        rng.shuffle(peers)

        def pick_unique_meanings(target_text: str, count: int = 3) -> list[str]:
            seen = {target_text.lower()}
            out = []
            for p in peers:
                m = p["englishMeaning"].rstrip(".").split(";")[0].strip()
                if m.lower() not in seen:
                    seen.add(m.lower())
                    out.append(m + ".")
                if len(out) == count:
                    break
            return out

        def pick_unique_exprs(target_expr: str, count: int = 3) -> list[str]:
            seen = {target_expr.lower()}
            out = []
            for p in peers:
                if p["expression"].lower() not in seen:
                    seen.add(p["expression"].lower())
                    out.append(p["expression"])
                if len(out) == count:
                    break
            return out

        def place_options(correct_opt: str, distractors: list[str], seed_key: str) -> tuple[list[str], int]:
            opts = [correct_opt] + distractors[:3]
            local_rng = random.Random(int(hashlib.md5(seed_key.encode()).hexdigest()[:8], 16))
            local_rng.shuffle(opts)
            return opts, opts.index(correct_opt)

        # 1. Direct Meaning
        opts, ans = place_options(short_mean + ".", pick_unique_meanings(short_mean), eid + "-meaning")
        new_questions.append({
            "id": f"{eid}-meaning",
            "entryId": eid,
            "format": "Direct Meaning",
            "difficulty": difficulties[d_idx],
            "category": cat,
            "source": "EXPANSION_300_SUPPLIED",
            "question": f'Which option best expresses the meaning of “{expr}”?',
            "options": opts,
            "answer": ans,
            "explanation": f'“{expr}” ({entry["type"]}) means: {entry["englishMeaning"]} ({entry["hindiMeaning"]}).',
        })
        d_idx += 1

        # 2. Expression Recall (identify expression from its meaning)
        opts, ans = place_options(expr, pick_unique_exprs(expr), eid + "-recall")
        new_questions.append({
            "id": f"{eid}-recall",
            "entryId": eid,
            "format": "Expression Recall",
            "difficulty": difficulties[d_idx],
            "category": cat,
            "source": "EXPANSION_300_SUPPLIED",
            "question": f'Select the expression that means: “{short_mean}.”',
            "options": opts,
            "answer": ans,
            "explanation": f'“{expr}” conveys the meaning “{short_mean}.” {entry["usageNote"]}',
        })
        d_idx += 1

        # 3. Contextual Application (sentence completion)
        candidates = [expr] + entry["variants"]
        masked = mask_expression_in_sentence(entry["examples"][0], candidates) or mask_expression_in_sentence(entry["examples"][1], candidates)
        if masked:
            prompt = f"Choose the most appropriate expression to complete the sentence:\n“{masked}”"
            opts, ans = place_options(expr, pick_unique_exprs(expr), eid + "-context")
            exp_text = f'Completed sentence: “{entry["examples"][0]}” — “{expr}” means {entry["englishMeaning"]}'
        else:
            prompt = f'In the sentence “{entry["examples"][0]}”, what does the expression “{expr}” imply?'
            opts, ans = place_options(short_mean + ".", pick_unique_meanings(short_mean), eid + "-context")
            exp_text = f'In this context, “{expr}” means {entry["englishMeaning"]}'
        new_questions.append({
            "id": f"{eid}-context",
            "entryId": eid,
            "format": "Contextual Application",
            "difficulty": difficulties[d_idx],
            "category": cat,
            "source": "EXPANSION_300_SUPPLIED",
            "question": prompt,
            "options": opts,
            "answer": ans,
            "explanation": exp_text,
        })
        d_idx += 1

        # 4. Usage Check (correct classification/register/usage statement)
        other1, other2, other3 = peers[0], peers[1], peers[2]
        correct_stmt = entry["examples"][1]
        # Construct realistic wrong-context sentences using peer idioms in the wrong scenario
        wrong_stmts = [
            f'To describe “{other1["englishMeaning"].rstrip(".").split(";")[0].lower()}”, the correct phrase is “{expr}”.',
            f'“{expr}” literally requires the reader to ignore its figurative sense and means: {other2["englishMeaning"].rstrip(".").split(";")[0].lower()}.',
            f'In standard exams, “{expr}” is interchangeable with “{other3["expression"]}” ({other3["englishMeaning"].rstrip(".").split(";")[0].lower()}).',
        ]
        opts, ans = place_options(correct_stmt, wrong_stmts, eid + "-usage")
        new_questions.append({
            "id": f"{eid}-usage",
            "entryId": eid,
            "format": "Usage Check",
            "difficulty": difficulties[d_idx],
            "category": cat,
            "source": "EXPANSION_300_SUPPLIED",
            "question": f'Which option shows the accurate usage of “{expr}”?',
            "options": opts,
            "answer": ans,
            "explanation": f'Correct usage: “{entry["examples"][1]}” Common mistake to avoid: {entry["mistakes"][0]}',
        })
        d_idx += 1

    # Validate all questions strictly
    q_ids = [q["id"] for q in base_questions + new_questions]
    assert len(q_ids) == len(set(q_ids)), "Duplicate question ID detected!"
    for q in new_questions:
        assert len(q["options"]) == 4, f"Expected 4 options for {q['id']}"
        assert len(set(o.lower() for o in q["options"])) == 4, f"Duplicate options in {q['id']}: {q['options']}"
        assert 0 <= q["answer"] < 4, f"Invalid answer index in {q['id']}"

    final_entries = base_entries + new_entries
    final_questions = base_questions + new_questions
    all_cats = sorted({e["category"] for e in final_entries})

    dict_data["version"] = "2.0"
    dict_data["suppliedExpressionCount"] = 150 + 300
    dict_data["categoryCount"] = len(all_cats)
    dict_data["entries"] = final_entries
    idiom_path.write_text(json.dumps(dict_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    q_data["uniqueQuestionCount"] = len(final_questions)
    q_data["questions"] = final_questions
    q_path.write_text(json.dumps(q_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Integrate searchable Revision Notes tables into data/revision/english/english-revision.md
    rev_path = ROOT / "data" / "revision" / "english" / "english-revision.md"
    rev_text = rev_path.read_text(encoding="utf-8")
    start_marker = "<!-- IDIOM_EXPANSION_300_START -->"
    end_marker = "<!-- IDIOM_EXPANSION_300_END -->"
    block_lines = [
        start_marker,
        "",
        "---",
        "",
        "## 5. IDIOM ARSENAL EXPANSION (5 CATEGORIES — CANONICAL REFERENCE)",
        "",
        "> Canonical expressions integrated with **Idiom Arsenal** (`idiom-arsenal.html`). Duplicates are merged into existing canonical entries without duplicating rows.",
        "",
    ]
    for cat_name in CATEGORIES:
        block_lines.append(f"### {cat_name}")
        block_lines.append("")
        block_lines.append("| Idiom or Phrase | English Meaning | Hindi Meaning | Example |")
        block_lines.append("| :--- | :--- | :--- | :--- |")
        cat_rows = [e for e in new_entries if e["category"] == cat_name]
        for e in cat_rows:
            safe_expr = e["expression"].replace("|", "/")
            safe_en = e["englishMeaning"].replace("|", "/")
            safe_hi = e["hindiMeaning"].replace("|", "/")
            safe_ex = e["examples"][0].replace("|", "/")
            block_lines.append(f"| **{safe_expr}** *({e['type']})* | {safe_en} | {safe_hi} | {safe_ex} |")
        block_lines.append("")
    block_lines.append(end_marker)
    block = "\n".join(block_lines)

    if start_marker in rev_text and end_marker in rev_text:
        pattern = re.escape(start_marker) + r".*?" + re.escape(end_marker)
        rev_text = re.sub(pattern, block, rev_text, flags=re.DOTALL)
    else:
        rev_text = rev_text.rstrip() + "\n\n" + block + "\n"
    rev_path.write_text(rev_text, encoding="utf-8")

    # Non-idiom classification count
    non_idioms = [e for e in new_entries if e["type"] != "Idiom"]
    diff_counts = Counter(q["difficulty"] for q in new_questions)
    type_counts = Counter(e["type"] for e in new_entries)

    audit = {
        "status": "COMPLETE",
        "metrics": {
            "suppliedExpressions": 300,
            "alreadyExistingExact": len(EXISTING_EXACT),
            "canonicalVariantsMergedIntoExisting": len(EXISTING_VARIANTS),
            "internalDuplicatesMerged": len(INTERNAL_MERGES),
            "routedSingleVocabularyWords": len(ROUTED_VOCAB),
            "meaningsOrFormsCorrected": len(CORRECTED_NUMS),
            "nonIdiomsReclassified": len(non_idioms) + len(ROUTED_VOCAB),
            "genuinelyNewExpressions": len(new_entries),
            "newMcqsGenerated": len(new_questions),
            "verifiedNewMcqs": len(new_questions),
            "unresolvedEntries": 0,
            "finalUniqueIdiomCount": len(final_entries),
            "finalTotalQuestionCount": len(final_questions),
        },
        "newClassificationBreakdown": dict(type_counts),
        "newMcqDifficultyDistribution": {
            k: {"count": v, "percent": round(v / len(new_questions) * 100, 1)}
            for k, v in diff_counts.items()
        },
        "mergedExisting": merged_existing_records,
        "internalMerges": [
            {"num": k, "supplied": input_by_num[k]["expression"], "mergedIntoNum": v, "canonical": input_by_num[v]["expression"]}
            for k, v in sorted(INTERNAL_MERGES.items())
        ],
        "routedVocabularyWords": [
            {"num": k, "word": input_by_num[k]["expression"], "routedTo": v, "alreadyPresent": True}
            for k, v in sorted(ROUTED_VOCAB.items())
        ],
        "batches": 6,
        "processedEntries": processed_new,
    }
    audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(audit["metrics"], indent=2))
    print("Difficulty split:", json.dumps(audit["newMcqDifficultyDistribution"], indent=2))
    print("Classifications:", json.dumps(audit["newClassificationBreakdown"], indent=2))


if __name__ == "__main__":
    main()
