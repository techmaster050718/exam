"""Shared schema builder and validation helpers for Latest Papers PDF import."""

import json
import os
from collections import Counter


def make_q(
    paper_id: str,
    num: int,
    section: str,
    q: str,
    options: list,
    answer: int,
    topic: str = None,
    explanation: str = "",
    passage: str = None,
    passage_title: str = None,
    review_required: bool = False,
    review_reason: str = None,
    directions: str = None,
):
    assert len(options) == 4, f"{paper_id} Q{num}: expected 4 options, got {len(options)}"
    assert answer in (0, 1, 2, 3), f"{paper_id} Q{num}: invalid answer {answer}"
    item = {
        "id": f"{paper_id}-q-{num:03d}",
        "type": "MCQ",
        "section": section,
        "topic": topic or section,
        "subtopic": topic or section,
        "q": q.strip(),
        "options": [str(o).strip() for o in options],
        "answer": int(answer),
        "explanation": explanation.strip() if explanation else f"Correct option is ({chr(97 + answer)}) {str(options[answer]).strip()}.",
        "sourceType": "PDF_IMPORTED",
        "sourceLabel": "USER_PROVIDED_PDF",
        "exam": "CDS English",
        "sourceAnswerKeyProvided": False,
        "sourceAnswer": None,
        "verifiedAnswerIndex": int(answer),
        "reviewRequired": review_required,
        "reviewReason": review_reason,
    }
    if passage:
        item["passage"] = passage.strip()
        item["passageTitle"] = passage_title or section
    if directions:
        item["sectionDirections"] = directions
    return item


def write_paper(
    paper_id: str,
    title: str,
    subtitle: str,
    pages: str,
    sections_dict: list,
    notes: str = "",
):
    """sections_dict: list of (section_name, [question_dicts])"""
    sections = []
    total = 0
    seen_ids = set()
    ans_counter = Counter()
    flagged = 0

    for sec_name, qs in sections_dict:
        for q in qs:
            assert q["id"] not in seen_ids, f"Duplicate ID {q['id']}"
            seen_ids.add(q["id"])
            assert len(q["options"]) == 4, f"Bad options len in {q['id']}"
            assert all(o.strip() for o in q["options"]), f"Empty option in {q['id']}"
            assert 0 <= q["answer"] <= 3, f"Bad answer in {q['id']}"
            ans_counter[q["answer"]] += 1
            if q.get("reviewRequired"):
                flagged += 1
            total += 1
        sections.append({"name": sec_name, "questions": qs})

    assert total == 120, f"{paper_id}: expected 120 questions, got {total}"

    payload = {
        "id": paper_id,
        "title": title,
        "subtitle": subtitle,
        "exam": "CDS — Combined Defence Services (English)",
        "paperSubject": "English",
        "sourceType": "PDF_IMPORTED",
        "sourceLabel": "USER_PROVIDED_PDF",
        "source": f"User-provided CDS English compilation PDF (pages {pages})",
        "sourceAnswerKeyProvided": False,
        "answerSourceNote": (
            "PDF contains Questions Only (no official answer key). "
            "Answers were derived from English grammar, vocabulary, and passage comprehension; "
            "underlined words from the PDF are shown in «guillemets»."
        ) + (f" {notes}" if notes else ""),
        "verificationStatus": "PDF_IMPORTED_SOLVED_NO_OFFICIAL_KEY",
        "questionCount": total,
        "sections": sections,
    }

    out_path = os.path.join("data", f"{paper_id}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"[OK] {out_path}: {total} Qs | {len(sections)} sections | ans={dict(sorted(ans_counter.items()))} | flagged={flagged}")
    return out_path
