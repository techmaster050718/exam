"""Assemble and validate the 500-question Quant & Reasoning Mastery workbook."""

import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from latest_papers.qr500.sec_a_b import get_section_a, get_section_b, SECTION_A, SECTION_B
from latest_papers.qr500.sec_c_d_e import get_section_c, get_section_d, get_section_e, SECTION_C, SECTION_D, SECTION_E
from latest_papers.qr500.sec_f_g import get_section_f, get_section_g, SECTION_F, SECTION_G

PAPER_ID = "latest-quant-reasoning-mastery-500"
OUT_PATH = os.path.join("data", f"{PAPER_ID}.json")


def build():
    raw_sections = [
        (SECTION_A, get_section_a()),
        (SECTION_B, get_section_b()),
        (SECTION_C, get_section_c()),
        (SECTION_D, get_section_d()),
        (SECTION_E, get_section_e()),
        (SECTION_F, get_section_f()),
        (SECTION_G, get_section_g()),
    ]

    sections = []
    seen_nums = set()
    diff_counter = Counter()
    ans_counter = Counter()
    flagged = 0
    total = 0

    expected_counts = {
        SECTION_A: 55,
        SECTION_B: 100,
        SECTION_C: 55,
        SECTION_D: 50,
        SECTION_E: 70,
        SECTION_F: 45,
        SECTION_G: 125,
    }

    for sec_name, items in raw_sections:
        assert len(items) == expected_counts[sec_name], f"{sec_name}: expected {expected_counts[sec_name]}, got {len(items)}"
        out_qs = []
        for it in items:
            num = it["num"]
            assert num not in seen_nums, f"Duplicate Q number: {num}"
            seen_nums.add(num)
            assert len(it["options"]) == 4, f"Q{num}: bad options len"
            assert all(str(o).strip() for o in it["options"]), f"Q{num}: empty option"
            assert it["answer"] in (0, 1, 2, 3), f"Q{num}: invalid answer {it['answer']}"
            assert it["difficulty"] in ("EASY", "MEDIUM", "HARD"), f"Q{num}: bad difficulty"

            diff_counter[it["difficulty"]] += 1
            ans_counter[it["answer"]] += 1
            if it["reviewRequired"]:
                flagged += 1
            total += 1

            q_obj = {
                "id": f"{PAPER_ID}-q-{num:03d}",
                "type": "MCQ",
                "section": sec_name,
                "topic": sec_name,
                "subtopic": sec_name,
                "difficulty": it["difficulty"],
                "q": it["q"].strip(),
                "options": [str(o).strip() for o in it["options"]],
                "answer": int(it["answer"]),
                "explanation": it["explanation"].strip(),
                "sourceType": "TEXT_IMPORTED",
                "sourceLabel": it["sourceTag"],
                "exam": "CGCAT / CDS / AFCAT / IBPS / SBI / SSC / RRB",
                "sourceAnswerKeyProvided": False,
                "sourceAnswer": None,
                "verifiedAnswerIndex": int(it["answer"]),
                "reviewRequired": bool(it["reviewRequired"]),
                "reviewReason": it["reviewReason"],
            }
            if it.get("passage"):
                q_obj["passage"] = it["passage"].strip()
                q_obj["passageTitle"] = it.get("passageTitle") or sec_name
            out_qs.append(q_obj)
        sections.append({"name": sec_name, "questions": out_qs})

    assert total == 500, f"Expected 500 total questions, got {total}"
    assert seen_nums == set(range(1, 501)), f"Missing/extra question numbers: {sorted(set(range(1, 501)) - seen_nums)}"
    assert diff_counter["EASY"] == 125, f"Expected 125 EASY, got {diff_counter['EASY']}"
    assert diff_counter["MEDIUM"] == 150, f"Expected 150 MEDIUM, got {diff_counter['MEDIUM']}"
    assert diff_counter["HARD"] == 225, f"Expected 225 HARD, got {diff_counter['HARD']}"

    payload = {
        "id": PAPER_ID,
        "title": "Quantitative Aptitude & Reasoning Mastery — 500 Verified Questions",
        "subtitle": "Sections A–G: Profit & Loss, Seating & Puzzles, Blood Relations, Analogy, TSD, Boats & Streams, General Reasoning (125E / 150M / 225H)",
        "exam": "ICG CGCAT / CDS / AFCAT / IBPS / SBI / SSC / RRB",
        "paperSubject": "Quantitative Aptitude & Reasoning",
        "sourceType": "TEXT_IMPORTED",
        "sourceLabel": "USER_PROVIDED_WORKBOOK",
        "source": "User-provided 500-question Practice Workbook (Sections A–G, Q1–Q500)",
        "sourceAnswerKeyProvided": False,
        "answerSourceNote": (
            "Workbook text contained Questions Only (no official answer key). "
            "Answers and concise derivations were computed and verified; "
            "items with missing figures or source inconsistencies are flagged with reviewRequired=true."
        ),
        "verificationStatus": "TEXT_IMPORTED_SOLVED_NO_OFFICIAL_KEY",
        "questionCount": total,
        "difficultyBreakdown": dict(diff_counter),
        "sections": sections,
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"[OK] {OUT_PATH}: {total} Qs | {len(sections)} sections | diff={dict(diff_counter)} | ans={dict(sorted(ans_counter.items()))} | flagged={flagged}")


if __name__ == "__main__":
    build()
