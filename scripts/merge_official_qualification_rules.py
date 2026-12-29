#!/usr/bin/env python3
"""Merge verified official qualification rules from official-qualification-rules.json
into data/qualification-rules.json without overwriting valid existing data with PENDING stubs.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QR_PATH = ROOT / "data" / "qualification-rules.json"
OFFICIAL_QR_PATH = ROOT / "official-qualification-rules.json"

ID_MAP = {
    "icg-ac-cgcat": "cgcat-ac",
    "imd-scientific-assistant": "imd-scientific-assistant",
    "upsc-cse": "upsc-cse",
    "upsc-capf-ac": "capf-ac",
    "upsc-cds": "cds",
    "gate-cse": "gate-cse",
    "afcat": "afcat",
    "ibps-so-it": "ibps-so-it",
    "ssc-cpo": "ssc-cpo-dp-si",
    "up-police-si": "up-police-si",
    "icg-navik-gd": "icg-navik-gd",
    "icg-navik-db": "icg-navik-db",
    "icg-yantrik": "icg-yantrik",
    "ibps-po": "ibps-po",
    "ibps-clerk": "ibps-clerk",
    "ibps-rrb-scale-1": "ibps-rrb-officer",
    "ibps-rrb-oa": "ibps-rrb-assistant",
    "sbi-po": "sbi-po",
    "sbi-clerk": "sbi-clerk",
    "sbi-so": "sbi-so",
    "rbi-grade-b": "rbi-grade-b",
    "rbi-assistant": "rbi-assistant",
    "upsc-nda-na": "nda-na",
    "uk-police-si": "uttarakhand-si",
    "ssc-cgl": "ssc-cgl",
    "ssc-chsl": "ssc-chsl",
    "ssc-gd": "ssc-gd",
    "rrb-alp": "rrb-alp",
    "rrb-ntpc": "rrb-ntpc",
    "rrb-technician": "rrb-technician",
    "rrb-group-d": "rrb-group-d",
    "rpf-si": "rpf-si",
    "isro-sc-cse": "isro",
    "drdo-ceptam": "drdo-ceptam",
    "nic-nielit": "nic-nielit",
    "bel": "bel",
    "hal": "hal",
    "barc-oces": "barc-oces",
    "npcil": "npcil",
    "uppcl": "uppcl",
}


def merge_rules(official_data: dict) -> dict:
    qr = json.loads(QR_PATH.read_text(encoding="utf-8"))
    exams = qr["exams"]

    stats = {
        "supplied": len(official_data.get("rules", [])),
        "updated": 0,
        "skippedPending": 0,
        "verifiedSectionalExams": [],
        "verifiedOverallExams": [],
        "remainingUnverified": [],
    }

    for rec in official_data.get("rules", []):
        src_id = rec["examId"]
        target_id = ID_MAP.get(src_id, src_id)
        if target_id not in exams:
            continue
        target = exams[target_id]
        pattern = str(rec.get("paperPatternId") or "")
        status = rec.get("verificationStatus") or "NOT_VERIFIED"
        refs = rec.get("sourceReferences") or []

        # Skip pure empty PENDING stubs so we never erase valid existing rules
        if pattern.endswith("-PENDING") and not refs:
            stats["skippedPending"] += 1
            stats["remainingUnverified"].append(target_id)
            continue

        # Merge source references (deduplicated by URL)
        existing_urls = {r.get("url") for r in target.get("sourceReferences", []) if isinstance(r, dict)}
        target.setdefault("sourceReferences", [])
        for ref in refs:
            if ref.get("url") and ref["url"] not in existing_urls:
                target["sourceReferences"].append(ref)
                existing_urls.add(ref["url"])

        if rec.get("cycleApplicability"):
            target["cycleApplicability"] = rec["cycleApplicability"]
        if rec.get("paperPatternId") and not pattern.endswith("-PENDING"):
            target["paperPatternId"] = rec["paperPatternId"]
        if rec.get("rawNormalisedScoreRestrictions"):
            target["rawNormalisedScoreRestrictions"] = rec["rawNormalisedScoreRestrictions"]
        if rec.get("notes"):
            target["officialNotes"] = rec["notes"]

        # Only promote verification status if the supplied record is OFFICIAL_VERIFIED
        if status == "OFFICIAL_VERIFIED":
            target["verificationStatus"] = "OFFICIAL_VERIFIED"
            if refs:
                target["sourceRef"] = refs[0]["url"]

        # Apply specific verified official structures
        if target_id == "gate-cse" and status == "OFFICIAL_VERIFIED":
            target["sectionalPolicy"] = "NONE"
            target["sectionalSummary"] = "Officially verified: no sectional cutoff (GA 15 + Core CS 85 = 100 marks)."
            target["overallPolicy"] = "ANNUAL_PUBLISHED_ONLY"
            target["annualQualifyingMarks"] = {
                "2025": {"General/UR": 29.2, "EWS": 26.2, "OBC-NCL": 26.2, "SC": 19.4, "ST": 19.4, "PwBD": 19.4},
                "2026": {"General/UR": 30.0, "EWS": 27.0, "OBC-NCL": 27.0, "SC": 20.0, "ST": 20.0, "PwBD": 20.0},
            }
            target["overallSummary"] = "Official annual qualifying marks: 2025 (UR 29.2, EWS/OBC-NCL 26.2, SC/ST/PwD 19.4); 2026 (UR 30.0, EWS/OBC-NCL 27.0, SC/ST/PwD 20.0)."
            stats["verifiedSectionalExams"].append(target_id)
            stats["verifiedOverallExams"].append(target_id)
        elif target_id == "upsc-cse" and status == "OFFICIAL_VERIFIED":
            target["sectionalSummary"] = "Officially verified (2023 & 2024 PDFs): CSAT 33% (66/200) mandatory; Mains competitive papers >= 10% each."
            target["mainsPerPaperMinPct"] = 10.0
            stats["verifiedSectionalExams"].append(target_id)
        elif target_id == "capf-ac" and status == "OFFICIAL_VERIFIED":
            target["sectionalPolicy"] = "CAPF_PAPER_II_MIN"
            target["paperIIMinMarksByCategory"] = {
                "General/UR": 50.0, "EWS": 50.0, "OBC-NCL": 50.0, "SC": 50.0, "ST": 50.0, "PwBD": 50.0, "Ex-servicemen": 30.0
            }
            target["sectionalSummary"] = "Officially verified (2022/2023/2025 PDFs): Paper-II minimum 25% (50/200) for UR/EWS/OBC/SC/ST; 15% (30/200) for Ex-Servicemen."
            stats["verifiedSectionalExams"].append(target_id)
        elif target_id == "cds" and status == "OFFICIAL_VERIFIED":
            target["sectionalSummary"] = "Officially verified (CDS II 2021 PDF): 20% (20/100) minimum in EACH subject. 2022-2025 cycles NOT_VERIFIED."
            target["noReservationCategories"] = True
            stats["verifiedSectionalExams"].append(target_id)
        elif target_id == "up-police-si" and status == "OFFICIAL_VERIFIED":
            target["officialSourceVerified"] = True
            target["officialNotes"] = "UPPRPB uses normalised scores and separates Civil Police SI from Ministerial SI/ASI cadres."
            stats["remainingUnverified"].append(target_id + " (numeric cutoff values pending)")
        else:
            # Pattern-only or source-located NOT_VERIFIED records (e.g., CGCAT, IMD, SSC CPO)
            if rec.get("sectionDefinitions") and not target.get("sectionDefinitions"):
                target["sectionDefinitions"] = rec["sectionDefinitions"]
            if rec.get("overallMaximumMarks") and not target.get("overallMaximumMarks"):
                target["overallMaximumMarks"] = rec["overallMaximumMarks"]
            if rec.get("markingScheme") and rec["markingScheme"].get("correct") is not None:
                target["markingScheme"] = rec["markingScheme"]
            stats["remainingUnverified"].append(target_id)

        stats["updated"] += 1

    qr["version"] = "1.1"
    qr["lastOfficialMerge"] = "2026-12-30"
    QR_PATH.write_text(json.dumps(qr, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return stats


if __name__ == "__main__":
    if not OFFICIAL_QR_PATH.exists():
        raise SystemExit(f"Missing {OFFICIAL_QR_PATH}")
    data = json.loads(OFFICIAL_QR_PATH.read_text(encoding="utf-8"))
    print(json.dumps(merge_rules(data), indent=2))
