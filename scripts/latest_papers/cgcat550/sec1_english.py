"""Section 1: English Language (Q1-Q100) for CGCAT 550-Q Advanced Practice Paper."""

SEC_ENGLISH = "English Language"


def make(num, section, topic, text, opts, ans, exp="", passage=None, passage_title=None, review=False, reason=None):
    return {
        "num": num,
        "section": section,
        "topic": topic,
        "q": text,
        "options": opts,
        "answer": ans,
        "explanation": exp,
        "passage": passage,
        "passageTitle": passage_title,
        "reviewRequired": review,
        "reviewReason": reason,
    }


def get_english():
    cloze = (
        "Maritime domain awareness relies on seamlessly fusing satellite telemetry, coastal radar feeds, "
        "and patrol vessel sightings. When anomalies ___(81)___, analysts must distinguish genuine distress "
        "or smuggling from routine fishing drift. Over-reliance on a single sensor ___(82)___ critical blind "
        "spots, especially during cyclonic squalls. Therefore, modern coast guards adopt ___(83)___ "
        "surveillance architectures that remain resilient under interference. Equally vital is rapid "
        "information sharing ___(84)___ littoral nations, ensuring that threats crossing jurisdictional "
        "boundaries are ___(85)___ promptly."
    )
    rc1 = (
        "Offshore renewable platforms present a dual challenge for maritime security agencies. Fixed wind "
        "turbines and subsea power cables expand critical national infrastructure far beyond traditional port "
        "boundaries. Unlike moving cargo vessels, these stationary installations cannot evade extreme weather "
        "or hostile interference. Moreover, their dense radar cross-sections can clutter coastal surveillance "
        "screens, masking small, low-profile boats operating nearby. Consequently, agencies are integrating "
        "passive acoustic arrays, autonomous surface drones, and satellite synthetic-aperture radar to "
        "maintain uninterrupted situational awareness around offshore energy zones without overburdening "
        "manned patrol fleets."
    )
    rc2 = (
        "Monsoon forecasting along the Indian peninsula has evolved from empirical coastal observation to "
        "coupled ocean-atmosphere modeling. Sea-surface temperatures in the equatorial Indian Ocean and the "
        "Pacific interact strongly with seasonal wind shear, shifting both the onset date and intra-seasonal "
        "break spells. Even a ten-day delay in onset disrupts kharif sowing, while intense localized "
        "cloudbursts overwhelm urban drainage designed for historical averages. Therefore, hydrologists "
        "emphasize pairing improved probabilistic forecasts with flexible reservoir operation and "
        "community-level early warning systems rather than relying on deterministic single-number predictions."
    )

    T_ERR = "Error Spotting"
    T_GAP = "Tenses, Articles & Prepositions"
    T_VN = "Active/Passive & Narration"
    T_IMP = "Sentence Improvement"
    T_SYN = "Synonyms"
    T_ANT = "Antonyms"
    T_ID = "Idioms & One-Word Substitutions"
    T_CLZ = "Cloze Test"
    T_PJ = "Para Jumbles"
    T_RC = "Reading Comprehension"

    return [
        # Error Spotting (1-15)
        make(1, SEC_ENGLISH, T_ERR, "Neither the Commanding Officer (A) / nor the petty officers was aware (B) / of the sudden squall approaching the sector. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "With 'neither…nor', the verb agrees with the nearest subject ('petty officers' → 'were aware')."),
        make(2, SEC_ENGLISH, T_ERR, "Scarcely had the patrol vessel (A) / dropped anchor in the harbour (B) / than the radio operator sounded the distress alert. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 2, "'Scarcely…when' is the correct correlative pair, not 'than'."),
        make(3, SEC_ENGLISH, T_ERR, "The crew, along with their navigator, (A) / have been rehearsing (B) / the evacuation drill since dawn. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "'Along with' does not make the subject plural; collective singular 'crew' takes 'has been rehearsing'."),
        make(4, SEC_ENGLISH, T_ERR, "Each of the newly inducted cadets (A) / were issued a waterproof chart (B) / and a calibrated magnetic compass. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "'Each of + plural noun' takes a singular verb: 'was issued'."),
        make(5, SEC_ENGLISH, T_ERR, "Had the radar technician detected (A) / the anomaly ten minutes earlier, (B) / the collision would be averted. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 2, "Third conditional requires 'would have been averted'."),
        make(6, SEC_ENGLISH, T_ERR, "One must strictly adhere (A) / to his assigned watch schedule (B) / while sailing in restricted waters. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "Indefinite pronoun 'one' takes the possessive 'one's', not 'his'."),
        make(7, SEC_ENGLISH, T_ERR, "The hydrographic survey revealed (A) / that the submerged reef lies (B) / more deeper than the old charts indicated. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 2, "Double comparative error: use 'deeper' instead of 'more deeper'."),
        make(8, SEC_ENGLISH, T_ERR, "Despite of heavy monsoon swells, (A) / the rescue helicopter successfully hoisted (B) / all seven fishermen to safety. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 0, "'Despite' is never followed by 'of' (use 'Despite' or 'In spite of')."),
        make(9, SEC_ENGLISH, T_ERR, "No sooner did the signal flare (A) / illuminate the horizon (B) / when the interceptor boat altered course. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 2, "'No sooner…than' is the correct pair, not 'when'."),
        make(10, SEC_ENGLISH, T_ERR, "I would rather prefer (A) / to stay on deck during the crossing (B) / than remain confined below. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 0, "Redundant pairing: use either 'would rather' or 'prefer', not both together."),
        make(11, SEC_ENGLISH, T_ERR, "The logistics wing ordered (A) / two hundred dozens of flares (B) / for the upcoming coastal exercise. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "After a definite number, use singular 'dozen' without 'of': 'two hundred dozen flares'."),
        make(12, SEC_ENGLISH, T_ERR, "Hardly did the fog lift (A) / before the convoy resumed (B) / its eastward passage toward Paradip. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "'Hardly' pairs with 'when' (standard rule in exams) rather than 'before'."),
        make(13, SEC_ENGLISH, T_ERR, "The tribunal found him guilty (A) / for neglecting standard operating procedures (B) / during the oil-spill containment. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 1, "'Guilty' takes the preposition 'of', not 'for'."),
        make(14, SEC_ENGLISH, T_ERR, "Unless you do not submit (A) / the revised clearance certificate, (B) / the vessel cannot depart tonight. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 0, "'Unless' is already negative; remove 'do not' → 'Unless you submit'."),
        make(15, SEC_ENGLISH, T_ERR, "She is senior than me (A) / by three years in the Coast Guard (B) / Engineering Branch. (C) / No error (D)",
             ["Part A", "Part B", "Part C", "No error"], 0, "Latin comparatives like 'senior' take 'to', not 'than': 'senior to me'."),

        # Tenses, Articles & Prepositions (16-30)
        make(16, SEC_ENGLISH, T_GAP, "By the time the relief ship reaches the island tomorrow, the stranded mariners ______ out of fresh water for two days.",
             ["will run", "would have run", "will have been running", "will have run"], 2, "Future continuous duration ('for two days' by a future point) uses future perfect continuous: 'will have been running'."),
        make(17, SEC_ENGLISH, T_GAP, "The treaty insists ______ strict verification of ballast-water discharge inside territorial zones.",
             ["for", "on", "with", "at"], 1, "Correct collocation: 'insist on'."),
        make(18, SEC_ENGLISH, T_GAP, "He was acquitted ______ all charges of dereliction after the board examined the voyage data recorder.",
             ["from", "of", "with", "against"], 1, "Correct collocation: 'acquitted of charges'."),
        make(19, SEC_ENGLISH, T_GAP, "It is high time the maritime authority ______ older transponders with dual-band satellite units.",
             ["replaces", "has replaced", "replaced", "will replace"], 2, "'It is high time' takes the simple past subjunctive: 'replaced'."),
        make(20, SEC_ENGLISH, T_GAP, "We spotted ______ European researcher aboard ______ Andaman ferry examining coral bleaching.",
             ["an; the", "a; the", "the; an", "a; a"], 1, "'European' starts with a /j/ consonant sound → 'a'; specific ferry → 'the'."),
        make(21, SEC_ENGLISH, T_GAP, "The submarine remained submerged ______ forty-eight hours to evade acoustic detection.",
             ["since", "from", "for", "during"], 2, "Duration of time uses 'for'."),
        make(22, SEC_ENGLISH, T_GAP, "The engineer abstained ______ commenting on the turbine failure pending metallurgical testing.",
             ["to", "by", "from", "against"], 2, "Correct collocation: 'abstain from'."),
        make(23, SEC_ENGLISH, T_GAP, "Hardly a day passes without the control room ______ a spurious beacon signal from fishing trawlers.",
             ["to receive", "receiving", "received", "receive"], 1, "After preposition 'without', use a gerund: 'receiving'."),
        make(24, SEC_ENGLISH, T_GAP, "If the current drops below two knots, the barge ______ the estuary before midnight.",
             ["clears", "would clear", "will clear", "had cleared"], 2, "First conditional: 'If + present simple, will + base verb'."),
        make(25, SEC_ENGLISH, T_GAP, "Her testimony is completely consistent ______ the timestamped logbook entries.",
             ["to", "for", "with", "by"], 2, "Correct collocation: 'consistent with'."),
        make(26, SEC_ENGLISH, T_GAP, "The captain prohibited the crew ______ using unshielded radios near the fuel depot.",
             ["to", "from", "against", "of"], 1, "Correct collocation: 'prohibit someone from doing something'."),
        make(27, SEC_ENGLISH, T_GAP, "Not until the gale subsided ______ the harbour master authorize outbound traffic.",
             ["the harbour master did", "did", "was", "has"], 1, "Negative adverbial 'Not until…' at the start triggers subject-auxiliary inversion: 'did'."),
        make(28, SEC_ENGLISH, T_GAP, "______ honesty of an officer on watch cannot be measured solely by inspection scores.",
             ["A", "An", "The", "No article"], 2, "Abstract noun qualified by 'of an officer' becomes definite → 'The honesty'."),
        make(29, SEC_ENGLISH, T_GAP, "He is adept ______ interpreting bathymetric contours even under poor visibility.",
             ["in", "at", "with", "for"], 1, "Correct collocation: 'adept at'."),
        make(30, SEC_ENGLISH, T_GAP, "No sooner had the warning been broadcast ______ fishermen began steering toward shelter.",
             ["when", "then", "than", "that"], 2, "'No sooner…than'."),

        # Voice & Narration (31-40)
        make(31, SEC_ENGLISH, T_VN, "Choose the correct passive form: 'The tribunal will have reviewed the salvage claim before Friday.'",
             ["The salvage claim will be reviewed by the tribunal before Friday.",
              "The salvage claim will have been reviewed by the tribunal before Friday.",
              "The salvage claim would have been reviewed by the tribunal before Friday.",
              "The salvage claim is being reviewed by the tribunal before Friday."], 1, "Future perfect passive: 'will have been + V3'."),
        make(32, SEC_ENGLISH, T_VN, "Choose the correct passive form: 'Who authorized the premature release of the weather advisory?'",
             ["By whom was the premature release of the weather advisory authorized?",
              "Who was the premature release of the weather advisory authorized by?",
              "By whom the premature release of the weather advisory was authorized?",
              "By whom had the premature release of the weather advisory been authorized?"], 0, "Formal passive of 'Who + past simple': 'By whom was + subject + V3?'."),
        make(33, SEC_ENGLISH, T_VN, "Choose the correct passive form: 'Someone must have tampered with the aft pressure valve.'",
             ["The aft pressure valve must be tampered with.",
              "The aft pressure valve had to be tampered with.",
              "The aft pressure valve must have been tampered with.",
              "The aft pressure valve should have been tampered with."], 2, "Modal perfect passive: 'must have been + V3'."),
        make(34, SEC_ENGLISH, T_VN, "Choose the correct passive form: 'Do not disregard the coastal exclusion perimeter.'",
             ["The coastal exclusion perimeter is not disregarded.",
              "Let the coastal exclusion perimeter not be disregarded.",
              "The coastal exclusion perimeter should not disregarded.",
              "Let not the coastal exclusion perimeter be disregard."], 1, "Negative imperative passive: 'Let + object + not be + V3'."),
        make(35, SEC_ENGLISH, T_VN, "Choose the correct active form: 'The beacon is believed to have been disabled deliberately.'",
             ["People believe that someone disables the beacon deliberately.",
              "People believed that someone disabled the beacon deliberately.",
              "People believe that someone disabled the beacon deliberately.",
              "Someone is believed to disable the beacon deliberately."], 2, "Present reporting verb ('is believed') + perfect passive infinitive ('to have been disabled') → 'People believe that someone disabled…'."),
        make(36, SEC_ENGLISH, T_VN, "Choose the correct indirect speech: The Commandant said, 'Did you verify the GPS coordinates before plotting the track?'",
             ["The Commandant asked whether I verified the GPS coordinates before plotting the track.",
              "The Commandant asked if I had verified the GPS coordinates before plotting the track.",
              "The Commandant asked had I verified the GPS coordinates before plotting the track.",
              "The Commandant enquired whether I have verified the GPS coordinates before plotting the track."], 1, "Past simple interrogative backshifts to past perfect without inversion."),
        make(37, SEC_ENGLISH, T_VN, "Choose the correct indirect speech: 'Let us inspect the lifeboats immediately,' the mate suggested.",
             ["The mate suggested that they should inspect the lifeboats immediately.",
              "The mate suggested to inspect the lifeboats immediately.",
              "The mate ordered that we inspect the lifeboats immediately.",
              "The mate proposed that let us inspect the lifeboats immediately."], 0, "'Let us' proposal converts to 'suggested that they/we should + V1'."),
        make(38, SEC_ENGLISH, T_VN, "Choose the correct indirect speech: The meteorologist said, 'Cold air sinks because it is denser than warm air.'",
             ["The meteorologist said that cold air sank because it was denser than warm air.",
              "The meteorologist said that cold air sinks because it is denser than warm air.",
              "The meteorologist told that cold air has sunk because it is denser than warm air.",
              "The meteorologist said cold air would sink because it is denser than warm air."], 1, "Universal scientific facts do not backshift in indirect speech."),
        make(39, SEC_ENGLISH, T_VN, "Choose the correct direct speech: He begged the sentry to let him enter the pier for a few minutes.",
             ["He said to the sentry, 'Let me enter the pier for a few minutes.'",
              "He said to the sentry, 'Please let me enter the pier for a few minutes.'",
              "He asked the sentry, 'Will you let me enter the pier?'",
              "He ordered the sentry, 'Allow me inside the pier for a few minutes.'"], 1, "'Begged' corresponds to a polite plea using 'Please'."),
        make(40, SEC_ENGLISH, T_VN, "Choose the correct indirect speech: 'What a treacherous current flows past that headland!' exclaimed the pilot.",
             ["The pilot exclaimed that a very treacherous current flowed past that headland.",
              "The pilot exclaimed what a treacherous current flowed past that headland.",
              "The pilot said that a treacherous current flows past that headland.",
              "The pilot exclaimed with sorrow that the current was treacherous."], 0, "Exclamatory 'What a + adj + noun' converts to 'exclaimed that a very + adj + noun' with past tense."),

        # Sentence Improvement (41-50)
        make(41, SEC_ENGLISH, T_IMP, "The patrol team returned to base [before the storm would break].",
             ["before the storm broke", "before the storm breaks", "before the storm had broken", "No improvement"], 0, "Use simple past 'before the storm broke' in a past-time adverbial clause."),
        make(42, SEC_ENGLISH, T_IMP, "Not only the engines failed [but also the backup generator ceased].",
             ["but the backup generator also ceased", "but also ceased the backup generator", "yet the backup generator also ceased", "No improvement"], 0, "Balanced placement: 'but the backup generator also ceased'."),
        make(43, SEC_ENGLISH, T_IMP, "The report is replete [of factual discrepancies] regarding vessel tonnage.",
             ["with factual discrepancies", "by factual discrepancies", "in factual discrepancies", "No improvement"], 0, "Correct collocation: 'replete with'."),
        make(44, SEC_ENGLISH, T_IMP, "Had he kept his temper, the negotiation [would not have been collapsed].",
             ["would not collapse", "would not have collapsed", "will not have collapsed", "No improvement"], 1, "'Collapse' is intransitive here; active third conditional 'would not have collapsed'."),
        make(45, SEC_ENGLISH, T_IMP, "She is one of those officers who [never compromises] on safety protocols.",
             ["never compromise", "has never compromised", "is never compromising", "No improvement"], 0, "'Who' refers to plural 'officers' → plural verb 'compromise'."),
        make(46, SEC_ENGLISH, T_IMP, "The cargo vessel was too heavily laden [that it could not cross] the sandbar.",
             ["for crossing", "to cross", "so as to cross", "No improvement"], 1, "'too + adjective + to-infinitive': 'to cross'."),
        make(47, SEC_ENGLISH, T_IMP, "With a view [to improve] interoperability, the two forces scheduled joint drills.",
             ["for improving", "to improving", "of improving", "No improvement"], 1, "'With a view to' is followed by a gerund: 'to improving'."),
        make(48, SEC_ENGLISH, T_IMP, "The officer spoke so softly that his orders [were hardly audible to] the bow crew.",
             ["were not hardly audible to", "were hardly audible for", "could hardly be heard by", "No improvement"], 3, "Original phrasing 'were hardly audible to' is idiomatic and grammatically correct."),
        make(49, SEC_ENGLISH, T_IMP, "No other port on the eastern seaboard is [as busy as] Visakhapatnam for bulk ore.",
             ["so busy than", "busier like", "more busier than", "No improvement"], 3, "'as busy as' is already correct."),
        make(50, SEC_ENGLISH, T_IMP, "The commander insisted on the map [being locked] inside the bridge safe.",
             ["to be locked", "locked", "that it is locked", "No improvement"], 3, "'insisted on + noun + being + V3' is standard grammatical usage."),

        # Synonyms (51-60)
        make(51, SEC_ENGLISH, T_SYN, "OBSTINATE", ["Compliant", "Intractable", "Ephemeral", "Timorous"], 1, "Obstinate = stubborn, intractable."),
        make(52, SEC_ENGLISH, T_SYN, "PERSPICACIOUS", ["Obtuse", "Astute", "Verbose", "Lethargic"], 1, "Perspicacious = having keen insight, astute."),
        make(53, SEC_ENGLISH, T_SYN, "RECALCITRANT", ["Defiant", "Docile", "Prudent", "Candid"], 0, "Recalcitrant = stubbornly resistant, defiant."),
        make(54, SEC_ENGLISH, T_SYN, "EPHEMERAL", ["Perennial", "Fleeting", "Tangible", "Rigorous"], 1, "Ephemeral = short-lived, fleeting."),
        make(55, SEC_ENGLISH, T_SYN, "UBIQUITOUS", ["Scarce", "Omnipresent", "Obscure", "Local"], 1, "Ubiquitous = present everywhere, omnipresent."),
        make(56, SEC_ENGLISH, T_SYN, "MITIGATE", ["Aggravate", "Alleviate", "Instigate", "Prolong"], 1, "Mitigate = lessen in severity, alleviate."),
        make(57, SEC_ENGLISH, T_SYN, "FASTIDIOUS", ["Careless", "Meticulous", "Hasty", "Indifferent"], 1, "Fastidious = very attentive to detail, meticulous."),
        make(58, SEC_ENGLISH, T_SYN, "PRAGMATIC", ["Idealistic", "Practical", "Erratic", "Frivolous"], 1, "Pragmatic = practical."),
        make(59, SEC_ENGLISH, T_SYN, "EQUIVOCAL", ["Unambiguous", "Ambiguous", "Categorical", "Definitive"], 1, "Equivocal = open to multiple interpretations, ambiguous."),
        make(60, SEC_ENGLISH, T_SYN, "TACITURN", ["Garrulous", "Reticent", "Boisterous", "Eloquent"], 1, "Taciturn = reserved/uncommunicative, reticent."),

        # Antonyms (61-70)
        make(61, SEC_ENGLISH, T_ANT, "AMELIORATE", ["Improve", "Exacerbate", "Assuage", "Rectify"], 1, "Ameliorate (improve) ↔ exacerbate (worsen)."),
        make(62, SEC_ENGLISH, T_ANT, "AUDACIOUS", ["Intrepid", "Diffident", "Resolute", "Venturesome"], 1, "Audacious (bold) ↔ diffident (shy/timid)."),
        make(63, SEC_ENGLISH, T_ANT, "BENEVOLENT", ["Altruistic", "Malevolent", "Philanthropic", "Magnanimous"], 1, "Benevolent (kind) ↔ malevolent (wishing harm)."),
        make(64, SEC_ENGLISH, T_ANT, "CANDID", ["Frank", "Dissembling", "Artless", "Direct"], 1, "Candid (truthful/frank) ↔ dissembling (deceitful)."),
        make(65, SEC_ENGLISH, T_ANT, "DILIGENT", ["Assiduous", "Indolent", "Meticulous", "Steadfast"], 1, "Diligent (hardworking) ↔ indolent (lazy)."),
        make(66, SEC_ENGLISH, T_ANT, "FRUGAL", ["Thrifty", "Prodigal", "Economical", "Prudent"], 1, "Frugal (thrifty) ↔ prodigal (wasteful)."),
        make(67, SEC_ENGLISH, T_ANT, "LACONIC", ["Terse", "Prolix", "Concise", "Succinct"], 1, "Laconic (brief) ↔ prolix (wordy)."),
        make(68, SEC_ENGLISH, T_ANT, "OSTENTATIOUS", ["Pretentious", "Unassuming", "Flamboyant", "Showy"], 1, "Ostentatious (showy) ↔ unassuming (modest)."),
        make(69, SEC_ENGLISH, T_ANT, "SUPERFLUOUS", ["Redundant", "Indispensable", "Excessive", "Surplus"], 1, "Superfluous (unnecessary) ↔ indispensable (essential)."),
        make(70, SEC_ENGLISH, T_ANT, "VENERATE", ["Revere", "Despise", "Esteem", "Exalt"], 1, "Venerate (deeply respect) ↔ despise (scorn)."),

        # Idioms & OWS (71-80)
        make(71, SEC_ENGLISH, T_ID, "Idiom: 'To sail under false colours' means:",
             ["To travel faster than authorized", "To pretend to be what one is not", "To navigate without a compass", "To surrender without resistance"], 1, "It means pretending to be something one is not (deception)."),
        make(72, SEC_ENGLISH, T_ID, "Idiom: 'By the skin of one's teeth' means:",
             ["With overwhelming confidence", "By a very narrow margin", "Through illegal means", "After lengthy preparation"], 1, "It means barely escaping/succeeding by a narrow margin."),
        make(73, SEC_ENGLISH, T_ID, "Idiom: 'To throw down the gauntlet' means:",
             ["To accept defeat gracefully", "To issue a challenge", "To apologize publicly", "To abandon a post"], 1, "It means to challenge someone."),
        make(74, SEC_ENGLISH, T_ID, "Idiom: 'A Pyrrhic victory' is one that:",
             ["Is achieved effortlessly", "Is won at too great a cost", "Depends solely on luck", "Is later overturned"], 1, "A victory won at such a cost that it is almost a defeat."),
        make(75, SEC_ENGLISH, T_ID, "Idiom: 'To keep one's powder dry' means:",
             ["To stay calm and prepared for action", "To conceal financial losses", "To avoid all risk permanently", "To hoard essential supplies"], 0, "To remain alert and ready for action."),
        make(76, SEC_ENGLISH, T_ID, "Idiom: 'To cut the Gordian knot' means:",
             ["To complicate a simple issue", "To solve a difficult problem decisively", "To break a solemn treaty", "To delay an urgent verdict"], 1, "To solve a complex problem with a bold, decisive stroke."),
        make(77, SEC_ENGLISH, T_ID, "One-word substitution: A person who hates humankind:",
             ["Misogynist", "Misanthrope", "Philanthropist", "Ascetic"], 1, "Misanthrope = hater of humankind."),
        make(78, SEC_ENGLISH, T_ID, "One-word substitution: A formal speech delivered without prior preparation:",
             ["Soliloquy", "Extempore", "Eulogy", "Harangue"], 1, "Extempore = spoken without preparation."),
        make(79, SEC_ENGLISH, T_ID, "One-word substitution: Fear of confined spaces:",
             ["Agoraphobia", "Claustrophobia", "Acrophobia", "Hydrophobia"], 1, "Claustrophobia = fear of enclosed/confined spaces."),
        make(80, SEC_ENGLISH, T_ID, "One-word substitution: A person who speaks many languages fluently:",
             ["Polyglot", "Lexicographer", "Bibliophile", "Orator"], 0, "Polyglot = fluent in many languages."),

        # Cloze (81-85)
        make(81, SEC_ENGLISH, T_CLZ, "Blank (81):", ["emerge", "submerge", "relapse", "dwindle"], 0, "Anomalies 'emerge' (appear) in monitoring feeds.", cloze, "Cloze Test (Q81–Q85)"),
        make(82, SEC_ENGLISH, T_CLZ, "Blank (82):", ["eliminates", "creates", "rectifies", "mitigates"], 1, "Over-reliance on one sensor 'creates' blind spots.", cloze, "Cloze Test (Q81–Q85)"),
        make(83, SEC_ENGLISH, T_CLZ, "Blank (83):", ["fragile", "redundant", "obsolete", "static"], 1, "'Redundant' (backup/layered) architectures stay resilient.", cloze, "Cloze Test (Q81–Q85)"),
        make(84, SEC_ENGLISH, T_CLZ, "Blank (84):", ["between", "among", "against", "beside"], 1, "Used for more than two littoral nations: 'among'.", cloze, "Cloze Test (Q81–Q85)"),
        make(85, SEC_ENGLISH, T_CLZ, "Blank (85):", ["deferred", "ignored", "intercepted", "amplified"], 2, "Maritime threats are 'intercepted' promptly.", cloze, "Cloze Test (Q81–Q85)"),

        # Para Jumbles (86-90)
        make(86, SEC_ENGLISH, T_PJ, "S1: Tidal energy offers a predictable alternative to wind power.\nP: Yet high capital costs restrict wide deployment.\nQ: Unlike wind gusts, lunar-driven tides follow exact astronomical tables.\nR: Consequently, engineers can forecast grid output years ahead.\nS: Corrosion in saline waters further elevates maintenance expenses.",
             ["QRPS", "PQRS", "RQSP", "QSPR"], 0, "Q explains predictability → R states consequence → P introduces cost drawback → S adds corrosion cost."),
        make(87, SEC_ENGLISH, T_PJ, "P: Without international enforcement, piracy flourishes near chokepoints.\nQ: Over 80% of global merchandise moves by sea.\nR: Securing these lanes therefore demands coordinated naval patrols.\nS: Any prolonged disruption ripples swiftly into commodity inflation.",
             ["QSRP", "PQRS", "QSPR", "RPQS"], 0, "Q introduces sea trade → S gives disruption impact → R concludes patrols needed → P warns what happens without enforcement."),
        make(88, SEC_ENGLISH, T_PJ, "P: The observer initially mistook the faint glow for a distant buoy.\nQ: Only when the horizon darkened did its rhythmic sweep become unmistakable.\nR: That precise three-second pulse confirmed it was the headland lighthouse.\nS: Adjusting the chart bearing immediately corrected a five-degree drift.",
             ["PQRS", "QPRS", "RPQS", "PSQR"], 0, "Chronological progression P → Q → R → S."),
        make(89, SEC_ENGLISH, T_PJ, "P: Accurate weather routing saves thousands of litres of bunker fuel per voyage.\nQ: Modern freighters rarely follow the shortest geometric line.\nR: Instead, dispatch algorithms steer around adverse swells and headwinds.\nS: This shift simultaneously trims emissions and hull fatigue.",
             ["QRPS", "PQRS", "QPRS", "RPQS"], 0, "Q states practice → R explains 'instead' → P quantifies fuel saving → S adds emissions/fatigue benefit."),
        make(90, SEC_ENGLISH, T_PJ, "P: Early cartographers left vast stretches of the southern ocean blank.\nQ: Satellite altimetry later mapped abyssal ridges with remarkable precision.\nR: Those contours revealed how underwater topography deflects deep currents.\nS: Such insights now underpin global climate circulation models.",
             ["PQRS", "QPRS", "RPQS", "PSQR"], 0, "Chronological sequence P → Q → R → S."),

        # RC I (91-95)
        make(91, SEC_ENGLISH, T_RC, "According to the passage, why do offshore wind farms complicate coastal radar monitoring?",
             ["They jam satellite communication frequencies.",
              "Their strong radar reflections can obscure small nearby vessels.",
              "They prevent patrol ships from anchoring in territorial waters.",
              "They move unpredictably during heavy storms."], 1, "Dense radar cross-sections clutter screens and mask small low-profile boats.", rc1, "Reading Comprehension I (Q91–Q95)"),
        make(92, SEC_ENGLISH, T_RC, "Which inherent vulnerability of offshore platforms is explicitly contrasted with cargo ships?",
             ["Lower construction cost",
              "Inability to maneuver away from threats",
              "Lack of navigation lights",
              "Dependence on fossil fuel"], 1, "Stationary installations cannot evade extreme weather or hostile interference.", rc1, "Reading Comprehension I (Q91–Q95)"),
        make(93, SEC_ENGLISH, T_RC, "The primary purpose of deploying autonomous surface drones here is to:",
             ["Replace all manned warships permanently",
              "Generate backup electricity during calm winds",
              "Sustain surveillance without excessively straining crewed fleets",
              "Lay new subsea power cables automatically"], 2, "Maintain uninterrupted awareness without overburdening manned patrol fleets.", rc1, "Reading Comprehension I (Q91–Q95)"),
        make(94, SEC_ENGLISH, T_RC, "As used in the passage, the word 'clutter' most nearly means:",
             ["Obstruct or overcrowd with confusing signals",
              "Permanently dismantle",
              "Increase the transmission speed of",
              "Calibrate accurately"], 0, "Overcrowding radar screens with confusing returns.", rc1, "Reading Comprehension I (Q91–Q95)"),
        make(95, SEC_ENGLISH, T_RC, "What central idea best summarizes the passage?",
             ["Offshore wind energy should be halted due to security costs.",
              "Expanding offshore energy assets necessitates layered, tech-driven maritime surveillance.",
              "Cargo vessels face greater risks than fixed installations.",
              "Subsea cables are immune to acoustic detection."], 1, "Direct summary of the passage.", rc1, "Reading Comprehension I (Q91–Q95)"),

        # RC II (96-100)
        make(96, SEC_ENGLISH, T_RC, "Why do hydrologists discourage relying solely on deterministic single-number rainfall predictions?",
             ["Ocean temperatures remain constant throughout the year.",
              "Probabilistic forecasts better support adaptive water and risk management.",
              "Kharif crops do not depend on monsoon onset dates.",
              "Cloudbursts occur only outside the peninsula."], 1, "Pairing probabilistic forecasts with flexible reservoir operation manages uncertainty.", rc2, "Reading Comprehension II (Q96–Q100)"),
        make(97, SEC_ENGLISH, T_RC, "Which two oceanic factors are highlighted as influencing monsoon wind shear?",
             ["Arctic ice melt and Atlantic salinity",
              "Equatorial Indian Ocean and Pacific sea-surface temperatures",
              "Tidal range in the Arabian Sea and river discharge",
              "Subsea volcanoes and coral reef density"], 1, "Explicitly stated in sentence 2.", rc2, "Reading Comprehension II (Q96–Q100)"),
        make(98, SEC_ENGLISH, T_RC, "What consequence follows intense localized cloudbursts according to the text?",
             ["Permanent lowering of the water table",
              "Failure of urban drainage built for past averages",
              "Elimination of intra-seasonal break spells",
              "Improved deep-sea fishing yields"], 1, "They overwhelm urban drainage designed for historical averages.", rc2, "Reading Comprehension II (Q96–Q100)"),
        make(99, SEC_ENGLISH, T_RC, "The tone of the passage is best described as:",
             ["Sarcastic and dismissive", "Analytical and pragmatic", "Alarmist and fatalistic", "Nostalgic and sentimental"], 1, "Objective scientific analysis paired with practical recommendations.", rc2, "Reading Comprehension II (Q96–Q100)"),
        make(100, SEC_ENGLISH, T_RC, "The word 'empirical' as used in the opening sentence means:",
             ["Based on observation or experience", "Derived purely from myth", "Prohibited by law", "Unmeasurable by instruments"], 0, "Empirical = grounded in observation/experience.", rc2, "Reading Comprehension II (Q96–Q100)"),
    ]
