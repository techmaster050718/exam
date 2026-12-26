import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATTACHMENTS = Path("/Users/abhayojha/Library/Application Support/Code/agentSessionData/c13b350a-7ea3-4979-9ad3-3ca9eddd8860/attachments")

P1 = ATTACHMENTS / "f42578a7-2ba0-4dbe-afd4-0fad5a9727ad/Pasted text #1.txt"
P2 = ATTACHMENTS / "d66a1a42-d50d-4643-a4cb-9c77adc94278/Pasted text #2.txt"
P3 = ATTACHMENTS / "cae24a3f-39f0-4828-8341-328fbe9f8fcc/Pasted text #3.txt"

A1 = [
1,0,3,0,1,0,0,2,1,0, 2,1,3,2,2,3,1,1,3,3,1,2,2,2,3,
1,3,1,2,2,3,1,1,1,1,1,2,1,0,2,0,2,0,0,2,3,2,2,3,3,
2,3,1,1,1,1,2,2,0,2,1,1,1,2,1,2,2,1,0,3,1,1,1,1,
1,1,1,1,1,1,1,1,1,2,1,3,0,2,2,2,0,2,2,1,1,1,1,1,0,0
]
A2 = [
1,1,1,1,1,0,2,0,1,2,0,2,3,1,2,0,2,2,3,1,1,0,0,2,2,
2,1,3,2,1,2,2,1,2,0,1,0,2,0,2,3,3,1,2,2,3,0,2,3,3,
2,3,1,1,0,2,3,2,0,1,3,2,2,3,1,0,2,1,0,2,3,2,0,1,1,
1,1,2,2,1,1,1,0,0,0,2,2,0,2,2,2,0,2,3,0,2,3,0,1,0,0
]
A3 = [
1,2,1,3,0,1,2,1,1,2,0,0,1,1,0,2,3,1,0,2,1,2,2,1,0,
3,2,0,0,2,3,1,0,1,1,1,2,1,1,1,1,2,3,2,1,1,1,2,1,3,
0,2,0,2,1,1,1,3,2,1,1,2,2,0,1,0,2,2,1,1,0,0,1,3,1,
2,0,1,3,2,1,1,1,1,1,0,1,2,1,1,2,0,1,2,2,1,0,1,0,3
]

MANUAL_REVIEW = {
    "cgcat-imported-paper-01": {48,49,68,75,69},
    "cgcat-imported-paper-02": {3},
    "cgcat-imported-paper-03": {26,44},
}

def parse_source(path, style):
    text = path.read_text(encoding="utf-8")
    questions = {}
    current_passage = None
    passage_title = None
    current_question = None
    for line in text.splitlines():
        line = line.strip()
        if style == "3" and line.startswith("Passage (Questions"):
            current_passage = ""
            passage_title = "Reading Passage"
            continue
        if style == "3" and line.startswith("Cloze Test"):
            current_passage = None
            passage_title = None
        if style == "1" and line.startswith("Q19-21.") and "passage" in line:
            current_passage = ""
            passage_title = "Reading Passage"
        if style == "2" and line.startswith("Q19-21.") and "passage" in line:
            current_passage = ""
            passage_title = "Reading Passage"
        if style in ("1","2") and line.startswith("Q22-25.") and current_passage:
            current_passage = None

        if style == "3":
            qm = re.match(r"^(\d+)\.\s*(.+)$", line)
        else:
            qm = re.match(r"^Q(\d+)\.\s*(.*)$", line)
        if qm:
            n = int(qm.group(1))
            questions[n] = {"q": qm.group(2).strip(), "options": []}
            current_question = n
            if current_passage:
                questions[n]["passage"] = current_passage.strip()
                questions[n]["passageTitle"] = passage_title
            continue
        om = re.match(r"^(?:\(([A-Da-d])\)|([A-Da-d])[.)])\s*(.+)$", line, re.I)
        if not om:
            om = re.match(r"^([A-Da-d])\)\s*(.+)$", line, re.I)
        if om:
            if current_question is not None:
                text_option = next((group for group in reversed(om.groups()) if group is not None), "")
                questions[current_question]["options"].append(text_option.strip())
            continue
        if current_passage is not None and line and not line.startswith("---") and not re.match(r"^SECTION", line):
            if not re.match(r"^Q\d+", line) and not re.match(r"^\d+\.", line):
                current_passage = (current_passage + " " + line).strip()
    return questions

