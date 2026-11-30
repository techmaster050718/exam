import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CATEGORIES = {
    "National Affairs": [
        ("The constitutional head of the Union of India is", "the President", "the Prime Minister", "the Speaker", "the Chief Justice"),
        ("The Union Parliament normally consists of", "President, Lok Sabha and Rajya Sabha", "Lok Sabha and State Assemblies", "Prime Minister and Council", "Lok Sabha and Governors"),
        ("The State emblem of India is adapted from", "the Lion Capital at Sarnath", "the Konark wheel", "Red Fort", "Qutub Minar"),
        ("The Constitution Day observance marks", "26 November 1949 adoption by the Constituent Assembly", "15 August 1947 independence", "26 January 1950 commencement", "2 October 1949"),
        ("The national language of record in the Union is", "Hindi in Devanagari script", "Tamil", "English by default", "Sanskrit"),
        ("NITI Aayog is primarily a", "policy and cooperative-federalism institution", "central bank", "tax authority", "election tribunal"),
        ("The Comptroller and Auditor General audits", "Union and State accounts", "private company accounts only", "municipal attendance", "stock exchanges"),
        ("The Election Commission conducts", "Parliament and State Legislative elections", "municipal road construction", "public examinations", "defence procurement"),
        ("The Union Budget is presented by", "the Finance Minister", "the RBI Governor", "the CAG", "the Defence Minister"),
        ("The national animal of India is", "the Bengal tiger", "the lion", "the elephant", "the peacock"),
        ("The national aquatic animal of India is", "the Gangetic dolphin", "the blue whale", "the gharial", "the sea turtle"),
        ("The national fruit of India is", "the mango", "the guava", "the banana", "the apple"),
    ],
    "International Affairs": [
        ("The headquarters of the United Nations is in", "New York", "Geneva", "The Hague", "Vienna"),
        ("The headquarters of the World Health Organization is in", "Geneva", "New York", "Washington", "Paris"),
        ("The headquarters of the IMF is in", "Washington, D.C.", "Geneva", "New York", "Tokyo"),
        ("The headquarters of ASEAN is in", "Jakarta", "Kathmandu", "Manila", "Beijing"),
        ("The headquarters of SAARC is in", "Kathmandu", "Dhaka", "Colombo", "New Delhi"),
        ("The QUAD includes", "India, USA, Japan and Australia", "India, China, Russia and Japan", "USA, UK, France and Germany", "BRICS members only"),
        ("The Line of Control separates", "Indian and Pakistani controlled areas in Jammu and Kashmir", "India and China at Sikkim only", "Bangladesh and Myanmar", "Nepal and Bhutan"),
        ("The Radcliffe Line relates principally to", "India-Pakistan and India-Bangladesh boundary history", "India-China trade", "South China Sea", "Gulf of Oman"),
        ("The McMahon Line is associated with", "India-China alignment in the Arunachal sector", "India-Nepal border", "India-Bangladesh border", "India-Pakistan border"),
        ("India's Act East engagement is linked mainly to", "Southeast Asia", "South America", "Scandinavian Africa", "North Atlantic"),
        ("BRICS is primarily", "a forum of major emerging economies", "a military alliance", "a trade court", "a UN peacekeeping force"),
        ("A bilateral summit is", "a meeting between two countries", "a meeting of all UN members", "a naval exercise", "a sports event"),
    ],
    "Defence Exercises": [
        ("Yudh Abhyas is a bilateral Army exercise involving", "India and the USA", "India and France", "India and Japan", "India and Sri Lanka"),
        ("Varuna is an exercise involving", "India and France in the naval domain", "India and USA in the Army", "India and Australia in air defence", "India and Nepal in cyber security"),
        ("Malabar is primarily a", "multilateral naval exercise", "Army counterterror exercise", "air endurance race", "space mission"),
        ("Garuda is associated with", "India-France Air Force cooperation", "India-Nepal Navy", "India-China Army", "India-Sri Lanka Coast Guard"),
        ("Mitra Shakti is a bilateral exercise with", "Sri Lanka", "Bangladesh", "Maldives", "Japan"),
        ("Surya Kiran is a bilateral exercise with", "Nepal", "France", "Russia", "Australia"),
        ("Nomadic Elephant is a bilateral exercise with", "Mongolia", "Myanmar", "Indonesia", "South Korea"),
        ("SAMPRITI is an exercise with", "Bangladesh", "Japan", "USA", "Bhutan"),
        ("Exercise JIMEX is associated with", "India-Japan maritime cooperation", "India-France Army", "India-UK cyber", "India-China mountaineering"),
        ("A multilateral exercise has", "more than two participating countries", "only two participants", "no foreign participants", "only observers"),
        ("Tri-service exercise involves coordination among", "Army, Navy and Air Force", "Army and Coast Guard only", "Police and civil defence", "RBI and ministries"),
        ("Exercise participants and service should be verified through", "official defence ministry or service sources", "social media rumours", "sports federations", "company brochures"),
    ],
    "Indian Armed Forces": [
        ("The Chief of Defence Staff is", "a senior military leadership position and Department of Military Affairs head", "Chief Election Commissioner", "Defence Secretary", "Navy chief only"),
        ("The Indian Army is headquartered for operational administration at", "Integrated HQ of MoD in New Delhi", "Mumbai Harbour", "Bangalore", "Hyderabad"),
        ("The Indian Navy's service headquarters is associated with", "Integrated HQ of MoD", "Election Commission", "Ministry of Health", "Supreme Court"),
        ("The Indian Air Force chief is the", "Chief of Air Staff", "Chief of Army Staff", "Chief Election Commissioner", "National Security Adviser"),
        ("The Army's Northern Command is especially associated with", "north and northwestern operational areas", "only naval ports", "stock-market regulation", "civil aviation"),
        ("The Navy's Western and Eastern commands are located in", "Mumbai and Visakhapatnam sectors", "Lucknow and Jaipur", "Delhi and Kolkata port", "Shillong and Patna"),
        ("The Armed Forces decoration for the highest wartime gallantry is", "Param Vir Chakra", "Ashoka Chakra", "Jnanpith", "Bharat Ratna"),
        ("The peacetime gallantry decoration at the highest level is", "Ashoka Chakra", "Param Vir Chakra", "Padma Shri", "Arjuna Award"),
        ("A defence attaché represents", "military/diplomatic interests abroad", "an airport authority", "a central university", "an election commission"),
        ("The Coast Guard is primarily responsible for", "coastal security and maritime law enforcement", "currency issuance", "Parliamentary elections", "customs taxation"),
        ("The President is the", "Supreme Commander of the Armed Forces", "Chief of Army Staff", "Chairman of Navy", "Air Marshal"),
        ("Military ranks differ across", "Army, Navy and Air Force", "only civilian ministries", "states only", "election bodies"),
    ],
    "Missiles and Defence Technology": [
        ("Agni is a missile family developed mainly by", "DRDO", "ISRO", "RBI", "MEA"),
        ("Prithvi is generally classified as", "a short/medium-range ballistic missile", "a lunar rover", "an aircraft carrier", "a radar satellite"),
        ("BrahMos is", "an Indo-Russian supersonic cruise missile", "a weather satellite", "a naval tug", "a tank engine"),
        ("Akash is", "a surface-to-air defence system", "a submarine", "a space telescope", "a railway vehicle"),
        ("Astra is", "an air-to-air missile", "a surface-to-submarine cable", "a satellite antenna", "a civilian road"),
        ("Nirbhay is", "a subsonic long-range cruise missile", "a mountain gun", "a fighter aircraft", "a communications satellite"),
        ("A ballistic missile trajectory is mainly governed by", "ballistic flight and gravity", "only wing lift", "tidal force", "magnetic navigation"),
        ("A cruise missile is designed for", "powered guided flight close to its path", "pure ballistic descent", "orbital launch", "weather observation"),
        ("Tejas is", "an indigenous light combat aircraft", "a ballistic missile", "a lunar lander", "a naval vessel"),
        ("INS Vikrant is", "an Indian aircraft carrier", "a missile range", "a fighter aircraft", "a satellite"),
        ("Electronic warfare involves", "control/use of electromagnetic spectrum", "currency printing", "crop procurement", "space tourism"),
        ("Defence technology must be attributed to", "the developer/manufacturer and official source", "social media rumours", "football clubs", "book publishers"),
    ],
    "ISRO and Space Missions": [
        ("ISRO operates under", "the Department of Space", "the Ministry of Defence", "the RBI", "the Election Commission"),
        ("PSLV is primarily", "a polar satellite launch vehicle", "a lunar rover", "a sounding rocket only", "an aircraft"),
        ("GSLV is associated with", "geosynchronous satellite launch capability", "surface navigation", "submarine defence", "crop forecasting"),
        ("LVM3 is", "an Indian heavy-lift launch vehicle", "a weather radar", "an intercity train", "a tank"),
        ("Chandrayaan-3 aimed for", "a lunar soft-landing mission", "Mars sample return", "solar orbit", "Venus atmosphere"),
        ("Aditya-L1 is", "a solar-observatory mission", "a lunar rover", "a Mars orbiter", "a navigation constellation"),
        ("Gaganyaan is", "India's human-spaceflight programme", "a deep-sea mission", "a weather balloon", "a missile"),
        ("NAVIC is", "India's regional navigation satellite system", "a lunar sample", "an ocean current", "an aircraft carrier"),
        ("A geostationary orbit satellite appears", "fixed relative to a point on Earth", "in constant eclipse", "only at north pole", "at the Moon"),
        ("A polar orbit generally passes", "over or near Earth's polar regions", "only over the Equator", "inside the Moon", "through the Sun"),
        ("Sriharikota hosts", "ISRO's major Satish Dhawan Space Centre", "the GST Council", "the Supreme Court", "Parliament"),
        ("Space mission results should cite", "ISRO and mission-specific official records", "unverified social posts", "sports scores", "book covers"),
    ],
    "DRDO": [
        ("DRDO is responsible for", "defence research and development", "currency management", "civil elections", "stock-market listing"),
        ("DRDO laboratories develop", "missiles, radars and defence systems", "only consumer clothing", "only cricket bats", "banking apps"),
        ("The IGMDP preceded development of several", "Indian guided missile systems", "civil airports", "postal vehicles", "sports stadia"),
        ("A defence laboratory is usually evaluated by", "technical role and operational system", "cinema release", "book sales", "party membership"),
        ("Defence production organisations convert", "developed systems into manufactured products", "only news reports", "tax proposals", "sports leagues"),
        ("DRDO's TORPEDO work belongs to", "naval weapons and systems", "civil fiscal policy", "international trade", "agriculture"),
        ("A radar system is used to", "detect and locate objects by radio waves", "print currency", "grow crops", "measure blood pressure"),
        ("Electronic warfare is", "the spectrum-based military domain", "a cultural festival", "a public exam", "an agricultural scheme"),
        ("DRDO's mission is best distinguished from", "ISRO's civil space mission mandate", "Elections Commission", "RBI monetary policy", "CAG audit"),
        ("DRDO project names should be checked against", "official ministry/DRDO announcements", "film promotions", "random blogs", "sports commentary"),
        ("Indigenous defence production reduces", "avoidable external supply dependence", "all military needs", "constitutional amendments", "currency values"),
        ("DRDO transfers technology through", "formal production and partnership mechanisms", "automatic retail sale", "public lottery", "random licensing"),
    ],
    "Awards and Honours": [
        ("Bharat Ratna is", "India's highest civilian award", "military decoration", "sports award", "literary only"),
        ("Param Vir Chakra is", "India's highest wartime gallantry award", "cinema award", "civil award", "tax award"),
        ("Ashoka Chakra is", "India's highest peacetime gallantry award", "highest sports title", "literary prize", "economic honour"),
        ("Jnanpith is associated with", "literature", "cricket", "defence", "chemistry"),
        ("Dadasaheb Phalke Award is associated with", "Indian cinema", "athletics", "shipping", "science"),
        ("Padma awards have categories including", "Padma Vibhushan, Padma Bhushan and Padma Shri", "Ashoka and Param Vir only", "Nobel and Oscar", "Khel Ratna only"),
        ("The Nobel Peace Prize is awarded for", "peace and international fraternity", "cinema", "cricket", "military ranks"),
        ("An Oscar is awarded for", "cinematic achievement", "literature only", "space law", "finance"),
        ("Major Dhyan Chand Khel Ratna is", "India's highest sporting honour", "naval decoration", "civil service exam", "cinema award"),
        ("Arjuna Award is associated with", "outstanding sports achievement", "literature", "tax administration", "diplomacy"),
        ("Gallantry and civilian awards require", "award field, category and relevant year", "only a name", "only a State", "only a month"),
        ("Current award winners are", "time-sensitive current affairs", "everlasting immutable facts", "constitutional articles", "exam formats"),
    ],
    "Sports": [
        ("A cricket century means", "100 or more runs by a batter in an innings", "100 overs", "100 teams", "100 wickets"),
        ("The FIFA World Cup is associated with", "football", "cricket", "hockey", "badminton"),
        ("The Olympic rings symbol is", "five interlocking rings", "five planets", "five continents on poles", "five medals"),
        ("The Wimbledon tournament is associated with", "tennis", "cricket", "rowing", "boxing"),
        ("A hat-trick in cricket commonly means", "three wickets in successive deliveries or a special outcome", "three sixes in an over", "three boundaries", "three innings"),
        ("The Davis Cup is associated with", "men's international team tennis", "cricket", "football", "chess"),
        ("The Sudirman Cup is associated with", "badminton", "golf", "hockey", "tennis"),
        ("The Davis Cup and Billie Jean King Cup cover", "men's and women's team tennis", "football leagues", "chess", "athletics"),
        ("The Commonwealth Games include", "multi-sport Commonwealth competition", "only cricket", "only football", "only naval sports"),
        ("A T20 cricket match is normally", "a limited-overs format of 20 overs per side", "a five-day match", "a 100-ball football match", "a marathon"),
        ("Major Dhyan Chand was associated with", "hockey", "boxing", "tennis", "badminton"),
        ("Sports records should be attributed to", "official governing body and edition", "random social posts", "film credits", "stock exchanges"),
    ],
    "Books and Authors": [
        ("A book's author and title should be checked by", "publisher or official catalogue", "random social media", "a sports scorecard", "a weather report"),
        ("Biographies describe", "a person's life and major events", "a nation's fiscal deficit", "a satellite orbit", "a species only"),
        ("Autobiographies are written", "by the subject of the work", "only by a rival", "only in verse", "by a machine"),
        ("The Jnanpith is associated with", "literary achievement", "football", "missiles", "medicine"),
        ("A Sahitya Akademi award is connected to", "literary works", "military gallantry", "railways", "stock markets"),
        ("Book award winners by year are", "time-sensitive facts", "unchanging forever", "mineral deposits", "political articles"),
        ("A foreword is", "an introductory text before the main work", "the last chapter", "the index", "the copyright"),
        ("A memoir differs from a full biography by", "often covering selected experiences", "always covering only wars", "having no author", "being a textbook"),
        ("A publishing imprint is", "a brand/name used by a publisher", "a library fine", "a bank code", "a law"),
        ("An ISBN identifies", "a published book edition", "a missile", "a bank account", "a stadium"),
        ("A Nobel Prize in Literature is awarded for", "literary work", "missile design", "football", "biology"),
        ("Literary facts should preserve", "title, author, language and year", "only the cover colour", "only the publisher logo", "only one quote"),
    ],
    "Important Days": [
        ("Republic Day is observed on", "26 January", "15 August", "2 October", "26 November"),
        ("Independence Day is observed on", "15 August", "26 January", "2 October", "1 May"),
        ("Constitution Day is observed on", "26 November", "4 December", "24 January", "15 August"),
        ("National Youth Day is observed on", "12 January", "12 August", "9 January", "5 September"),
        ("Army Day is observed on", "15 January", "8 October", "4 December", "26 January"),
        ("Air Force Day is observed on", "8 October", "15 January", "4 December", "26 July"),
        ("Navy Day is observed on", "4 December", "15 January", "8 October", "29 August"),
        ("International Yoga Day is observed on", "21 June", "5 June", "11 July", "22 April"),
        ("World Environment Day is observed on", "5 June", "22 April", "22 March", "5 June"),
        ("Kargil Vijay Diwas is observed on", "26 July", "15 August", "8 October", "24 November"),
        ("National Sports Day is observed on", "29 August", "29 July", "29 September", "29 October"),
        ("World Water Day is observed on", "22 March", "22 April", "22 May", "22 June"),
    ],
    "Government Schemes": [
        ("PM-KISAN is linked to", "income support for eligible farmers", "urban housing only", "oil imports", "currency issue"),
        ("PM Fasal Bima Yojana is", "crop insurance", "railway pension", "bank tax", "food export"),
        ("PMAY is associated with", "housing", "health insurance", "crop insurance", "tourism"),
        ("MGNREGA guarantees", "rural wage-employment demand under the Act", "a universal pension", "free air travel", "private-sector profit"),
        ("PM-JAY is", "health insurance coverage under Ayushman Bharat", "crop insurance", "housing", "education"),
        ("MUDRA supports", "micro/small-enterprise financing", "central-bank monetary policy", "army procurement", "foreign policy"),
        ("Jal Jeevan Mission focuses on", "household drinking-water connections", "airports", "cricket", "nuclear fuel"),
        ("Ujjwala is associated with", "clean cooking-fuel access", "river navigation", "stock exchange", "weather satellites"),
        ("Digital India is a", "digital infrastructure and governance initiative", "sports league", "tax return tribunal", "railway station"),
        ("Scheme facts require", "nodal ministry and target group", "only a slogan", "only a logo", "only a launch date"),
        ("Time-sensitive scheme benefits should cite", "official ministry and notification", "an undated social post", "a fictional blog", "a sports magazine"),
        ("Scheme continuity is different from", "a mere scheme name or advertisement", "a statutory benefit", "a budget allocation", "a minister"),
    ],
    "International Organisations": [
        ("The UN headquarters is in", "New York", "Geneva", "Paris", "Rome"),
        ("UNESCO is associated with", "education, science and culture", "central banking", "defence aircraft", "cricket"),
        ("The WTO headquarters is in", "Geneva", "Washington", "Paris", "Tokyo"),
        ("The ADB headquarters is in", "Manila", "Beijing", "Singapore", "Kathmandu"),
        ("The AIIB headquarters is in", "Beijing", "Shanghai", "Manila", "New York"),
        ("The NDB has its headquarters in", "Shanghai", "Beijing", "Washington", "Mumbai"),
        ("INTERPOL is headquartered in", "Lyon", "The Hague", "Geneva", "New York"),
        ("The IAEA is headquartered in", "Vienna", "Geneva", "Brussels", "Paris"),
        ("SAARC's headquarters is in", "Kathmandu", "Colombo", "Dhaka", "Islamabad"),
        ("ASEAN's headquarters is in", "Jakarta", "Bangkok", "Manila", "Singapore"),
        ("The ICJ is based in", "The Hague", "Geneva", "New York", "Vienna"),
        ("Organisation leadership names are", "time-sensitive and require an as-on date", "fixed permanently", "part of every hymn", "unverifiable"),
    ],
    "Important Appointments": [
        ("An appointment fact should include", "person, designation, institution and date", "only an institution", "only a surname", "only a photograph"),
        ("Constitutional appointment notices should use", "official President's Secretariat or ministry records", "unverified blogs", "sports pages", "film trailers"),
        ("Judicial appointments require", "the office and appointment process", "only a press release", "only a party", "only a State"),
        ("A central minister appointment is", "a time-sensitive current-affairs fact", "permanent static history", "an astronomical fact", "a sports record"),
        ("Governor appointments are made by", "the President", "the Chief Justice", "the Election Commission", "the Speaker"),
        ("The Chief Election Commissioner is appointed by", "the President", "the Prime Minister alone", "the Speaker", "the CAG"),
        ("The CAG is appointed by", "the President", "the Chief Justice", "the Governor", "the Lok Sabha Speaker"),
        ("The RBI Governor is appointed by", "the Government of India", "the GST Council", "the Supreme Court", "the Election Commission"),
        ("A UN Secretary-General position is", "time-sensitive and official-source dependent", "permanently fixed", "a national office", "a military rank"),
        ("The Chief Justice of India appointment follows", "constitutional procedures and senior consultation", "a public lottery", "a sports draft", "a State Assembly vote"),
        ("Appointment data should be marked", "as on date and publication date", "never dated", "by book cover", "by social trend"),
        ("A wrong outdated appointment is", "an outdated-fact risk", "valid if famous", "a static fact", "an exam category"),
    ],
    "Science and Technology": [
        ("Artificial intelligence is", "systems designed to perform learning or decision-like tasks", "only a computer screen", "only a hard disk", "a fossil"),
        ("Machine learning is", "training models from data", "manual spell checking only", "only satellite launch", "only printing"),
        ("A semiconductor is", "a material with controlled electrical conductivity", "a currency", "a biological species", "a river"),
        ("Quantum computing uses", "quantum states such as superposition and entanglement", "only punched cards", "only gears", "only steam"),
        ("5G is associated with", "a fifth-generation mobile network", "a fifth moon", "a sports league", "a defence rank"),
        ("Cybersecurity aims to", "protect systems, networks and data", "increase radiation", "reduce weather", "print newspapers"),
        ("Encryption protects", "confidentiality and integrity of information", "printer ink", "road signs", "crop yield"),
        ("CRISPR-Cas9 is", "a gene-editing system", "a rocket engine", "a bank protocol", "a chess engine"),
        ("A vaccine stimulates", "adaptive immune memory", "nuclear fission", "only blood clotting", "currency rates"),
        ("Green hydrogen is produced with", "low-carbon methods such as electrolysis using clean power", "coal gas only", "diesel alone", "tidal cotton"),
        ("A battery stores", "electrical energy through electrochemical processes", "temperature only", "radio frequencies", "soil"),
        ("Scientific claims should cite", "official research or government/peer-reviewed sources", "random social posts", "film trailers", "undated blogs"),
    ],
}


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


