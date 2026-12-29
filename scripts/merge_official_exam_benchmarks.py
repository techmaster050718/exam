import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SUPPLIED = ROOT / "official-exam-benchmarks.json"
TARGET = ROOT / "data" / "exam-benchmarks.json"

VERIFIED_SOURCE_URLS = {
    "https://www.upsc.gov.in/uploads/2026/07/combined-defence-services-examination-ii-2020-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/combined-defence-services-examination-ii-2021-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/central-armed-police-forces-acs-examination-2022-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/central-armed-police-forces-acs-examination-2023-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/08/CAPFACs-CutOff-2025-English-100826.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/civil-services-examination-2023-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/05/civil-services-examination-2024.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/civil-services-examination-2025-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/national-defence-academy-and-naval-academy-examination-i-2024-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/national-defence-academy-and-naval-academy-examination-ii-2024-1.pdf",
    "https://www.upsc.gov.in/uploads/2026/07/national-defence-academy-and-naval-academy-examination-ii-2025-1.pdf",
    "https://uppbpb.gov.in/FilesUploaded/Notice/MINISTERIAL-RESULT9e535df7-aadd-4ba3-a998-6be6832a5721.pdf",
    "https://www.calicut.nielit.in/nic23/documentformats/SCB_Cutoff18Sep2024.pdf",
    "https://recruitment.nic.in/CutOffSCIB.pdf",
}

EXAM_NAMES = {
    "upsc-cds": ("cds", "UPSC CDS", ["CDS", "Combined Defence Services"]),
    "upsc-capf-ac": ("capf-ac", "UPSC CAPF AC", ["CAPF AC", "Central Armed Police Forces Assistant Commandant"]),
    "upsc-cse": ("upsc-cse", "UPSC CSE", ["UPSC CSE", "Civil Services Examination"]),
    "upsc-nda-na": ("nda-na", "UPSC NDA & NA", ["NDA", "NDA & NA", "National Defence Academy"]),
    "up-police-si": ("up-police-si", "UP Police SI", ["UP Police SI", "UPPRPB Sub Inspector", "UP Police Sub-Inspector"]),
    "nic-nielit": ("nic-nielit", "NIC/NIELIT", ["NIC Scientist-B", "NIELIT Scientist-B", "NIC/NIELIT"]),
}


def slug(value):
    import re
    return re.sub(r"[^a-z0-9]+", "-", str(value or "").lower()).strip("-")


def is_valid_record(record):
    if record.get("verificationStatus") != "OFFICIAL_VERIFIED":
        return False
    if record.get("sourceUrl") not in VERIFIED_SOURCE_URLS:
        return False
    cutoff = record.get("cutoffMarks")
    maximum = record.get("maximumMarks")
    if isinstance(cutoff, bool) or not isinstance(cutoff, (int, float)):
        return False
    if isinstance(maximum, bool) or not isinstance(maximum, (int, float)):
        return False
    if cutoff is None or maximum is None or maximum <= 0 or not (0 <= cutoff <= maximum):
        return False
    if not record.get("benchmarkType") or not record.get("recruitmentCycle"):
        return False
    return True


def record_key(record):
    fields = (
        "examinationId", "examinationYear", "recruitmentCycle", "stage",
        "paperPatternId", "category", "sectionId", "benchmarkType",
        "cutoffMarks", "maximumMarks", "scoreType", "academy", "gender",
        "post", "branch", "region", "state",
    )
    return tuple(record.get(field) for field in fields)


def convert(record):
    exam_id, exam_name, aliases = EXAM_NAMES[record["examId"]]
    cutoff = record["cutoffMarks"]
    benchmark_type = record["benchmarkType"]
    result = {
        "recordId": "official-" + "-".join(filter(None, [
            exam_id,
            str(record.get("recruitmentYear") or ""),
            slug(record.get("recruitmentCycle")),
            slug(record.get("stage")),
            slug(record.get("category")),
            slug(record.get("sectionId")),
            slug(record.get("academy")),
            slug(record.get("gender")),
            slug(record.get("post")),
        ])),
        "examinationId": exam_id,
        "examinationName": exam_name,
        "alternativeNames": aliases,
        "registered": True,
        "examinationYear": record.get("recruitmentYear"),
        "recruitmentCycle": record.get("recruitmentCycle"),
        "stage": record.get("stage"),
        "paperPatternId": record.get("paperPatternId"),
        "post": record.get("post"),
        "branch": record.get("branch"),
        "academy": record.get("academy"),
        "category": record.get("category"),
        "gender": record.get("gender"),
        "state": record.get("state"),
        "region": record.get("region"),
        "questions": None,
        "maximumMarks": record.get("maximumMarks"),
        "officialCutoffMarks": cutoff if benchmark_type in ("WRITTEN_SELECTION_CUTOFF", "OVERALL_SELECTION_CUTOFF", "FINAL_MERIT_CUTOFF") else None,
        "officialCutoffPercentage": None,
        "sectionalCutoff": cutoff if benchmark_type in ("SECTIONAL_MINIMUM_QUALIFYING", "OVERALL_MINIMUM_QUALIFYING") else None,
        "minimumQualifyingMarks": cutoff if "MINIMUM" in benchmark_type else None,
        "scoreType": record.get("scoreType"),
        "markingScheme": None,
        "normalisationRequirements": "Use official normalised score only for NORMALISED_MARKS records." if record.get("scoreType") == "NORMALISED_MARKS" else "No normalisation conversion is permitted without the official source.",
        "historicalPatternChanges": None,
        "duration": None,
        "preparationTarget": None,
        "officialSourceUrl": record["sourceUrl"],
        "sourceDocument": record.get("sourceTitle") or record["recruitmentCycle"],
        "sourcePage": record.get("sourcePage"),
        "sourceEvidence": record.get("sourceEvidence"),
        "sourceEvidenceVerified": True,
        "verificationDate": record.get("verificationDate"),
        "verificationStatus": "OFFICIAL_VERIFIED",
        "recordType": "OFFICIAL_NUMERICAL_BENCHMARK",
        "benchmarkType": benchmark_type,
        "cutoffMarks": cutoff,
        "sectionId": record.get("sectionId"),
        "comparisonRestrictions": [
            "Do not mix raw, normalised or stage-specific scores.",
            "Do not use a historical cutoff to issue a current recruitment qualification verdict.",
            "Preserve the exact recruitment cycle, stage, category, post, branch, academy and region.",
        ],
    }
    return result


