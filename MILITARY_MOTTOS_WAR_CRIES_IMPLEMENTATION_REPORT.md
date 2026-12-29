# Military Mottos & War Cries — Implementation Report

## Delivery Summary

- Dedicated homepage module: **MILITARY MOTTOS & WAR CRIES**
- Dedicated page: `military-mottos.html`
- Canonical dataset: `data/military-mottos-war-cries.json`
- Revision module: `data/revision/defence/military-mottos-war-cries-revision.md`
- Competitive question bank: `data/military-mottos-war-cries-250.json`
- Timed tests: **8 test papers**
- Instant learning, flashcards, search/filtering, bookmarks, weak-topic tracking and spaced-repetition intervals are implemented.

## Actual Counts

- Canonical formations/facts: **46**
- Original mandatory categories represented: Armed Forces 4, CAPFs/special security 7, Indian Army regiments 17
- Additional formations: **18**
- Available MCQs: **250**
- Unique MCQ IDs: **250**
- Unique question wording: **229**; the remainder use a few intentional repeated examination structures with distinct facts/options.
- Timed test configurations: **8**
- Timed test sizes/durations: 15/8, 25/15, 25/15, 25/15, 25/15, 30/20, 50/30 and 100/60 minutes
- Difficulty distribution: Easy 38 (15.2%), Moderate 87 (34.8%), Hard 88 (35.2%), Very Hard 37 (14.8%)
- War cry questions: **25** (17 direct identification and 8 reverse association)
- Exact duplicate question text found against all existing JSON datasets: **0**

## Mandatory 29-Entry Coverage

All 29 supplied names are represented in the canonical data:

1. Indian Army
2. Indian Navy
3. Indian Air Force
4. Indian Coast Guard
5. CRPF
6. CISF
7. BSF
8. ITBP
9. Sashastra Seema Bal
10. Assam Rifles
11. NSG
12. Para Special Forces
13. Rajputana Rifles
14. Rajput Regiment
15. Jat Regiment
16. Kumaon Regiment
17. Punjab Regiment
18. Sikh Regiment
19. Sikh Light Infantry
20. Gorkha Rifles
21. Maratha Light Infantry
22. Dogra Regiment
23. Garhwal Rifles
24. Bihar Regiment
25. Mahar Regiment
26. Madras Regiment
27. The Grenadiers
28. Jammu & Kashmir Rifles
29. Naga Regiment

The source PDF itself was not present in the workspace, so the extracted PDF table text could not be independently compared byte-for-byte. The canonical facts use official service-force portals where available and mark weak or category-sensitive facts.

## Corrected / Safety-Flagged Entries

- Assam Rifles: **Sentinels of the North-East** is marked disputed because it is a widely used slogan/popular designation and is not assumed to be an official motto.
- Maratha Light Infantry and Dogra Regiment: Sanskrit transliteration and war-cry details are marked disputed where reliable cross-source consistency is insufficient.
- Maratha Light Infantry: `Kartavyam Anadwat` is retained with a verification warning, not presented as settled.
- Dogra Regiment: `Kartavyam Anvatvam` is retained with a verification warning, not presented as settled.
- Parachute/Para formations: `Balidan Param Dharma` and `Men Apart, Every Man an Emperor` are separated from unverified classification claims.
- MARCOS and Garud Commando Force: English slogans are not used as official verified mottos.
- Arunachal Scouts and Sikkim Scouts: motto and war cry fields are intentionally blank and marked unverified.

## Additional Verified / Partially Verified Formations

The dataset includes Parachute Regiment, Brigade of the Guards, Mechanised Infantry Regiment, Jammu and Kashmir Light Infantry, Ladakh Scouts, Arunachal Scouts, Sikkim Scouts, Armoured Corps, Regiment of Artillery, Corps of Engineers, Corps of Signals, Army Service Corps, Army Medical Corps, Army Ordnance Corps, Corps of EME, MARCOS and Garud Commando Force. Unverified fields remain blank or flagged and are excluded from guaranteed answer keys.

## Source References

- Indian Army: https://indianarmy.nic.in/
- Indian Navy: https://www.indiannavy.nic.in/
- Indian Air Force: https://indianairforce.nic.in/
- Indian Coast Guard: https://indiancoastguard.gov.in/
- CRPF: https://crpf.gov.in/
- CISF: https://cisf.gov.in/
- BSF: https://bsf.gov.in/
- ITBP: https://itbp.gov.in/
- Sashastra Seema Bal: https://ssb.gov.in/
- Assam Rifles: https://assamrifles.gov.in/
- NSG: https://nsg.gov.in/

## Validation

- Local HTTP smoke test: **15 pages passed, 0 failed**
- JavaScript syntax: `js/military-mottos.js`, `js/test.js`, and `js/result.js` passed `node --check`
- JSON validation: canonical, question-bank and revision-index JSON validated successfully
- Timed tests use the existing `test.html` engine and existing negative-marking, palette, timer and result systems
- Negative marking is stored as `-1/3` (0.3333333333333333 full precision) for military timed tests
- Submission state is integrated into the existing `lakshya_mocktest` local result-storage system
- Instant-learning and flashcard progress remain separate from timed-test state

## Duplicate and Unresolved Audit

- No exact military question text duplicates existing JSON question datasets.
- No genuine previous-year questions are claimed.
- All 250 entries are labelled PYQ-pattern/original practice using canonical facts.
- Unresolved slogan, motto and war-cry claims are explicitly visible in the revision and canonical datasets instead of being converted into guaranteed MCQ answers.