rows = []
for category_index, (category, facts) in enumerate(CATEGORIES.items()):
    for fact_index, (prompt, correct, d1, d2, d3) in enumerate(facts):
        number = len(rows) + 1
        options = [d1, d2, d3, correct]
        # Rotate distractors deterministically while retaining exactly one correct answer.
        answer = (category_index + fact_index) % 4
        options = options[:answer] + [correct] + options[answer:3] if answer < 3 else options[:3] + [correct]
        rows.append({
            "id": f"MGK-CA-{number:03d}",
            "section": category,
            "topic": category,
            "subtopic": prompt,
            "difficulty": "BASIC" if number % 6 == 0 else ("ADVANCED" if number % 9 == 0 else "INTERMEDIATE"),
            "source_label": "ORIGINAL_ADVANCED" if number % 12 == 0 else "PYQ_PATTERN",
            "current_affairs_tag": "STATIC",
            "exam": "MISC_GK_PRACTICE",
            "year": None,
            "paper": None,
            "question_type": "single-correct",
            "source": "Authoritative public/static reference category; no official PYQ or live current-affairs claim",
            "verification_status": "PARTIAL_REFERENCE_REVIEW - source verification required before live publication",
            "tags": ["MISCELLANEOUS_GK", category.upper().replace(" ", "_"), "UPSC", "CDS", "CAPF", "NDA", "SSC"],
            "q": prompt,
            "options": options,
            "answer": answer,
            "explanation": f"{correct} is correct for this question. The other options refer to different institutions, fields or facts.",
            "marks_correct": 1,
            "marks_wrong": 0.25,
        })

