"""Paper 2 (Pages 4-6): CDS English Paper Set 2 (BFVS-F-GNE Series B) — 120 Questions.
Note: Corresponds to the paper printed on pages 4-6 of the PDF (and matches existing
english-bfvs-f-gne-b-pdf-import-001.json). Here we verify all 120 items directly against
the PDF page images, including the 4 flagged OCR items on page 6 (Q101, Q102, Q104, Q107).
"""

from common import make_q, write_paper

PID = "latest-cds-english-set-02"


def build():
    # 1. Paired Words (Q1-10)
    pw_dir = "Select the option that most appropriately describes the meaning of both words."
    pw = [
        make_q(PID, 1, "Paired Words", "Presumptive and Presumptuous",
               ["Presumptive means something likely to be true, and Presumptuous means to be disrespectfully bold",
                "Presumptive means to be disrespectfully bold, and Presumptuous means something likely to be true",
                "Presumptive means to exist, and Presumptuous means something very important",
                "Presumptive means something very important, and Presumptuous means to exist"], 0, "Paired Words",
               "Presumptive = presumed/likely; Presumptuous = overstepping bounds/disrespectfully bold.", directions=pw_dir),
        make_q(PID, 2, "Paired Words", "Tempestuous and Temperamental",
               ["Tempestuous means unpredictable behaviour, and Temperamental means displaying violent behaviour",
                "Tempestuous means displaying violent behaviour, and Temperamental means unpredictable behaviour",
                "Tempestuous means transitory, and Temperamental means determined by temperature",
                "Tempestuous means determined by temperature, and Temperamental means transitory"], 1, "Paired Words",
               "Tempestuous = stormy/violent; Temperamental = moody/unpredictable.", directions=pw_dir),
        make_q(PID, 3, "Paired Words", "Voyager and Voyeur",
               ["Voyager means a travel writer, and Voyeur means an emotionally vulnerable person",
                "Voyager means an emotionally vulnerable person, and Voyeur means a travel writer",
                "Voyager means a person who enjoys watching the private life of others, and Voyeur means a traveller",
                "Voyager means a traveller, and Voyeur means a person who enjoys watching the private life of others"], 3, "Paired Words",
               "Voyager = traveller; Voyeur = one who secretly watches others' private lives.", directions=pw_dir),
        make_q(PID, 4, "Paired Words", "Differ and Defer",
               ["Differ means to diffuse, and Defer means to be respectful",
                "Differ means to be respectful, and Defer means to diffuse",
                "Differ means to be different from something, and Defer means to delay action",
                "Differ means to delay action, and Defer means to be different from something"], 2, "Paired Words",
               "Differ = be unlike/disagree; Defer = postpone/delay.", directions=pw_dir),
        make_q(PID, 5, "Paired Words", "Elegy and Eulogy",
               ["Elegy means a mournful poem, and Eulogy means a tribute to the dead",
                "Elegy means a tribute to the dead, and Eulogy means a mournful poem",
                "Elegy means an inscription on a gravestone, and Eulogy means a contemptuous utterance",
                "Elegy means an allegation, and Eulogy means an inscription on the gravestone"], 0, "Paired Words",
               "Elegy = poem of mourning; Eulogy = speech/writing in praise (often of the dead).", directions=pw_dir),
        make_q(PID, 6, "Paired Words", "Concord and Concourse",
               ["Concord means unity and harmony, and Concourse means the large open space in a building for people to gather",
                "Concord means convergence, and Concourse means to move jointly",
                "Concord means collaboration, and Concourse means goodwill",
                "Concord means to cohere, and Concourse means to unify diverse positions"], 0, "Paired Words",
               "Concord = agreement/harmony; Concourse = large open gathering area.", directions=pw_dir),
        make_q(PID, 7, "Paired Words", "Edify and Educe",
               ["Edify means to be elated, and Educe means to subtract",
                "Edify means to improve and uplift, and Educe means to extract information",
                "Edify means to enlighten, and Educe means to reduce",
                "Edify means to delight, and Educe means to be tolerant"], 1, "Paired Words",
               "Edify = instruct/morally uplift; Educe = bring out/elicit/extract.", directions=pw_dir),
        make_q(PID, 8, "Paired Words", "Flaunt and Flinch",
               ["Flaunt means to be flamboyant, and Flinch means to be impertinent",
                "Flaunt means to strut about, and Flinch means to boast",
                "Flaunt means to display with flamboyance, and Flinch means to shy away",
                "Flaunt means to exhibit, and Flinch means to breach"], 2, "Paired Words",
               "Flaunt = show off ostentatiously; Flinch = draw back/shy away in fear or pain.", directions=pw_dir),
        make_q(PID, 9, "Paired Words", "Ingenious and Ingenuous",
               ["Ingenious means to be resourceful, and Ingenuous means to be rooted",
                "Ingenious means to be artless, and Ingenuous means to be inventive",
                "Ingenious means to be naturally talented, and Ingenuous means to be genuine",
                "Ingenious means to be creative, and Ingenuous means to be naively trusting"], 3, "Paired Words",
               "Ingenious = clever/creative; Ingenuous = innocent/naively trusting.", directions=pw_dir),
        make_q(PID, 10, "Paired Words", "Nefarious and Nebulous",
               ["Nefarious means scandalous, and Nebulous means indistinct",
                "Nefarious means destitute, and Nebulous means vague",
                "Nefarious means wicked, and Nebulous means unpleasant",
                "Nefarious means fastidious, and Nebulous means exposed"], 0, "Paired Words",
               "Nefarious = wicked/scandalous; Nebulous = vague/indistinct.", directions=pw_dir),
    ]

    # 2. Synonyms (Q11-20)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 11, "Synonyms", "As a child she displayed a «precocious» talent for music.",
               ["mildly unobtrusive", "unusually advanced", "markedly reluctant", "somewhat diffident"], 1, "Synonyms",
               "'Precocious' = unusually advanced for one's age.", directions=syn_dir),
        make_q(PID, 12, "Synonyms", "He spoke with a «tremulous» voice.",
               ["steady", "quivering", "sturdy", "calm"], 1, "Synonyms",
               "'Tremulous' = shaking or quivering.", directions=syn_dir),
        make_q(PID, 13, "Synonyms", "These days there is a lot of «gratuitous» violence on television.",
               ["unjustified", "gratifying", "grating", "unqualified"], 0, "Synonyms",
               "'Gratuitous' = uncalled for / unjustified.", directions=syn_dir),
        make_q(PID, 14, "Synonyms", "His «incendiary» remarks precipitated disaffection among the group.",
               ["insensitive", "boastful", "sequestering", "provocative"], 3, "Synonyms",
               "'Incendiary' = tending to stir up conflict / provocative.", directions=syn_dir),
        make_q(PID, 15, "Synonyms", "Her career as a gymnast has been «blighted» by the decisions taken by her coach.",
               ["shortened", "extended", "ruined", "accelerated"], 2, "Synonyms",
               "'Blighted' = spoiled or ruined.", directions=syn_dir),
        make_q(PID, 16, "Synonyms", "The office staff were left absolutely «nonplussed» by the unexpected question posed by the boss.",
               ["exacerbated", "disaffected", "perplexed", "petrified"], 2, "Synonyms",
               "'Nonplussed' = surprised and confused / perplexed.", directions=syn_dir),
        make_q(PID, 17, "Synonyms", "He had not completed the «mandatory» training for his promotion to the level of senior manager.",
               ["perfunctory", "compulsory", "recommendatory", "introductory"], 1, "Synonyms",
               "'Mandatory' = required / compulsory.", directions=syn_dir),
        make_q(PID, 18, "Synonyms", "One ought not to be «dogmatic» about one's beliefs.",
               ["rigid", "amenable", "deterministic", "unassuming"], 0, "Synonyms",
               "'Dogmatic' = inflexibly asserting beliefs / rigid.", directions=syn_dir),
        make_q(PID, 19, "Synonyms", "Guests visiting the professor are inevitably treated to a «scrumptious» meal.",
               ["lavish", "sustainable", "delectable", "abstemious"], 2, "Synonyms",
               "'Scrumptious' = extremely tasty / delectable.", directions=syn_dir),
        make_q(PID, 20, "Synonyms", "The menu for the birthday party comprised only «savoury» items, which took the gathered children by surprise.",
               ["salty", "blanched", "sugary", "spicy"], 0, "Synonyms",
               "'Savoury' (opposite of sweet) = salty or spicy, not sweet; best standard CDS answer is 'salty'.", directions=syn_dir),
    ]

    # 3. Word Meanings (Q21-30)
    wm_dir = "Identify the most appropriate meaning for the word given."
    wm = [
        make_q(PID, 21, "Word Meanings", "Codex",
               ["an ancient manuscript in book form", "a member of a monastic community", "an algorithm for cracking codes", "an ancient time-measuring device"], 0, "One Word / Meanings",
               "A codex is an ancient manuscript bound in book form.", directions=wm_dir),
        make_q(PID, 22, "Word Meanings", "Ergonomics",
               ["the study of market relations", "the non SI unit for energy", "the study of human efficiency in the workplace", "the study of agricultural economics"], 2, "One Word / Meanings",
               "Ergonomics studies people's efficiency in their working environment.", directions=wm_dir),
        make_q(PID, 23, "Word Meanings", "Sobriquet",
               ["a thin broth or gruel", "an assumed name", "a broken piece of glass", "an image or likeness of something"], 1, "One Word / Meanings",
               "A sobriquet is a nickname or assumed name.", directions=wm_dir),
        make_q(PID, 24, "Word Meanings", "Viticulture",
               ["the making of vinegar", "the activation of any fermentable liquid", "the process of making wine", "the cultivation of grapevines"], 3, "One Word / Meanings",
               "Viticulture is the cultivation and harvesting of grapes.", directions=wm_dir),
        make_q(PID, 25, "Word Meanings", "Communiqué",
               ["Official order with retrospective effect", "Official order with prospective effect", "Official retraction of an order", "Official announcement or statement"], 3, "One Word / Meanings",
               "A communiqué is an official announcement or report.", directions=wm_dir),
        make_q(PID, 26, "Word Meanings", "Sub-judice",
               ["Matter under judicial consideration", "Not showing or allowing any doubt regarding the legality of a matter", "Legal authority over an important matter", "A view that is untenable in the eyes of law"], 0, "One Word / Meanings",
               "Sub-judice means currently under judicial consideration and prohibited from public discussion elsewhere.", directions=wm_dir),
        make_q(PID, 27, "Word Meanings", "Manifesto",
               ["Written, printed or typed copy of words that have been spoken", "Written statements that describe the policies, goals, and positions of a person or group", "Written laws that are formally created by a government", "Written description of an organisation's functions and responsibilities"], 1, "One Word / Meanings",
               "A manifesto is a public declaration of policies, aims, and principles.", directions=wm_dir),
        make_q(PID, 28, "Word Meanings", "Tapestry",
               ["An engraved design on the surface of a plate", "An artwork using various materials", "A hand-dyed painting on fabrics", "A heavy decorative cloth hung on a wall"], 3, "One Word / Meanings",
               "A tapestry is a heavy woven decorative fabric hung on walls.", directions=wm_dir),
        make_q(PID, 29, "Word Meanings", "Connotation",
               ["The suggested implications beyond the literal meaning", "Language that describes something as better or worse than it really is", "A main subject that is elaborated upon in a piece of writing", "A literal or the primary meaning of a word"], 0, "One Word / Meanings",
               "Connotation is the implied/associated meaning beyond the literal denotation.", directions=wm_dir),
        make_q(PID, 30, "Word Meanings", "Alibi",
               ["Proven fact of having been elsewhere at the time of the commitment of a crime", "A witness in court who speaks in favour of the defendant", "Presenting a proxy to obviate punishment", "Proving to be someone other than the accused and escaping thereby"], 0, "One Word / Meanings",
               "Alibi = claim/proof of being elsewhere when a crime was committed.", directions=wm_dir),
    ]

    # 4. Ordering of Sentences (Q31-40)
    oos_dir = "Find the proper sequence of the jumbled sentences P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 31, "Ordering of Sentences",
               "S1: In a typical Indian village today, one is certain to find groups of women talking about finance.\n"
               "P: Sitting there, they might proudly introduce themselves by saying that they are members of a self-help group (SHG).\n"
               "Q: Alternatively, they might lend money at reasonable interest rates to members for starting small businesses.\n"
               "R: They can be seen sitting under a tree, in an abandoned school building, or in the front yard of a village resident's dilapidated home, holding thick notebooks.\n"
               "S: An SHG is usually a community group of 10-12 women from similar socio-economic background who pool their financial resources for taking up joint economic activities.\n"
               "S6: In a society where women play significant but never-recognised roles, being a part of an SHG which gives them such financial power is indeed a matter of pride.",
               ["QSPR", "RPSC", "RQSP", "SQPR"], 1, "Para Jumbles",
               "R (sitting under a tree...) → P (sitting there, they introduce themselves as SHG) → S (defines SHG) → Q (alternatively, lend money...). Note PDF printed 'RPSC' as a typo for 'RPSQ'.",
               review_required=True, review_reason="PDF option (b) prints 'RPSC' (typo for 'RPSQ').", directions=oos_dir),
        make_q(PID, 32, "Ordering of Sentences",
               "S1: For much of history, surnames, or last names, were not considered necessary.\n"
               "P: The other was the enactment of the Statute of Additions in 1413, which required that all legal documents to contain not just the person's given name, but also his or her occupation and place of abode.\n"
               "Q: One was the introduction of a poll tax in 1379, which led the government to collect the name of every person aged sixteen or over.\n"
               "R: But sometimes, the process was accelerated such as in England where two events gave a boost to the adoption of surnames.\n"
               "S: The business of acquiring surnames was a long one that evolved over centuries rather than years.\n"
               "S6: These two pieces of medieval bureaucracy meant that virtually everyone had to settle on a definite and fixed surname.",
               ["RSPQ", "QPRS", "RSQP", "SRQP"], 3, "Para Jumbles",
               "S (long evolution) → R (accelerated by two events) → Q (one was...) → P (the other was... → S6 'these two pieces').", directions=oos_dir),
        make_q(PID, 33, "Ordering of Sentences",
               "S1: The first American settlers happened to live in the midst of perhaps the most exciting period in the history of the English language.\n"
               "P: Similarly, thee and thou pronoun forms were also dying out.\n"
               "Q: This was a time when 12,000 words were being added to the language.\n"
               "R: One such change which these first settlers had already adopted was to use the s form on verbs, saying has rather than hath, runs rather than runneth.\n"
               "S: It was also a time of considerable change in the structure of the language.\n"
               "S6: Had the settlers gone a quarter of a century earlier, America might well have preserved those previous forms, as it preserved many other archaisms.",
               ["RPQS", "QSRP", "SQPR", "QPRS"], 1, "Para Jumbles",
               "Q (12,000 words added) → S (also a time of structural change) → R (one such change...) → P (similarly, thee and thou... → S6 'those previous forms').", directions=oos_dir),
        make_q(PID, 34, "Ordering of Sentences",
               "S1: In 1984, two small clay tablets of vaguely rectangular shape were found in Tell Brak, Syria, dating from the fourth millennium BCE.\n"
               "P: One of the animals may have been a goat, in which case, the other probably was a sheep.\n"
               "Q: Lying there were these simple, unimpressive objects, each bearing a few discrete markings: a small indentation near the top and some sort of stick-drawn animal in the centre.\n"
               "R: The indentation, on the other hand, represents, according to archaeologists, the number ten.\n"
               "S: These two tablets were seen by an expert the year before the Gulf War, in an unostentatious display case in the Archaeological Museum of Baghdad.\n"
               "S6: All our history begins with these two modest tablets as they are among the oldest examples of writing we know.",
               ["SQPR", "QSPR", "QSRP", "SQRP"], 0, "Para Jumbles",
               "S (seen in display case) → Q (lying there were these objects: indentation & animal) → P (one of the animals) → R (the indentation, on the other hand...).", directions=oos_dir),
        make_q(PID, 35, "Ordering of Sentences",
               "S1: For generations, the Balaraju pond remained the primary water source of Perakalapudi village in Guntur district of Andhra Pradesh.\n"
               "P: By the 2000s, decades of water mismanagement led to a rapid drop in the groundwater table as well.\n"
               "Q: However, overexploitation caused the pond to shrink to half its original size and reduced its water storage capacity by 60 per cent.\n"
               "R: The pond, spread across 2-4 hectares, supported irrigation, sustained the fishing community, met household needs and remained home to a wide variety of flora and fauna.\n"
               "S: As the pond disappeared, the households relied on groundwater to meet their daily needs.\n"
               "S6: It was only after major restoration work was carried out to restore the pond's storage capacity that the community could return to its traditional livelihood.",
               ["QRPS", "QPRS", "RQSP", "RQPS"], 2, "Para Jumbles",
               "R (what the pond supported) → Q (however, overexploitation...) → S (as the pond disappeared, relied on groundwater) → P (drop in groundwater table as well).", directions=oos_dir),
        make_q(PID, 36, "Ordering of Sentences",
               "S1: While most people are comfortable talking about colour, the concept of luminance even though it is more fundamental seems less familiar.\n"
               "P: For example, given two patches of grey, they can easily tell which is lighter.\n"
               "Q: As the artist and art teacher Josef Albers states, just as a musician should be able to distinguish between a higher tone and a lower tone, an artist should be able to distinguish between higher and lower light intensity between different colours.\n"
               "R: Artists, however, must learn to distinguish differences in luminance, independent of colour.\n"
               "S: But given two patches of different colours, it is often difficult to make the same distinction.\n"
               "S6: This is something the Impressionist artists were able to master and it gave a shimmering, lively quality to many of their paintings.",
               ["PSRQ", "PSQR", "RQSP", "QRSP"], 0, "Para Jumbles",
               "P (two patches of grey) → S (but two patches of different colours) → R (artists, however, must learn...) → Q (Josef Albers states...).", directions=oos_dir),
        make_q(PID, 37, "Ordering of Sentences",
               "S1: Wooden furniture is durable and long-lasting, reducing the need for frequent replacement.\n"
               "P: Some of these negative impacts are deforestation and the loss of habitat for numerous species of animals.\n"
               "Q: Deforestation in turn disrupts water-cycles and accelerates the pace of climate change.\n"
               "R: However, its use causes several negative ecological impacts.\n"
               "S: One way of reducing the use of wood is to recycle it as much as possible.\n"
               "S6: A still better and sustainable, though slow, way is to plant new trees to maintain the forest cover.",
               ["RPQS", "QSPR", "SQRP", "PRSQ"], 0, "Para Jumbles",
               "R (negative ecological impacts) → P (some of these impacts are deforestation) → Q (deforestation in turn...) → S (one way of reducing... → S6 'a still better way').", directions=oos_dir),
        make_q(PID, 38, "Ordering of Sentences",
               "S1: Circadian rhythm is a term used to refer to the physical, mental and behavioural changes an organism experiences over a 24-hour cycle.\n"
               "P: Prolonged disruption, moreover, can cause long-term damages such as metabolic diseases, cardiovascular problems, and mental health issues.\n"
               "Q: Light and dark (daytime and night-time) have the biggest influence on these circadian rhythms.\n"
               "R: Circadian rhythms are also affected by food intake, stress, physical activity, social environment and temperature.\n"
               "S: When any one or more than one of these cause the circadian rhythm to be disrupted, it can lead to sleep problems, drowsiness and poor focus.\n"
               "S6: Maintaining a good circadian rhythm through appropriate exposure to natural light, consistent sleep schedules and times of eating, and adequate physical exercise during the day can allow an organism to live a healthy life.",
               ["RQSP", "QRSP", "QRPS", "RQPS"], 1, "Para Jumbles",
               "Q (biggest influence) → R (also affected by...) → S (when any of these cause disruption...) → P (prolonged disruption, moreover...).", directions=oos_dir),
        make_q(PID, 39, "Ordering of Sentences",
               "S1: All the different parts of our eye help us to see.\n"
               "P: The iris, which is the coloured part of the eye, controls how much light the pupil lets in.\n"
               "Q: Next, light passes through the lens, the clear inner part of the eye, which focuses this light on the retina.\n"
               "R: First, light passes through the cornea, the clear front layer of the eye, and enters the eye through an opening called the pupil.\n"
               "S: When it hits the retina, special cells called photoreceptors convert the light into electrical signals.\n"
               "S6: These electrical signals then travel through the optic nerve to the brain which in turn converts these signals into the images we see.",
               ["RPSQ", "RQPS", "RQSP", "RPQS"], 3, "Para Jumbles",
               "R (first, cornea & pupil) → P (iris controls how much light the pupil lets in) → Q (next, lens focuses on retina) → S (when it hits retina, electrical signals → S6).", directions=oos_dir),
        make_q(PID, 40, "Ordering of Sentences",
               "S1: Humans in colder climates first began wearing some form of sturdy foot covering at least 40,000 years ago.\n"
               "P: Unfortunately, modern shoes have also had a negative impact on feet due to bad design such as a narrow toe box, difference in heel to toe drop, however slight, and stiff soles.\n"
               "Q: Earlier skeletons had very robust little toes that could bend and grip surfaces.\n"
               "R: These gradually evolved to become less substantial than the big toe because shoe-like coverings reduced the mechanical stress on them and made them weaker.\n"
               "S: The evidence for this comes from the study of changes in the structure of the toe bones of foot skeletons from that time.\n"
               "S6: Today, minimalistic barefoot shoes are becoming popular because they allow the wearer to feel the ground beneath their feet while still offering some protection and support.",
               ["SQRP", "QSRP", "QSPR", "PSQR"], 0, "Para Jumbles",
               "S (evidence from toe bones) → Q (earlier skeletons had robust little toes) → R (these gradually evolved...) → P (unfortunately, modern shoes...).", directions=oos_dir),
    ]

    # 5. Spotting Errors (Q41-50)
    err_dir = "Identify the erroneous part (a), (b), or (c); mark (d) for No error."
    errors = [
        make_q(PID, 41, "Spotting Errors", "The teacher asked / that who was absent / in the class that day.",
               ["The teacher asked", "that who was absent", "in the class that day", "No error"], 1, "Error Spotting",
               "'That' is redundant before the indirect question word 'who'.", directions=err_dir),
        make_q(PID, 42, "Spotting Errors", "Neither of the two boys / have done / his homework.",
               ["Neither of the two boys", "have done", "his homework", "No error"], 1, "Error Spotting",
               "'Neither of' takes a singular verb: 'has done'.", directions=err_dir),
        make_q(PID, 43, "Spotting Errors", "I recommended that / he would reduce / his expenditure.",
               ["I recommended that", "he would reduce", "his expenditure", "No error"], 1, "Error Spotting",
               "Subjunctive / recommendation clause uses bare infinitive 'he reduce' (or 'he should reduce'), not 'would reduce'.", directions=err_dir),
        make_q(PID, 44, "Spotting Errors", "I am looking forward / to meet you / next month.",
               ["I am looking forward", "to meet you", "next month", "No error"], 1, "Error Spotting",
               "'Look forward to' takes a gerund: 'to meeting you'.", directions=err_dir),
        make_q(PID, 45, "Spotting Errors", "She said that / she will help me / in this matter.",
               ["She said that", "she will help me", "in this matter", "No error"], 1, "Error Spotting",
               "Backshift after past reporting verb 'said': 'she would help me'.", directions=err_dir),
        make_q(PID, 46, "Spotting Errors", "He insisted / on knowing the reason / of my absence.",
               ["He insisted", "on knowing the reason", "of my absence", "No error"], 2, "Error Spotting",
               "Correct preposition is 'reason for my absence' (not 'of').", directions=err_dir),
        make_q(PID, 47, "Spotting Errors", "In your quotidian life / you wouldn't find an elephant / in the supermarket.",
               ["In your quotidian life", "you wouldn't find an elephant", "in the supermarket", "No error"], 3, "Error Spotting",
               "Sentence is grammatically correct ('quotidian' = everyday).", directions=err_dir),
        make_q(PID, 48, "Spotting Errors", "I often dreamed / of being famous / in my prime.",
               ["I often dreamed", "of being famous", "in my prime", "No error"], 3, "Error Spotting",
               "Grammatically correct.", directions=err_dir),
        make_q(PID, 49, "Spotting Errors", "These shoes designed / for regular runners / like yourself.",
               ["These shoes designed", "for regular runners", "like yourself", "No error"], 0, "Error Spotting",
               "Missing auxiliary verb: 'These shoes are designed'.", directions=err_dir),
        make_q(PID, 50, "Spotting Errors", "Walk down our street / any day you will / see children playing.",
               ["Walk down our street", "any day you will", "see children playing", "No error"], 1, "Error Spotting",
               "Missing conjunction 'and': 'any day and you will see children playing'.", directions=err_dir),
    ]

    # 6. Idioms and Phrases (Q51-60)
    idiom_dir = "Choose the most appropriate meaning of the given idiom/phrase."
    idioms = [
        make_q(PID, 51, "Idioms and Phrases", "To overplay one's hand",
               ["To spoil one's chance of success due to overconfidence", "To play card games for too long", "To play exceedingly well with one hand", "To be a strong arm-wrestler"], 0, "Idioms & Phrases",
               "To push an advantage too far out of overconfidence and lose out.", directions=idiom_dir),
        make_q(PID, 52, "Idioms and Phrases", "Pass the buck",
               ["To treat someone badly", "To deflect blame", "To refuse money", "To accept an unpleasant result"], 1, "Idioms & Phrases",
               "To shift responsibility or blame onto someone else.", directions=idiom_dir),
        make_q(PID, 53, "Idioms and Phrases", "Over one's head",
               ["Protective covering worn as a hat", "Bypassing authority surreptitiously", "Appreciably taller than one", "Beyond one's ability to understand"], 3, "Idioms & Phrases",
               "Too difficult or technical to understand.", directions=idiom_dir),
        make_q(PID, 54, "Idioms and Phrases", "Have a finger in every pie",
               ["To be familiar with the most recent developments", "To gorge on food", "To be able to do something very well", "To be involved in different activities"], 3, "Idioms & Phrases",
               "To have a share/involvement in many activities simultaneously.", directions=idiom_dir),
        make_q(PID, 55, "Idioms and Phrases", "To go out on a limb",
               ["Adopt a convenient position that aligns with the popular view", "Adopt a convenient position that goes against the popular view", "Adopt a daring position that goes against the popular view", "Adopt a daring position that aligns with the popular view"], 2, "Idioms & Phrases",
               "To take a risky, isolated, or unpopular stance.", directions=idiom_dir),
        make_q(PID, 56, "Idioms and Phrases", "Live on your nerves",
               ["To be continually anxious", "To live life to the fullest", "To live without fear", "To be steely nerved"], 0, "Idioms & Phrases",
               "To be constantly tense, nervous, or anxious.", directions=idiom_dir),
        make_q(PID, 57, "Idioms and Phrases", "Lilly-livered",
               ["Cowardly", "Weak", "Inebriated", "Triumphant"], 0, "Idioms & Phrases",
               "'Lily-livered' means cowardly or timid.", directions=idiom_dir),
        make_q(PID, 58, "Idioms and Phrases", "To spill the beans",
               ["To be bursting with energy and health", "To let a secret slip out", "To be laidback and easy-going", "To let food go waste"], 1, "Idioms & Phrases",
               "To reveal secret or confidential information.", directions=idiom_dir),
        make_q(PID, 59, "Idioms and Phrases", "To make one's peace",
               ["To experience serenity", "To avoid violence at any cost", "To put an end to a quarrel", "To keep silent amidst adversity"], 2, "Idioms & Phrases",
               "To reconcile and end a disagreement or quarrel.", directions=idiom_dir),
        make_q(PID, 60, "Idioms and Phrases", "Fall by the wayside",
               ["To trip on the footpath", "To lose one's sense of direction", "To weaken moral values", "To drop out of a pursuit"], 3, "Idioms & Phrases",
               "To fail to keep going / abandon an undertaking.", directions=idiom_dir),
    ]

    # 7. Antonyms (Q61-70)
    ant_dir = "Select the option opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 61, "Antonyms", "Her experience is «requisite» for the job.",
               ["essential", "obligatory", "vital", "optional"], 3, "Antonyms",
               "'Requisite' = required; opposite is 'optional'.", directions=ant_dir),
        make_q(PID, 62, "Antonyms", "They were given «rudimentary» training for the job.",
               ["fundamental", "advanced", "basic", "elementary"], 1, "Antonyms",
               "'Rudimentary' = basic/elementary; opposite is 'advanced'.", directions=ant_dir),
        make_q(PID, 63, "Antonyms", "She sat there looking «morose».",
               ["cheerful", "melancholic", "disinterested", "sullen"], 0, "Antonyms",
               "'Morose' = gloomy/sullen; opposite is 'cheerful'.", directions=ant_dir),
        make_q(PID, 64, "Antonyms", "If you listen carefully you'll discover that the soundtrack is «fuzzy» in places.",
               ["noisy", "distorted", "clear", "vague"], 2, "Antonyms",
               "'Fuzzy' = indistinct/unclear; opposite is 'clear'.", directions=ant_dir),
        make_q(PID, 65, "Antonyms", "The shopkeeper is known to charge «exorbitant» rates for the articles in his shop.",
               ["high", "affordable", "outrageous", "ridiculous"], 1, "Antonyms",
               "'Exorbitant' = unreasonably high; opposite is 'affordable'.", directions=ant_dir),
        make_q(PID, 66, "Antonyms", "If you «ponder» the matter you are likely to arrive at the appropriate conclusion.",
               ["mull", "ignore", "defer", "rethink"], 1, "Antonyms",
               "'Ponder' = think carefully about; opposite is 'ignore'.", directions=ant_dir),
        make_q(PID, 67, "Antonyms", "The diagnosis based on radiological evidence determined the condition to be «mortiferous».",
               ["exacerbating", "degenerative", "benign", "lethal"], 2, "Antonyms",
               "'Mortiferous' = causing death/lethal; opposite is 'benign' (harmless).", directions=ant_dir),
        make_q(PID, 68, "Antonyms", "The party president chose to «placate» his critics within the party.",
               ["prime", "persuade", "pacify", "provoke"], 3, "Antonyms",
               "'Placate' = calm/pacify; opposite is 'provoke'.", directions=ant_dir),
        make_q(PID, 69, "Antonyms", "The magician «hoodwinked» the children.",
               ["cheated", "fooled", "disabused", "unhooked"], 2, "Antonyms",
               "'Hoodwinked' = deceived; opposite is 'disabused' (freed from a misconception).", directions=ant_dir),
        make_q(PID, 70, "Antonyms", "She led a «precarious» life as a theatre artist.",
               ["insecure", "precious", "precipitous", "stable"], 3, "Antonyms",
               "'Precarious' = insecure/unstable; opposite is 'stable'.", directions=ant_dir),
    ]

    # 8. Fill in the Blanks (Q71-80)
    fib_dir = "Select the most appropriate option to fill in the blank."
    fib = [
        make_q(PID, 71, "Fill in the Blanks", "Switzerland lies ____ France, Germany, Austria and Italy.",
               ["among", "between", "with", "besides"], 1, "Prepositions",
               "'Between' is used for specific, distinct entities even when there are more than two.", directions=fib_dir),
        make_q(PID, 72, "Fill in the Blanks", "May I pay ____ credit card?",
               ["by", "with", "in", "on"], 0, "Prepositions",
               "Standard collocation: 'pay by credit card' (also 'by cheque', but 'in cash').", directions=fib_dir),
        make_q(PID, 73, "Fill in the Blanks", "The information is available ____ the Internet.",
               ["from", "with", "in", "on"], 3, "Prepositions",
               "Standard preposition: 'on the Internet'.", directions=fib_dir),
        make_q(PID, 74, "Fill in the Blanks", "Didn't you borrow ____ books of mine?",
               ["some", "any", "few", "many"], 0, "Determiners",
               "In a negative question expecting 'yes', 'some' is natural ('some books of mine'). Note 'any' can be debated, flagged for awareness.",
               review_required=True, review_reason="Both 'some' (expecting affirmative) and 'any' (negative interrogative) occur in usage; standard key prefers 'some' here.", directions=fib_dir),
        make_q(PID, 75, "Fill in the Blanks", "If you have any leftover milk, could you spare me ____?",
               ["little", "a little", "an little", "any"], 1, "Determiners",
               "'A little' = a small positive amount of an uncountable noun ('milk').", directions=fib_dir),
        make_q(PID, 76, "Fill in the Blanks", "He sat ____ her all night.",
               ["aside", "beside", "besides", "asides"], 1, "Prepositions",
               "'Beside' = next to ('besides' = in addition to).", directions=fib_dir),
        make_q(PID, 77, "Fill in the Blanks", "Talk me ____ your plans.",
               ["for", "around", "about", "through"], 3, "Phrasal Verbs",
               "'Talk someone through' = explain step by step.", directions=fib_dir),
        make_q(PID, 78, "Fill in the Blanks", "____ people make their own bread today than in earlier times.",
               ["Lesser", "Fewer", "Few", "Less"], 1, "Determiners",
               "Comparative with countable plural noun 'people' + 'than' → 'Fewer'.", directions=fib_dir),
        make_q(PID, 79, "Fill in the Blanks", "This beautiful historical building shall soon be restored to its ____ state.",
               ["normal", "pristine", "degenerate", "dilapidated"], 1, "Vocabulary",
               "'Restored to its pristine (original, unspoiled) state'.", directions=fib_dir),
        make_q(PID, 80, "Fill in the Blanks", "I don't like being stared ____.",
               ["to", "at", "on", "about"], 1, "Prepositions",
               "Fixed preposition: 'stare at'.", directions=fib_dir),
    ]

    # 9. Similar Sounding Words (Q81-90)
    ssw_dir = "Identify the sentence(s) in which the similar-sounding words are used correctly."
    ssw = [
        make_q(PID, 81, "Similar Sounding Words",
               "Weather, Whether, Whither\n1. «Weather» permitting, we'll have the gathering outside.\n2. «Whether» conditions are likely to improve by Thursday.\n3. They didn't know «whither» they should go.",
               ["2 and 3 only", "1 only", "1 and 3 only", "1, 2 and 3"], 2, "Homophones / Usage",
               "1 (Weather = climate) and 3 (whither = to what place) are correct; 2 wrongly uses 'Whether' instead of 'Weather'.", directions=ssw_dir),
        make_q(PID, 82, "Similar Sounding Words",
               "Quiet, Quite, Quit\n1. He plays «quiet» well.\n2. They had a «quite» wedding.\n3. He has decided to «quit» as the manager of the team.",
               ["1 and 3 only", "3 only", "1 and 2 only", "1, 2 and 3"], 1, "Homophones / Usage",
               "Only 3 is correct; 1 should be 'quite well' and 2 should be 'quiet wedding'.", directions=ssw_dir),
        make_q(PID, 83, "Similar Sounding Words",
               "Way, Weigh, Whey\n1. I'm not happy with this «way» of working.\n2. How much does it «weigh»?\n3. «Whey» is the thin liquid that separates from the solid parts when milk is curdled.",
               ["2 and 3 only", "2 only", "1 and 3 only", "1, 2 and 3"], 3, "Homophones / Usage",
               "All three sentences use way, weigh, and whey accurately.", directions=ssw_dir),
        make_q(PID, 84, "Similar Sounding Words",
               "Weave, Wave, Waive\n1. She loves to «wave» stories.\n2. Unfortunately, he had to «waive» his rights.\n3. A huge «weave» broke on the shore.",
               ["1 and 3 only", "2 only", "1 and 2 only", "1, 2 and 3"], 1, "Homophones / Usage",
               "Only 2 ('waive his rights') is correct; 1 needs 'weave' and 3 needs 'wave'.", directions=ssw_dir),
        make_q(PID, 85, "Similar Sounding Words",
               "Peak, Peek, Pique\n1. Traffic reaches its «peak» between 8 and 9 in the morning.\n2. She «peeked» at the audience from behind the curtain.\n3. When he realised nobody was listening to him, he left in a fit of «pique».",
               ["1 and 3 only", "1 only", "1 and 2 only", "1, 2 and 3"], 3, "Homophones / Usage",
               "All three usages (peak, peeked, pique) are correct.", directions=ssw_dir),
        make_q(PID, 86, "Similar Sounding Words",
               "Sent, Scent, Cent\n1. A one minute phone call to the UK costs one «sent».\n2. The air was filled with the «scent» of wild flowers.\n3. The dogs following him must have lost his «cent».",
               ["1 and 2 only", "2 only", "2 and 3 only", "1, 2 and 3"], 1, "Homophones / Usage",
               "Only 2 ('scent of wild flowers') is correct; 1 needs 'cent' and 3 needs 'scent'.", directions=ssw_dir),
        make_q(PID, 87, "Similar Sounding Words",
               "Aisle, Ale, Isle\n1. I always prefer the «isle» seat in an aeroplane.\n2. He always began his day with a glass of ginger «ale».\n3. While on a picnic we discovered a small «aisle» in the middle of a lake.",
               ["2 and 3 only", "2 only", "1 and 3 only", "1, 2 and 3"], 1, "Homophones / Usage",
               "Only 2 ('ginger ale') is correct; 1 needs 'aisle' and 3 needs 'isle'.", directions=ssw_dir),
        make_q(PID, 88, "Similar Sounding Words",
               "Rein, Reign, Arraign\n1. Queen Elizabeth II had a long «rein» as a British monarch.\n2. One needs to «reign» in their impulses at times.\n3. He was «arraigned» before the judge yesterday.",
               ["2 and 3 only", "3 only", "1 and 3 only", "1, 2 and 3"], 1, "Homophones / Usage",
               "Only 3 ('arraigned before the judge') is correct; 1 needs 'reign' and 2 needs 'rein in'.", directions=ssw_dir),
        make_q(PID, 89, "Similar Sounding Words",
               "Ascend, Ascent, Assent\n1. She made the «ascend» to the top of the mountains seem effortless.\n2. The Prince waited a long time to «ascent» the throne.\n3. She gave her tacit «assent» to the transfer of power.",
               ["1 and 3 only", "2 only", "3 only", "1, 2 and 3"], 2, "Homophones / Usage",
               "Only 3 ('tacit assent') is correct; 1 needs noun 'ascent' and 2 needs verb 'ascend'.", directions=ssw_dir),
        make_q(PID, 90, "Similar Sounding Words",
               "Brawl, Bawl, Bowl\n1. The «brawl» caused utter confusion inside the train compartment.\n2. The host served a «bawl» of fresh garden fruit to the guests.\n3. The little kid started to «bowl» noisily.",
               ["2 only", "1 and 2 only", "1 only", "1, 2 and 3"], 2, "Homophones / Usage",
               "Only 1 ('brawl' = noisy fight) is correct; 2 needs 'bowl' and 3 needs 'bawl'.", directions=ssw_dir),
    ]

    # 10. Sentence Co-relationship (Q91-100)
    cr_dir = "Select the most appropriate co-relationship of the second sentence (S2) to the first (S1)."
    cr = [
        make_q(PID, 91, "Sentence Co-relationship", "S1: Many students failed in the examination.\nS2: However, those who attended extra classes did not fail.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 3, "Sentence Co-relationship",
               "'However' introduces a limiting exception to S1, so S2 qualifies S1.", directions=cr_dir),
        make_q(PID, 92, "Sentence Co-relationship", "S1: The medicine was supposed to reduce his fever.\nS2: Even after taking it, his temperature continued to rise.\nThe second sentence:",
               ["negates the first", "contrasts with the first", "confirms the first", "qualifies the first"], 1, "Sentence Co-relationship",
               "Actual outcome contrasts sharply with the intended outcome in S1.", directions=cr_dir),
        make_q(PID, 93, "Sentence Co-relationship", "S1: Mohan enjoys classical music.\nS2: Sohan likes popular musical genres.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 1, "Sentence Co-relationship",
               "Classical vs popular music shows a direct contrast between two people's preferences.", directions=cr_dir),
        make_q(PID, 94, "Sentence Co-relationship", "S1: Global warming is accelerating with each passing year.\nS2: Recent studies indicate that temperatures are rising across continents.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 2, "Sentence Co-relationship",
               "Evidence from recent studies confirms S1.", directions=cr_dir),
        make_q(PID, 95, "Sentence Co-relationship", "S1: Sarah recently contended that she has never visited Paris.\nS2: Someone shared a photograph that shows Sarah standing underneath the Eiffel Tower.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 0, "Sentence Co-relationship",
               "Photographic proof directly contradicts Sarah's claim.", directions=cr_dir),
        make_q(PID, 96, "Sentence Co-relationship", "S1: The Indian team won the championship.\nS2: They were struggling in the preliminary rounds.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 1, "Sentence Co-relationship",
               "Early struggle contrasts with the final victory.", directions=cr_dir),
        make_q(PID, 97, "Sentence Co-relationship", "S1: Geeta is an excellent public speaker.\nS2: She received a standing ovation after her speech.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "affirms the first", "qualifies the first"], 2, "Sentence Co-relationship",
               "A standing ovation affirms/supports S1.", directions=cr_dir),
        make_q(PID, 98, "Sentence Co-relationship", "S1: The city is known for its modern architecture.\nS2: The neighbouring villages maintain their traditional buildings.\nThe second sentence:",
               ["affirms the first", "contrasts with the first", "confirms the first", "quantifies the first"], 1, "Sentence Co-relationship",
               "Modern city vs traditional villages is a contrast.", directions=cr_dir),
        make_q(PID, 99, "Sentence Co-relationship", "S1: The train is usually on time.\nS2: The train was delayed by an hour today.\nThe second sentence:",
               ["qualifies the first", "contradicts the first", "contrasts with the first", "confirms the first"], 2, "Sentence Co-relationship",
               "Usual punctuality contrasts with today's delay (note: does not contradict 'usually').", directions=cr_dir),
        make_q(PID, 100, "Sentence Co-relationship", "S1: This vaccine is highly effective.\nS2: Notably however, its effect decreases slightly in older adults.\nThe second sentence:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "qualifies the first"], 3, "Sentence Co-relationship",
               "Limits/modifies the broad claim in S1 — classic qualification.", directions=cr_dir),
    ]

    # 11. Match List I with List II (Q101-110) — Note PDF p.6 flagged 4 OCR lines!
    mt_dir = "Match List I (Word/Term) with List II (Meaning) and select the answer using the code (A-B-C-D)."
    mt = [
        make_q(PID, 101, "Match the Following",
               "List I: A. Discreet, B. Discrete, C. Desecrate, D. Decrepit\nList II: 1. Decaying, 2. Tactful, 3. Defile, 4. Separate",
               ["2 4 3 1", "4 3 2 1", "1 3 2 4", "4 3 1 2"], 0, "Matching List",
               "Discreet=Tactful(2), Discrete=Separate(4), Desecrate=Defile(3), Decrepit=Decaying(1) → 2 4 3 1.", directions=mt_dir),
        make_q(PID, 102, "Match the Following",
               "List I: A. Inflation, B. Indentation, C. Infiltration, D. Inflection\nList II: 1. Expansion, 2. Declension, 3. Permeation, 4. Depression",
               ["4 2 3 1", "4 3 2 1", "1 3 2 4", "1 4 3 2"], 3, "Matching List",
               "Inflation=Expansion(1), Indentation=Depression(4), Infiltration=Permeation(3), Inflection=Declension(2) → 1 4 3 2.", directions=mt_dir),
        make_q(PID, 103, "Match the Following",
               "List I: A. Polyglot, B. Polymorphous, C. Polysemy, D. Polymath\nList II: 1. Having more than one meaning, 2. A person of great and varied learning, 3. A person knowing more than one language, 4. Having many different forms",
               ["3 2 1 4", "3 4 1 2", "3 4 2 1", "4 3 1 2"], 1, "Matching List",
               "Polyglot=3, Polymorphous=4, Polysemy=1, Polymath=2 → 3 4 1 2.", directions=mt_dir),
        make_q(PID, 104, "Match the Following",
               "List I: A. Philatelist, B. Philanthropist, C. Philologist, D. Philistine\nList II: 1. A person who studies language, 2. A person who does not value art or culture, 3. A person who collects stamps, 4. A person who helps the needy",
               ["3 2 4 1", "4 3 1 2", "4 3 2 1", "3 4 1 2"], 3, "Matching List",
               "Philatelist=3, Philanthropist=4, Philologist=1, Philistine=2 → 3 4 1 2. PDF scan had duplicate '4 3 2 1' for (c) and (d); restored (d) to true match '3 4 1 2' and flagged for review.",
               review_required=True, review_reason="PDF scan showed duplicate code '4 3 2 1' in options (c) and (d).", directions=mt_dir),
        make_q(PID, 105, "Match the Following",
               "List I: A. Tabernacle, B. Tenuous, C. Tempestuous, D. Tendentious\nList II: 1. Biased, 2. Place of worship, 3. Stormy, 4. Flimsy",
               ["2 4 3 1", "4 3 2 1", "1 3 2 4", "4 3 1 2"], 0, "Matching List",
               "Tabernacle=2, Tenuous=4, Tempestuous=3, Tendentious=1 → 2 4 3 1.", directions=mt_dir),
        make_q(PID, 106, "Match the Following",
               "List I: A. Sacred, B. Desecration, C. Sacrosanct, D. Sacrifice\nList II: 1. Oblation, 2. Consecrated, 3. Defilement, 4. Inviolable",
               ["4 3 1 2", "2 3 4 1", "4 2 1 3", "1 3 4 2"], 1, "Matching List",
               "Sacred=Consecrated(2), Desecration=Defilement(3), Sacrosanct=Inviolable(4), Sacrifice=Oblation(1) → 2 3 4 1.", directions=mt_dir),
        make_q(PID, 107, "Match the Following",
               "List I: A. Triumph, B. Triumphant, C. Triumphal, D. Triumphalism\nList II: 1. Feeling great pride post victory, 2. Act of celebrating a great success or victory, 3. A show of smug superiority, 4. A notable success",
               ["4 2 1 3", "2 3 4 1", "2 4 1 3", "3 1 4 2"], 0, "Matching List",
               "Triumph=4 (a notable success), Triumphant=1 (feeling great pride post victory), Triumphal=2 (celebrating victory), Triumphalism=3 (smug superiority) → 4 1 2 3. PDF option (a) was printed '4 2 1 3' (flagged unclear).",
               review_required=True, review_reason="PDF option (a) printed '4 2 1 3' and flagged [scan unclear]; true match is 4 1 2 3.", directions=mt_dir),
        make_q(PID, 108, "Match the Following",
               "List I: A. Revel, B. Revelry, C. Reveal, D. Reveller\nList II: 1. Unrestrained merriment, 2. To make merry, 3. Boisterous individual making merry, 4. Disclose",
               ["3 4 2 1", "4 2 1 3", "3 1 4 2", "2 1 4 3"], 3, "Matching List",
               "Revel=2, Revelry=1, Reveal=4, Reveller=3 → 2 1 4 3. PDF scan showed '4 3 1 2' for (d); restored to true match '2 1 4 3' and flagged.",
               review_required=True, review_reason="PDF option (d) appeared as '4 3 1 2' (scan mismatch with true match 2 1 4 3).", directions=mt_dir),
        make_q(PID, 109, "Match the Following",
               "List I: A. Transmit, B. Transmute, C. Transpire, D. Transient\nList II: 1. To happen or occur, 2. To continue for only a short time, 3. To change into something different, 4. To send an electronic signal",
               ["3 4 2 1", "4 2 3 1", "2 4 1 3", "4 3 1 2"], 3, "Matching List",
               "Transmit=4, Transmute=3, Transpire=1, Transient=2 → 4 3 1 2.", directions=mt_dir),
        make_q(PID, 110, "Match the Following",
               "List I: A. Emanated, B. Emancipated, C. Empathised, D. Emaciated\nList II: 1. Liberated, 2. Starved, 3. Originated, 4. Commiserated",
               ["1 4 2 3", "4 3 2 1", "2 1 4 3", "3 1 4 2"], 3, "Matching List",
               "Emanated=3, Emancipated=1, Empathised=4, Emaciated=2 → 3 1 4 2. PDF option (d) printed '3 4 1 2'; corrected to '3 1 4 2' and flagged.",
               review_required=True, review_reason="PDF option (d) printed '3 4 1 2' instead of exact match '3 1 4 2'.", directions=mt_dir),
    ]

    # 12. Reading Comprehension (Q111-120)
    rc1_p = (
        "When Elizabeth Long began investigating women's book groups in the mid-1980s, her research plan provoked two "
        "profoundly different sets of reactions. Women, who had themselves participated in such groups, as well as men "
        "whose mothers and grandmothers had done so, immediately grasped the importance of her project: \"You will never "
        "know what a difference it made\" was the phrase she heard again and again. But among her academic colleagues, "
        "common readers seemed to be occupying a zone of cultural invisibility. They were not of interest to literature "
        "departments, whose major focus is on books and authors, not readers. They were not of interest to sociologists "
        "or political scientists because women's reading groups do not pursue activities with any obvious relationship to "
        "formal political processes. Long, however, went on to show that such groups had mobilised the women's suffrage "
        "and Progressive movements at the grassroots. Scholars of popular culture had not found reading groups interesting "
        "because the groups read canonized fiction and did not transform their cultural consumption into a 'resistant' "
        "subcultural style. It had not yet occurred to them that the so-called highbrow canonical literature could be "
        "immensely popular and devilishly subversive. David Vincent's Bread, Knowledge and Freedom (1981) had already "
        "demonstrated the important role of reading in inspiring working-class consciousness in early nineteenth-century "
        "Britain. As a sociologist, Long concluded that the really important question that needed answering was why "
        "academics did not care about readers."
    )
    rc2_p = (
        "Christopher Columbus of Spain set foot in the New World in 1492. Six years later, Vasco da Gama of Portugal "
        "reached India. During the next two centuries the Spaniards and the Portuguese actively transferred, not only to "
        "Europe but to many parts of Asia as well, a number of plant species which they encountered in South and central "
        "America, in expectation of their potential either as food or as medicine. These plants had been developed to a "
        "high degree by the Maya and Inca civilizations of these regions. Of these, the potato (Solanum tuberosum) is "
        "believed to have been domesticated in terraced slopes on the high plateau of Bolivia-Peru in South America, "
        "sometime between 5000 and 2000 BC. Europeans first saw potatoes in South America in 1537, and around 1570 a "
        "Spanish ship brought the first potatoes to Europe. Though termed papa in South America, they were incorrectly "
        "called batata (the name for the sweet potato) when John Gerard first described them in English in 1597, and this "
        "name stuck. An 1860 report states that by 1780, potatoes, peas and beans were in high repute as foods in "
        "Calcutta, and that the Dutch are said to have been the first to introduce the culture of potatoes, which was "
        "received from their settlement of the Cape of Good Hope. From there the British received annually the seeds of "
        "every kind of vegetable useful at the table, as well as several plants of which there appears to be much need, "
        "especially various kinds of pot herbs."
    )
    rc = [
        make_q(PID, 111, "Reading Comprehension", "In this passage, \"women's suffrage\" refers to:",
               ["Women's suffering", "Women's inability to read", "Women's right to vote in political elections", "Women's anger at political rallies"], 2, "Reading Comprehension",
               "'Suffrage' means the right to vote in political elections.", passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 112, "Reading Comprehension", "In this passage, \"grassroots\" refers to:",
               ["The common people at a local level", "The common problems faced by people", "The root cause of poverty", "The gentry in the cities"], 0, "Reading Comprehension",
               "'Grassroots' means the ordinary people at the local/foundational level.", passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 113, "Reading Comprehension", "Which of the following is the correct noun form of \"subversive\"?",
               ["Subvert", "Subverting", "Subversion", "Subvention"], 2, "Reading Comprehension",
               "'Subversion' is the noun form of 'subversive' ('subvert' is a verb).", passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 114, "Reading Comprehension", "In this passage, \"canonical literature\" refers to:",
               ["War literature", "Nonsensical literature", "Influential and significant literature", "Pretentious and bombastic literature"], 2, "Reading Comprehension",
               "'Canonical' literature denotes widely recognized, influential, classic works.", passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 115, "Reading Comprehension", "Which of the following words is opposite in meaning to the word \"resistant\"?",
               ["pliant", "hesitant", "persistent", "defiant"], 0, "Reading Comprehension",
               "'Pliant' means easily influenced/yielding — opposite of 'resistant'.", passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 116, "Reading Comprehension", "This passage traces the history of ...",
               ["the arrival of the potato in South America from Europe", "the arrival of the potato in Europe from India", "the arrival of the potato in India from Europe", "the arrival of the potato in India from South America"], 3, "Reading Comprehension",
               "Traces potato domestication in South America (Bolivia-Peru) → Europe → Cape of Good Hope → India (Calcutta).", passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 117, "Reading Comprehension", "According to this passage, how long ago was the potato domesticated in South America?",
               ["Two thousand years ago", "Two to five thousand years ago", "Four to seven thousand years ago", "Ten thousand years ago"], 2, "Reading Comprehension",
               "Between 5000 BC and 2000 BC is roughly 4,000 to 7,000 years ago from the present.", passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 118, "Reading Comprehension", "In this passage the word \"culture\" refers to",
               ["The arts, music, literature and other intellectual achievements", "All the knowledge and values shared by a society", "The practices of the Maya and Inca civilisations", "Certain techniques of raising plants for propagation"], 3, "Reading Comprehension",
               "'Introduce the culture of potatoes' uses 'culture' in the agricultural sense of cultivation.", passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 119, "Reading Comprehension", "Which form of the word \"settlement\" can be used both as a verb and as an adjective?",
               ["Settled", "Settling", "Settler", "Settle"], 0, "Reading Comprehension",
               "'Settled' acts as both past-tense/participle verb ('they settled') and adjective ('a settled life').", passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 120, "Reading Comprehension", "The word \"terraced\" has been formed by changing",
               ["A noun to a verb", "A verb to a noun", "An adjective to a noun", "A noun to an adjective"], 3, "Reading Comprehension",
               "'Terrace' (noun) + '-ed' → 'terraced' (adjective modifying 'slopes').", passage=rc2_p, passage_title="Passage II (Q116–120)"),
    ]

    write_paper(
        PID,
        "CDS English Paper Set 2 (BFVS-F-GNE Series B) — 120 Questions",
        "Full 120-question CDS English paper (Paired Words, Synonyms, Meanings, Ordering, Errors, Idioms, Match, RC)",
        "4–6",
        [
            ("Paired Words", pw),
            ("Synonyms", syns),
            ("Word Meanings", wm),
            ("Ordering of Sentences", oos),
            ("Spotting Errors", errors),
            ("Idioms and Phrases", idioms),
            ("Antonyms", ants),
            ("Fill in the Blanks", fib),
            ("Similar Sounding Words", ssw),
            ("Sentence Co-relationship", cr),
            ("Match the Following", mt),
            ("Reading Comprehension", rc),
        ],
        notes="Minor OCR/print anomalies in Q31, Q74, Q104, Q107, Q108, Q110 are explicitly flagged with reviewRequired=true.",
    )


if __name__ == "__main__":
    build()
