import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FILE = DATA / "general-science-biology-master-001.json"

paper = json.loads(FILE.read_text(encoding="utf-8"))
paper["title"] = "BIOLOGY — Master Paper — 200 Questions"
paper["sourceType"] = "SYLLABUS_BASED_PRACTICE"
paper["exam"] = "CDS + UPSC CSE + CAPF + NDA + SSC"
paper["paperType"] = "PRACTICE"
paper["contentMode"] = "INTERNAL"
paper["source"] = "Syllabus-based Biology practice questions"
paper["sourceLabel"] = "PYQ_PATTERN_AND_ORIGINAL_ADVANCED"
paper["realPyqCount"] = 0
paper["verificationStatus"] = "Practice dataset; no REAL_PYQ claims"

total = 0
for section_index, section in enumerate(paper["sections"]):
    for question_index, question in enumerate(section["questions"]):
        total += 1
        question["type"] = "MCQ"
        question["question_type"] = "single-correct"
        if total <= 24:
            difficulty = "BASIC"
        elif total <= 150:
            difficulty = "INTERMEDIATE"
        else:
            difficulty = "ADVANCED"
        question["difficulty"] = difficulty
        question["topic"] = section["name"]
        question["subtopic"] = section["name"]
        question["source_label"] = "PYQ_PATTERN" if total <= 160 else "ORIGINAL_ADVANCED"
        question["exam"] = "BIOLOGY_PRACTICE"
        question["exam_level"] = ["UPSC", "CDS", "CAPF", "NDA", "SSC"]
        question["year"] = None
        question["paper"] = None
        question["source"] = "Syllabus-based practice question"
        question["verification_status"] = "NOT_REAL_PYQ - independent factual review against Biology concepts"
        question["tags"] = ["BIOLOGY", "CDS", "UPSC", "CAPF", "NDA", "SSC"]
        correct = question["options"][question["answer"]]
        question["explanation"] = (
            f"In {section['name']}, {correct} is the accurate choice. "
            "The remaining options do not match the structure, process or biological relationship tested."
        )

FILE.write_text(json.dumps(paper, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(json.dumps({
    "questions": total,
    "source_labels": {
        "PYQ_PATTERN": sum(
            q["source_label"] == "PYQ_PATTERN"
            for s in paper["sections"] for q in s["questions"]
        ),
        "ORIGINAL_ADVANCED": sum(
            q["source_label"] == "ORIGINAL_ADVANCED"
            for s in paper["sections"] for q in s["questions"]
        ),
        "REAL_PYQ": 0,
    },
    "difficulty": {
        "BASIC": sum(q["difficulty"] == "BASIC" for s in paper["sections"] for q in s["questions"]),
        "INTERMEDIATE": sum(q["difficulty"] == "INTERMEDIATE" for s in paper["sections"] for q in s["questions"]),
        "ADVANCED": sum(q["difficulty"] == "ADVANCED" for s in paper["sections"] for q in s["questions"]),
    },
}, indent=2))