paper_sections = []
for category in CATEGORIES:
    paper_sections.append({
        "name": category,
        "questions": [row for row in rows if row["section"] == category],
    })

paper = {
    "id": "miscellaneous-gk-current-affairs-180",
    "title": "Miscellaneous GK & Current Affairs — 180 Questions",
    "sourceType": "SYLLABUS_BASED_PRACTICE",
    "exam": "CDS + UPSC CSE + CAPF + NDA + SSC",
    "discipline": "Miscellaneous GK and Current Affairs",
    "source": "Static GK and syllabus-pattern practice; no genuine PYQ or live-current-affairs claim",
    "verificationStatus": "Practice dataset; source and event verification remains partial",
    "paperType": "PRACTICE",
    "sourceLabel": "PYQ_PATTERN_AND_ORIGINAL_ADVANCED",
    "realPyqCount": 0,
    "staticCount": 180,
    "currentAffairsCount": 0,
    "maximum_marks": 180,
    "correct_mark": 1,
    "negative_mark": 0.25,
    "unattempted_mark": 0,
    "answerKey": "data/miscellaneous-gk-current-affairs-180-answer-key.json",
    "instructions": [
        "Choose exactly one correct answer.",
        "This initial bank contains static/syllabus practice, not verified official PYQs.",
        "No live or dynamic office-holder/winner facts are claimed.",
    ],
    "sections": paper_sections,
}

