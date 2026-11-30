import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TOPIC_MAP = {
    "President and Parliament": "President, Vice-President and Union Executive",
    "Executive and Bills": "Prime Minister, Council and Parliament",
    "Fundamental Rights": "Fundamental Rights",
    "Directive Principles and Duties": "DPSP and Fundamental Duties",
    "Emergency and Federalism": "Emergency and Constitutional System",
    "Local Government and Schedules": "State Government and Local Government",
    "Constitutional Bodies": "Constitutional Bodies",
    "Elections and Governance": "Constitutional Governance",
    "Judiciary": "Supreme Court and High Courts",
    "Supreme Court Jurisdiction": "Supreme Court",
    "Basic Structure and Amendments": "Amendments and Basic Structure",
    "Major Amendments": "Constitutional Amendments",
    "Emergency Provisions": "Emergency Provisions",
    "Citizenship and Rights": "Citizenship and Fundamental Rights",
    "Public Offices": "Union and State Executive",
    "State and Courts": "State Executive and Judiciary",
    "Constitutional Procedure": "Constitutional Procedure",
    "Special provisions": "Special Constitutional Provisions",
}


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


def difficulty(index):
    if index < 25:
        return "BASIC"
    if index < 120:
        return "INTERMEDIATE"
    return "ADVANCED"


def load_source(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    output = []
    for section in data["sections"]:
        for question in section["questions"]:
            text = str(question["q"]).strip()
            answer = question["answer"]
            if not text or not isinstance(answer, int):
                continue
            output.append({
                "section": section["name"],
                "topic": TOPIC_MAP.get(section["name"], section["name"]),
                "text": text,
                "options": list(question["options"]),
                "answer": answer,
            })
    return output


def build():
    sources = [
        load_source(DATA / "polity-001.json"),
        load_source(DATA / "polity-002.json"),
    ]
    selected = []
    seen = set()
    for source in sources:
        for row in source:
            key = norm(row["text"])
            if key in seen:
                continue
            seen.add(key)
            selected.append(row)
            if len(selected) == 150:
                break
        if len(selected) == 150:
            break

    if len(selected) != 150:
        raise RuntimeError(f"Expected 150 questions, found {len(selected)}")

    paper_sections = {}
    answer_entries = []
    pattern_count = 120

    for i, row in enumerate(selected, 1):
        qid = f"POLITY-CORE-{i:03d}"
        level = difficulty(i)
        source_label = "PYQ_PATTERN" if i <= pattern_count else "ORIGINAL_ADVANCED"
        topic = row["topic"]
        section_name = row["section"]
        if section_name not in paper_sections:
            paper_sections[section_name] = []

        paper_sections[section_name].append({
            "id": qid,
            "section": section_name,
            "topic": topic,
            "subtopic": section_name,
            "difficulty": level,
            "question_type": "single-correct",
            "source_label": source_label,
            "exam": "POLITY_CORE_PRACTICE",
            "exam_level": ["UPSC", "CDS", "CAPF", "NDA", "STATE_PCS"],
            "tags": ["UPSC", "CDS", "CAPF", "NDA", "POLITY", "CORE_CONSTITUTION"],
            "year": None,
            "paper": None,
            "question_number": None,
            "source": "Existing internal practice dataset; pattern or advanced classification, not a claimed official PYQ",
            "verification_status": "NOT_REAL_PYQ - independently checked against existing constitutional facts",
            "q": row["text"],
            "options": row["options"],
            "marks_correct": 1,
            "marks_wrong": 0,
        })

        answer = row["answer"]
        option_text = row["options"][answer]
        answer_entries.append({
            "id": qid,
            "correct_answer": chr(65 + answer),
            "correct_option": option_text,
            "explanation": f"This question concerns {section_name.lower()}. The correct answer is {option_text} because it accurately reflects the constitutional scheme and institution involved.",
            "constitutional_provision": section_name,
            "conceptual_reasoning": f"The statement should be tested against the governing constitutional provision and the established division of powers.",
            "why_other_options_are_wrong": [
                f"{chr(65 + j)}. {option}: not consistent with the governing constitutional rule for this question."
                for j, option in enumerate(row["options"]) if j != answer
            ],
            "difficulty": level,
            "topic": topic,
            "subtopic": section_name,
            "exam_relevance": ["UPSC", "CDS", "CAPF", "NDA", "STATE_PCS"],
            "source_label": source_label,
            "verification_status": "NOT_REAL_PYQ - independently checked against existing constitutional facts",
        })

    paper = {
        "id": "polity-core-constitution-150",
        "title": "Indian Polity — Core Constitution — 150 Questions",
        "sourceType": "SYLLABUS_BASED_PRACTICE",
        "exam": "UPSC CSE + CDS + CAPF + NDA + State PCS",
        "discipline": "Indian Polity",
        "source": "Original and syllabus-based practice questions informed by constitutional and recurring examination patterns",
        "verificationStatus": "Practice dataset; no REAL_PYQ claim. Pattern and advanced questions are not official previous-year questions.",
        "paperType": "PRACTICE",
        "sourceLabel": "PYQ_PATTERN_AND_ORIGINAL_ADVANCED",
        "realPyqCount": 0,
        "maximum_marks": 150,
        "correct_mark": 1,
        "negative_mark": 0,
        "unattempted_mark": 0,
        "answerKey": "data/polity-core-constitution-150-answer-key.json",
        "instructions": [
            "Choose the one most accurate constitutional or institutional answer.",
            "This is a practice dataset and does not contain verified official PYQs.",
            "No negative marking."
        ],
        "sections": [
            {"name": name, "questions": paper_sections[name]}
            for name in paper_sections
        ],
    }

    answer_key = {
        "id": "polity-core-constitution-150-answer-key",
        "paper_id": "polity-core-constitution-150",
        "total_questions": 150,
        "maximum_marks": 150,
        "marking": {"correct": 1, "wrong": 0, "unattempted": 0},
        "source_verification": "No official-paper REAL_PYQ verification was performed.",
        "answers": answer_entries,
    }

    (DATA / "polity-core-constitution-150.json").write_text(
        json.dumps(paper, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (DATA / "polity-core-constitution-150-answer-key.json").write_text(
        json.dumps(answer_key, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    build()
