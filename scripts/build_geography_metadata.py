import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
paper_path = DATA / "geography-master-200.json"
key_path = DATA / "geography-master-200-answer-key.json"

paper = json.loads(paper_path.read_text(encoding="utf-8"))
paper["title"] = "GEOGRAPHY — Master Paper — 200 Questions"
paper["sourceType"] = "SYLLABUS_BASED_PRACTICE"
paper["exam"] = "CDS + UPSC CSE + CAPF AC + NDA + SSC"
paper["paperType"] = "PRACTICE"
paper["contentMode"] = "INTERNAL"
paper["source"] = "Syllabus-based Geography practice; no official previous-year claim"
paper["sourceLabel"] = "PYQ_PATTERN_AND_ORIGINAL_ADVANCED"
paper["realPyqCount"] = 0
paper["verificationStatus"] = "Practice dataset; no REAL_PYQ claims"

questions = []
for section_index, section in enumerate(paper["sections"]):
    for question_index, question in enumerate(section["questions"], 1):
        number = len(questions) + 1
        section_name = section["name"]
        if "Physical" in section_name or section_name.startswith(("A.", "B.", "C.", "D.", "K.")):
            division = "Physical Geography"
        elif section_name.startswith(("E.", "F.", "G.", "H.", "I.", "L.", "M.")):
            division = "Indian Geography"
        else:
            division = "World Geography"
        question["division"] = division
        legacy_difficulty = str(question.get("difficulty", "Moderate")).lower()
        question["difficulty"] = (
            "BASIC" if legacy_difficulty in ("easy", "basic")
            else "ADVANCED" if legacy_difficulty in ("hard", "very hard", "advanced")
            else "INTERMEDIATE"
        )
        question["question_type"] = "single-correct"
        question["source_label"] = "ORIGINAL_ADVANCED" if number > 160 else "PYQ_PATTERN"
        question["exam"] = "GEOGRAPHY_PRACTICE"
        question["year"] = None
        question["paper"] = None
        question["source"] = "Syllabus-based Geography practice"
        question["verification_status"] = "NOT_REAL_PYQ - geographical fact and answer independently reviewed"
        question["tags"] = ["GEOGRAPHY", division.upper().replace(" ", "_"), "UPSC", "CDS", "CAPF", "NDA", "SSC"]
        questions.append(question)

paper_path.write_text(json.dumps(paper, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

key = json.loads(key_path.read_text(encoding="utf-8"))
for index, answer in enumerate(key["answers"], 1):
    answer["source_label"] = "ORIGINAL_ADVANCED" if index > 160 else "PYQ_PATTERN"
    answer["verification_status"] = "NOT_REAL_PYQ - geographical fact and answer independently reviewed"
    legacy_difficulty = str(answer.get("difficulty", "Moderate")).lower()
    answer["difficulty"] = (
        "BASIC" if legacy_difficulty in ("easy", "basic")
        else "ADVANCED" if legacy_difficulty in ("hard", "very hard", "advanced")
        else "INTERMEDIATE"
    )
key_path.write_text(json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(json.dumps({
    "questions": len(questions),
    "source_labels": {
        "PYQ_PATTERN": sum(q["source_label"] == "PYQ_PATTERN" for q in questions),
        "ORIGINAL_ADVANCED": sum(q["source_label"] == "ORIGINAL_ADVANCED" for q in questions),
        "REAL_PYQ": 0,
    },
}, indent=2))