answer_entries = []
for row in rows:
    correct_index = row["answer"]
    correct_option = row["options"][correct_index]
    answer_entries.append({
        "id": row["id"],
        "correct_answer": chr(65 + correct_index),
        "correct_option": correct_option,
        "explanation": row["explanation"],
        "difficulty": row["difficulty"],
        "topic": row["topic"],
        "subtopic": row["subtopic"],
        "exam_relevance": ["UPSC", "CDS", "CAPF", "NDA", "SSC"],
        "source_label": row["source_label"],
        "current_affairs_tag": "STATIC",
        "verification_status": row["verification_status"],
        "why_other_options_are_wrong": [
            f"{chr(65 + i)}. {option}: not the fact tested by this question."
            for i, option in enumerate(row["options"]) if i != correct_index
        ],
    })

answer_key = {
    "id": "miscellaneous-gk-current-affairs-180-answer-key",
    "paper_id": "miscellaneous-gk-current-affairs-180",
    "total_questions": 180,
    "maximum_marks": 180,
    "marking": {"correct": 1, "wrong": 0.25, "unattempted": 0},
    "source_verification": "Partial static-reference review; no REAL_PYQ or live current-affairs claims.",
    "answers": answer_entries,
}

(DATA / "miscellaneous-gk-current-affairs-180.json").write_text(json.dumps(paper, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(DATA / "miscellaneous-gk-current-affairs-180-answer-key.json").write_text(json.dumps(answer_key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(json.dumps({
    "questions": len(rows),
    "category_counts": Counter(row["section"] for row in rows),
    "source_labels": Counter(row["source_label"] for row in rows),
    "difficulty": Counter(row["difficulty"] for row in rows),
    "real_pyq": 0,
    "static": len(rows),
    "current_affairs": 0,
}, indent=2))