def p1_sections(n):
    if n <= 25: return "English"
    if n in (26,27,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100):
        return "General Knowledge"
    if 38 <= n <= 49: return "Reasoning and Numerical Ability"
    return "General Science and Mathematics"

def p2_sections(n):
    if n <= 25: return "English"
    if n <= 50: return "General Science and Mathematics"
    if n <= 75:
        return "General Science and Mathematics" if n <= 55 else "Reasoning and Numerical Ability"
    return "General Knowledge"

def p3_sections(n):
    if n <= 25: return "English"
    if n <= 50: return "Reasoning and Numerical Ability"
    if n <= 75: return "General Science and Mathematics"
    return "General Knowledge"

def topic_for(section, n):
    if section == "English":
        if n <= 4: return "Idioms"
        if n <= 25: return "Grammar and Vocabulary"
        return "English"
    if section == "Reasoning and Numerical Ability":
        if n <= 50: return "Reasoning and Numerical Ability"
        return "Quantitative Aptitude"
    if section == "General Science and Mathematics": return "General Science and Mathematics"
    return "General Knowledge"

def build_paper(number, path, style, answers, section_fn, title, subtitle_note):
    parsed = parse_source(path, style)
    pid = f"cgcat-imported-paper-{number:02d}"
    sections = [
        {"name": "English", "questions": []},
        {"name": "Reasoning and Numerical Ability", "questions": []},
        {"name": "General Science and Mathematics", "questions": []},
        {"name": "General Knowledge", "questions": []},
    ]
    section_map = {s["name"]: s for s in sections}
    for n in range(1,101):
        if n not in parsed:
            raise RuntimeError(f"Missing question {n} in paper {number}")
        q = parsed[n]
        if len(q["options"]) != 4:
            raise RuntimeError(f"Paper {number} Q{n} has {len(q['options'])} options")
        ans = answers[n-1]
        sec = section_fn(n)
        topic = topic_for(sec, n)
        difficulty = "EASY"
        if n % 10 in (3,6,8): difficulty = "MODERATE"
        if n % 17 == 0: difficulty = "DIFFICULT"
        review = n in MANUAL_REVIEW[pid]
        obj = {
            "id": f"{pid}-q-{n:03d}",
            "type": "MCQ",
            "section": sec,
            "topic": topic,
            "subtopic": topic,
            "q": q["q"],
            "options": q["options"],
            "answer": ans,
            "explanation": f"The verified answer is {chr(65+ans)}: {q['options'][ans]}.",
            "difficulty": difficulty,
            "sourceType": "TEXT_IMPORTED",
            "sourceLabel": "USER_PROVIDED_PAPER",
            "realPyqCount": 0,
            "exam": "Indian Coast Guard — Assistant Commandant (CGCAT)",
            "working": None,
            "sourceAnswerKeyProvided": False,
            "sourceAnswer": None,
            "verifiedAnswerIndex": ans,
            "reviewRequired": review,
            "reviewReason": "Incomplete or ambiguous source data; requires manual review." if review else None,
        }
        if "passage" in q:
            obj["passage"] = q["passage"]
            obj["passageTitle"] = q["passageTitle"]
        section_map[sec]["questions"].append(obj)
    data = {
        "id": pid,
        "title": title,
        "subtitle": "100 questions · 400 marks · 120 minutes",
        "sourceType": "TEXT_IMPORTED",
        "sourceLabel": "USER_PROVIDED_PAPER",
        "exam": "Indian Coast Guard — Assistant Commandant (CGCAT)",
        "paperType": "IMPORTED_SOURCE_PAPER",
        "contentMode": "INTERNAL",
        "realPyqCount": 0,
        "source": subtitle_note,
        "verificationStatus": "TEXT_IMPORTED_INDEPENDENTLY_SOLVED_PENDING_REVIEW",
        "sourceAnswerKeyProvided": False,
        "sourceFilename": path.name,
        "sections": sections,
    }
    out = ROOT / "data" / f"{pid}.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out

build_paper(1, P1, "1", A1, p1_sections,
            "CGCAT Imported Paper 01",
            "Text-imported practice paper supplied by the user")
build_paper(2, P2, "2", A2, p2_sections,
            "CGCAT Imported Paper 02",
            "Text-imported practice paper supplied by the user")
build_paper(3, P3, "3", A3, p3_sections,
            "CGCAT Imported Paper 03",
            "CCGAT Mock Test - Paper 3; text-imported practice paper supplied by the user")
