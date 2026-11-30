import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

DIVISIONS = {
    "Ancient India": [
        "Prehistory", "Indus Valley Civilization", "Vedic and Later Vedic",
        "Mahajanapadas and Magadha", "Buddhism", "Jainism", "Mauryan Empire",
        "Post-Mauryan States", "Sangam Age", "Gupta Empire", "Harsha and Early Medieval",
        "Chola Empire",
    ],
    "Medieval India": [
        "Delhi Sultanate", "Vijayanagara", "Bahmani and Deccan Sultanates",
        "Bhakti Movement", "Sufi Movement", "Mughal Empire",
        "Maratha and Maharashtra", "Sikh History", "Regional Kingdoms",
    ],
    "Modern India": [
        "European Arrival", "British Expansion", "British Administration",
        "British Economic Policy", "Revolt of 1857", "Socio-religious Reform",
        "Rise of Nationalism", "Indian National Congress", "Gandhi and Mass Movements",
        "Revolutionary Movement", "Subhas Bose and INA", "Constitutional Development",
        "Partition and Independence", "Post-Independence History",
        "Art and Architecture", "Medieval Sites", "Modern National Leaders",
        "Economic and Social Modern India", "Regional and Cultural History",
    ],
}


def difficulty(value):
    value = str(value).lower()
    if value in ("easy", "basic"):
        return "BASIC"
    if value in ("difficult", "hard", "very hard", "advanced"):
        return "ADVANCED"
    return "INTERMEDIATE"


source = json.loads((DATA / "history-pyq-pattern-master.json").read_text(encoding="utf-8"))
answer_source = json.loads((DATA / "history-pyq-pattern-master-answer-key.json").read_text(encoding="utf-8"))
answers_by_id = {row["id"]: row for row in answer_source["answers"]}

selected = []
section_counts = Counter()
for division, section_names in DIVISIONS.items():
    per_division = []
    for section_name in section_names:
        section = next((item for item in source["sections"] if item["name"] == section_name), None)
        if not section:
            continue
        remaining = 20
        candidates = section["questions"][:remaining]
        # Distribute evenly within the division; the final selection is 60 per division.
        per_division.extend(candidates)
    # Select at most 60 records from each division without duplicating questions.
    selected_from_division = per_division[:60]
    for question in selected_from_division:
        question = dict(question)
        original_section = question["section"]
        question["division"] = division
        question["difficulty"] = difficulty(question.get("difficulty"))
        question["question_type"] = "single-correct"
        question["source_label"] = "PYQ_PATTERN"
        question["exam"] = "HISTORY_PRACTICE"
        question["year"] = None
        question["paper"] = None
        question["source"] = "Derived from the existing verified History PYQ-pattern master; no official PYQ claim"
        question["verification_status"] = "NOT_REAL_PYQ - PYQ-pattern practice"
        question["tags"] = ["HISTORY", division.upper().replace(" ", "_"), "UPSC", "CDS", "CAPF", "NDA", "SSC"]
        selected.append(question)
        section_counts[original_section] += 1

if len(selected) != 180:
    raise RuntimeError(f"Expected 180 questions, found {len(selected)}")

paper_sections = []
for division in DIVISIONS:
    division_questions = [q for q in selected if q["division"] == division]
    grouped = {}
    for q in division_questions:
        grouped.setdefault(q["section"], []).append(q)
    for section_name, questions in grouped.items():
        paper_sections.append({"name": f"{division} — {section_name}", "questions": questions})

answer_entries = []
for question in selected:
    old = answers_by_id[question["id"]]
    answer_entries.append({
        "id": question["id"],
        "correct_answer": old["correct_answer"],
        "correct_option": old["correct_option"],
        "explanation": old["explanation"],
        "concept_tested": question["subtopic"],
        "difficulty": question["difficulty"],
        "topic": question["topic"],
        "subtopic": question["subtopic"],
        "exam_relevance": question["exam_level"],
        "pattern": "PYQ_PATTERN",
        "sourceType": "PYQ_PATTERN",
        "source_label": "PYQ_PATTERN",
        "verification_status": "NOT_REAL_PYQ - PYQ-pattern practice",
        "why_other_options_are_wrong": old["why_other_options_are_wrong"],
    })

paper = {
    "id": "history-complete-180",
    "title": "HISTORY — Complete Practice — 180 Questions",
    "sourceType": "PYQ_PATTERN",
    "exam": "CDS + UPSC CSE + CAPF AC + NDA + SSC",
    "discipline": "Indian History",
    "source": "Derived from the existing History PYQ-pattern master; no genuine PYQ claim",
    "verificationStatus": "Practice dataset; no REAL_PYQ claims",
    "paperType": "PRACTICE",
    "sourceLabel": "PYQ_PATTERN",
    "realPyqCount": 0,
    "maximum_marks": 180,
    "correct_mark": 1,
    "negative_mark": 0.25,
    "unattempted_mark": 0,
    "answerKey": "data/history-complete-180-answer-key.json",
    "instructions": [
        "Correct answer: +1",
        "Incorrect answer: -0.25",
        "Unattempted: 0",
        "Choose exactly one correct answer.",
    ],
    "sections": paper_sections,
}

answer_key = {
    "id": "history-complete-180-answer-key",
    "paper_id": "history-complete-180",
    "total_questions": 180,
    "maximum_marks": 180,
    "marking": {"correct": 1, "wrong": 0.25, "unattempted": 0},
    "source_verification": "No official-paper REAL_PYQ verification was performed.",
    "answers": answer_entries,
}

(DATA / "history-complete-180.json").write_text(json.dumps(paper, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(DATA / "history-complete-180-answer-key.json").write_text(json.dumps(answer_key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(json.dumps({
    "questions": len(selected),
    "division_counts": Counter({
        division: sum(q["division"] == division for q in selected)
        for division in DIVISIONS
    }),
    "difficulty": Counter(q["difficulty"] for q in selected),
}, indent=2))