def deduplicate_records(records):
    unique = []
    seen = set()
    duplicate_count = 0
    for record in records:
        key = record_key(record)
        if key in seen:
            duplicate_count += 1
            continue
        seen.add(key)
        unique.append(record)
    return unique, duplicate_count


def deduplicate_imd_cycles(records):
    removed = 0
    for record in records:
        if not record.get("imd") or not isinstance(record.get("cycles"), list):
            continue
        unique_cycles = []
        seen = set()
        for cycle in record["cycles"]:
            key = (
                cycle.get("year"), cycle.get("stage"), cycle.get("examDates"),
                cycle.get("sourceUrl"), tuple(sorted((cycle.get("cutoffs") or {}).items())),
            )
            if key in seen:
                removed += 1
                continue
            seen.add(key)
            unique_cycles.append(cycle)
        record["cycles"] = unique_cycles
    return removed


def category_key(category):
    raw = str(category or "").strip()
    normalized = raw.lower()
    if normalized in ("ur", "gen", "general", "general/ur", "all"):
        return "General/UR"
    if normalized == "ews":
        return "EWS"
    if normalized.startswith("obc"):
        return "OBC-NCL"
    if normalized == "sc":
        return "SC"
    if normalized == "st":
        return "ST"
    if normalized.startswith("ex"):
        return "Ex-servicemen"
    if "pwd" in normalized or "pwbd" in normalized:
        return "PwBD"
    return raw


def add_evaluator_compatibility(records):
    groups = {}
    for record in records:
        if record.get("recordType") != "OFFICIAL_NUMERICAL_BENCHMARK":
            continue
        key = (
            record.get("examinationId"),
            record.get("recruitmentCycle"),
            record.get("stage"),
            record.get("paperPatternId"),
            record.get("academy"),
            record.get("gender"),
            record.get("post"),
            record.get("branch"),
            record.get("region"),
            record.get("benchmarkType"),
        )
        cutoffs = groups.setdefault(key, {})
        category = category_key(record.get("category"))
        cutoff = record.get("cutoffMarks")
        if isinstance(cutoff, (int, float)) and cutoff >= 0:
            cutoffs[category] = cutoff

    for record in records:
        if record.get("recordType") != "OFFICIAL_NUMERICAL_BENCHMARK":
            continue
        key = (
            record.get("examinationId"),
            record.get("recruitmentCycle"),
            record.get("stage"),
            record.get("paperPatternId"),
            record.get("academy"),
            record.get("gender"),
            record.get("post"),
            record.get("branch"),
            record.get("region"),
            record.get("benchmarkType"),
        )
        record["officialCutoffs"] = groups.get(key, {})
        record["year"] = record.get("examinationYear")


def main():
    supplied = json.loads(SUPPLIED.read_text(encoding="utf-8"))
    target = json.loads(TARGET.read_text(encoding="utf-8"))

    existing = target.get("records", [])
    accepted = []
    rejected = []
    duplicate_supplied = 0
    seen_supplied = set()

    for record in supplied.get("records", []):
        if not is_valid_record(record):
            rejected.append(record)
            continue
        converted = convert(record)
        key = record_key(converted)
        if key in seen_supplied:
            duplicate_supplied += 1
            continue
        seen_supplied.add(key)
        accepted.append(converted)

    combined = existing + accepted
    combined, duplicate_existing = deduplicate_records(combined)
    duplicate_imd = deduplicate_imd_cycles(combined)
    add_evaluator_compatibility(combined)

    verified_cutoffs = [
        record for record in combined
        if record.get("verificationStatus") == "OFFICIAL_VERIFIED"
        and record.get("cutoffMarks") is not None
    ]

    target["verificationNote"] = (
        "Preserves existing pattern, preparation-target and IMD historical records. "
        "Official numerical records below are primary-source verified; UP Police SI records "
        "are normalised final-merit cutoffs and must not be compared with raw mocks."
    )
    target["receivedOfficialRecordCount"] = len(supplied.get("records", []))
    target["officialVerifiedRecordCount"] = len(verified_cutoffs)
    target["acceptedOfficialRecordCount"] = len(accepted)
    target["rejectedOfficialRecordCount"] = len(rejected)
    target["duplicateOfficialRecordCount"] = duplicate_supplied + duplicate_existing
    target["records"] = combined

    TARGET.write_text(json.dumps(target, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "supplied": len(supplied.get("records", [])),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "duplicatesSupplied": duplicate_supplied,
        "duplicatesExisting": duplicate_existing,
        "duplicatesIMD": duplicate_imd,
        "preservedExisting": len(existing),
        "finalRecords": len(combined),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
