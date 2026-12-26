"""Assemble and validate the CGCAT 550-Question Advanced Practice Paper."""

import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from latest_papers.cgcat550.sec1_english import get_english, SEC_ENGLISH
from latest_papers.cgcat550.sec2_reasoning import get_reasoning, SEC_REASONING
from latest_papers.cgcat550.sec3_maths_science import get_maths_science, SEC_MATHS, SEC_SCIENCE
from latest_papers.cgcat550.sec4_gk import get_gk, SEC_GK

PAPER_ID = "latest-cgcat-advanced-550"
OUT_PATH = os.path.join("data", f"{PAPER_ID}.json")


def build():
    eng = get_english()
    rea = get_reasoning()
    ms = get_maths_science()
    maths = [x for x in ms if x["section"] == SEC_MATHS]
    sci = [x for x in ms if x["section"] == SEC_SCIENCE]
    gk = get_gk()

    raw_sections = [
        (SEC_ENGLISH, eng, 100),
        (SEC_REASONING, rea, 150),
        (SEC_MATHS, maths, 100),
        (SEC_SCIENCE, sci, 100),
        (SEC_GK, gk, 100),
    ]

    sections = []
    seen_nums = set()
    ans_counter = Counter()
    flagged = 0
    total = 0

    for sec_name, items, expected in raw_sections:
        assert len(items) == expected, f"{sec_name}: expected {expected}, got {len(items)}"
        out_qs = []
        for it in items:
            num = it["num"]
            assert num not in seen_nums, f"Duplicate Q number: {num}"
            seen_nums.add(num)
            assert len(it["options"]) == 4, f"Q{num}: expected 4 options"
            assert all(str(o).strip() for o in it["options"]), f"Q{num}: empty option"
            assert it["answer"] in (0, 1, 2, 3), f"Q{num}: invalid answer {it['answer']}"

            ans_counter[it["answer"]] += 1
            if it["reviewRequired"]:
                flagged += 1
            total += 1

            q_obj = {
                "id": f"{PAPER_ID}-q-{num:03d}",
                "type": "MCQ",
                "section": sec_name,
                "topic": it["topic"],
                "subtopic": it["topic"],
                "q": it["q"].strip(),
                "options": [str(o).strip() for o in it["options"]],
                "answer": int(it["answer"]),
                "explanation": it["explanation"].strip(),
                "sourceType": "PDF_IMPORTED",
                "sourceLabel": "USER_PROVIDED_PDF",
                "exam": "Indian Coast Guard (CGCAT) / CDS / AFCAT / SSC",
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

    assert total == 550, f"Expected 550 questions, got {total}"
    assert seen_nums == set(range(1, 551)), f"Missing/extra numbers: {sorted(set(range(1, 551)) - seen_nums)}"

    payload = {
        "id": PAPER_ID,
        "title": "Indian Coast Guard (CGCAT) — 550-Question Advanced Practice Paper",
        "subtitle": "English (100) · Reasoning & Numerical Ability (150) · Maths Aptitude (100) · General Science (100) · GK & Current Affairs (100)",
        "exam": "Indian Coast Guard (CGCAT) / CDS / AFCAT / SSC & Defence Exams",
        "paperSubject": "CGCAT Full Practice",
        "sourceType": "PDF_IMPORTED",
        "sourceLabel": "USER_PROVIDED_PDF",
        "source": "User-provided 34-page CGCAT 550-Question Advanced Practice Paper (No Answers / Practice Copy)",
        "sourceAnswerKeyProvided": False,
        "answerSourceNote": (
            "Source PDF contains Questions Only (no official answer key). "
            "Answers and concise explanations were derived independently; "
            "ambiguous or time-sensitive items are marked reviewRequired=true."
        ),
        "verificationStatus": "PDF_IMPORTED_SOLVED_NO_OFFICIAL_KEY",
        "questionCount": total,
        "sections": sections,
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"[OK] {OUT_PATH}: {total} Qs | {len(sections)} sections | ans={dict(sorted(ans_counter.items()))} | flagged={flagged}")


if __name__ == "__main__":
    build()
