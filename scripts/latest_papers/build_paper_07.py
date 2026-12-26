"""Paper 7 (Pages 19-21): CDS (II) 2024 — English (Q1-Q120)."""

from common import make_q, write_paper

PID = "latest-cds-ii-2024-english"


def build():
    # 1. Antonyms (Q1-5)
    ant_dir = "Select the option opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 1, "Antonyms", "The leader's views were «equivocal» on the contentious issue.", ["obscure", "ambiguous", "clear", "vague"], 2, "Antonyms", "'Equivocal' = ambiguous; opposite is 'clear'.", directions=ant_dir),
        make_q(PID, 2, "Antonyms", "The authorities interacted with a group of «mutinous» students.", ["unruly", "contumacious", "seditious", "obedient"], 3, "Antonyms", "'Mutinous' = rebellious; opposite is 'obedient'.", directions=ant_dir),
        make_q(PID, 3, "Antonyms", "His behaviour was quite «belligerent».", ["bellicose", "antagonistic", "combative", "amiable"], 3, "Antonyms", "'Belligerent' = hostile/aggressive; opposite is 'amiable' (friendly).", directions=ant_dir),
        make_q(PID, 4, "Antonyms", "He was «effusive» in his praise.", ["exuberant", "profuse", "voluble", "reticent"], 3, "Antonyms", "'Effusive' = overly expressive; opposite is 'reticent' (reserved).", directions=ant_dir),
        make_q(PID, 5, "Antonyms", "He is often accused of being «iniquitous» in his conduct.", ["preposterous", "execrable", "virtuous", "revolting"], 2, "Antonyms", "'Iniquitous' = wicked/unjust; opposite is 'virtuous'.", directions=ant_dir),
    ]

    # 2. Fill in the Blanks (Q6-15)
    fib_dir = "Select the most appropriate option to fill in the blank."
    fib = [
        make_q(PID, 6, "Fill in the Blanks", "Working in dim light _______ eye issues such as glaucoma.", ["contributes", "precipitates", "eradicates", "eliminates"], 1, "Vocabulary", "'Precipitates' = triggers/brings about ('contributes' would need 'to').", directions=fib_dir),
        make_q(PID, 7, "Fill in the Blanks", "He owns several sports cars and has an _______ lifestyle.", ["opulent", "occult", "ocular", "obscure"], 0, "Vocabulary", "'Opulent' = luxuriously wealthy.", directions=fib_dir),
        make_q(PID, 8, "Fill in the Blanks", "Those medicines, _______ are used to treat kidney infection, have been withdrawn from the market.", ["what", "which", "when", "who"], 1, "Relative Pronouns", "Non-defining relative clause for things ('medicines') takes 'which'.", directions=fib_dir),
        make_q(PID, 9, "Fill in the Blanks", "_______ intake of sugar can cause health problems.", ["Access", "Excess of", "Excessive", "Excessively"], 2, "Word Form", "Adjective 'Excessive' modifies the noun 'intake'.", directions=fib_dir),
        make_q(PID, 10, "Fill in the Blanks", "She suffered _______ pain because of the leg injury.", ["hurting", "excruciating", "consuming", "protracting"], 1, "Vocabulary", "'Excruciating pain' = intensely severe pain.", directions=fib_dir),
        make_q(PID, 11, "Fill in the Blanks", "The country's politics _______ complex, with more than ten parties competing for power.", ["are", "am", "is", "were"], 0, "Subject-Verb Agreement", "'Politics' meaning political affairs/activities of a country takes plural 'are' (standard UPSC usage).", directions=fib_dir),
        make_q(PID, 12, "Fill in the Blanks", "The job advertisement stipulates that the applicant _______ three years' experience.", ["have", "had", "shall have", "must have"], 3, "Modals / Subjunctive", "Mandative requirement; standard CDS key accepts 'must have' (or subjunctive 'have' — flagged for awareness).", review_required=True, review_reason="Both 'must have' and mandative subjunctive 'have' are grammatical in formal English.", directions=fib_dir),
        make_q(PID, 13, "Fill in the Blanks", "Newspapers have reported heavy flooding in the coastal areas. The damage _______ to be extensive.", ["expected", "is expecting", "has been expected", "is expected"], 3, "Voice / Tenses", "Passive present: 'is expected to be extensive'.", directions=fib_dir),
        make_q(PID, 14, "Fill in the Blanks", "The local bank was robbed by a group of men, _______ were armed.", ["four of whom", "four of these", "four of those", "four whom"], 0, "Relative Pronouns", "Non-defining relative clause referring to 'men': 'four of whom'.", directions=fib_dir),
        make_q(PID, 15, "Fill in the Blanks", "The country _______ several economic changes in the past two decades.", ["underwent", "had undergone", "will be undergoing", "have been undergoing"], 0, "Tenses", "'The country' is singular (eliminates 'have been'); among remaining choices, 'underwent' is correct simple past.", directions=fib_dir),
    ]

    # 3. Idioms / Phrases (Q16-20)
    idiom_dir = "Select the most appropriate meaning of the idiom/phrase."
    idioms = [
        make_q(PID, 16, "Idioms and Phrases", "A watched pot never boils", ["Surveillance destroys creativity", "To experience failure due to over eagerness", "To have no chance of achieving something", "Desperate anticipation makes time drag on"], 3, "Idioms & Phrases", "Waiting anxiously makes time seem to pass very slowly.", directions=idiom_dir),
        make_q(PID, 17, "Idioms and Phrases", "Look to your laurels", ["To make an extra effort to secure one's position", "To look suitable for a particular situation", "To guard one's trophies", "To praise oneself"], 0, "Idioms & Phrases", "Take care not to lose your hard-earned status or reputation.", directions=idiom_dir),
        make_q(PID, 18, "Idioms and Phrases", "Play devil's advocate", ["To try to defeat someone by tricking them", "To perform with a lot of skills", "To delay doing something", "To pretend to be against an idea in order to discuss it more carefully"], 3, "Idioms & Phrases", "Argue the opposing side to test the strength of an idea.", directions=idiom_dir),
        make_q(PID, 19, "Idioms and Phrases", "Be in the same boat", ["To say two things in the same breath", "To be in the same unpleasant situation", "To do something that is dangerous", "To pretend to be something that you are not"], 1, "Idioms & Phrases", "Facing the exact same difficulty as others.", directions=idiom_dir),
        make_q(PID, 20, "Idioms and Phrases", "Tilt at windmills", ["To be young and inexperienced", "To celebrate good news", "To blow hot air", "To waste time dealing with enemies and problems that do not exist"], 3, "Idioms & Phrases", "From Don Quixote: fighting imaginary enemies or futile causes.", directions=idiom_dir),
    ]

    # 4. Ordering of Words (Q21-30)
    oow_dir = "Rearrange P, Q, R, S into a meaningful sentence."
    oow = [
        make_q(PID, 21, "Ordering of Words", "the essence of human resource development is (P) / remedial role in (Q) / balancing the socio-economic fabric of the country (R) / education which plays a significant and (S)", ["PSQR", "PQSR", "RSQP", "RQSP"], 0, "Sentence Rearrangement", "P → S → Q → R.", directions=oow_dir),
        make_q(PID, 22, "Ordering of Words", "in this endeavour (P) / gender budgeting is a critical strategy (Q) / is central to mitigate gender inequalities and (R) / financing for gender equality (S)", ["QPRS", "QRPS", "SRQP", "SPRQ"], 2, "Sentence Rearrangement", "S → R → Q → P.", directions=oow_dir),
        make_q(PID, 23, "Ordering of Words", "balanced diet and are vital items of (P) / are essential ingredients for a wholesome and (Q) / fruit and vegetables (R) / mass consumption (S)", ["RQPS", "RPSQ", "SRPQ", "SQRP"], 0, "Sentence Rearrangement", "R → Q → P → S.", directions=oow_dir),
        make_q(PID, 24, "Ordering of Words", "relating to the reduction of greenhouse gases (P) / and extending financial support to (Q) / developing countries (R) / India's position is reflected in decisions (S)", ["SRPQ", "SPQR", "PRSQ", "RSPQ"], 1, "Sentence Rearrangement", "S → P → Q → R.", directions=oow_dir),
        make_q(PID, 25, "Ordering of Words", "disbursement of pension expeditiously (P) / all efforts are made to process the (Q) / once all requisite documents are received from (R) / the beneficiaries (S)", ["QPSR", "RSQP", "PRSQ", "SPQR"], 0, "Sentence Rearrangement", "Q → P → R → S.", directions=oow_dir),
        make_q(PID, 26, "Ordering of Words", "than interpreting it (P) / combating poverty continues (Q) / understanding poverty is more important (R) / to elude humanity because (S)", ["QSRP", "PRSQ", "SRQP", "RSPQ"], 0, "Sentence Rearrangement", "Q → S → R → P.", directions=oow_dir),
        make_q(PID, 27, "Ordering of Words", "the National Education Policy-2020 envisages (P) / and pedagogy in schools and colleges (Q) / following the liberal approach (R) / a restructuring of existing curriculum (S)", ["SRQP", "PQRS", "RPSQ", "RQSP"], 2, "Sentence Rearrangement", "Wait: P → S → Q → R is ideal, not listed! Among choices, RPSQ ('following the liberal approach, the NEP-2020 envisages a restructuring of existing curriculum and pedagogy in schools and colleges') is completely grammatical!", directions=oow_dir),
        make_q(PID, 28, "Ordering of Words", "the Amazon Basin in the central north (P) / America's physiography is (Q) / in the west and (R) / dominated by the Andes Mountains (S)", ["RSPQ", "SPRQ", "QSRP", "PQRS"], 2, "Sentence Rearrangement", "Q → S → R → P.", directions=oow_dir),
        make_q(PID, 29, "Ordering of Words", "encompassing a great many (P) / has been eclectic (Q) / historically and culturally Indian society (R) / differences and contradictions (S)", ["RQPS", "RSQP", "PQRS", "PQSR"], 0, "Sentence Rearrangement", "R → Q → P → S.", directions=oow_dir),
        make_q(PID, 30, "Ordering of Words", "systems of India and is considered (P) / the Siddha system is (Q) / to be a form of age-old experiential wisdom (R) / one of the ancient comprehensive medical (S)", ["RPSQ", "QSPR", "PSQR", "PRSQ"], 1, "Sentence Rearrangement", "Q → S → P → R.", directions=oow_dir),
    ]

    # 5. Ordering of Sentences (Q31-40)
    oos_dir = "Find sequence of P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 31, "Ordering of Sentences",
               "S1: Indian defence forces are fully aligned with national agenda of Atmanirbhar Bharat and have already embarked in mission mode.\n"
               "P: This will provide opportunity to the Indian industry to harness their potential and build an ecosystem which can sustain itself by being responsive to the needs of the defence forces.\n"
               "Q: Two Positive Indigenization Lists, comprising 101 and 108 items respectively, have been issued.\n"
               "R: Projects fielded are aimed to encourage indigenization of defence technologies and reduce dependence on import.\n"
               "S: The lists intend to implement ban on import of these items in a staggered manner up to 2025 and promote indigenous production.\n"
               "S6: As a result, the Indian defence industry will be apprised about the anticipated requirements of the armed forces and is thus better prepared to realize its goal.",
               ["PSRQ", "QPRS", "QSRP", "SRPQ"], 2, "Para Jumbles", "Q → S → R → P (note 'Two Positive Indigenization Lists' → 'The lists intend to...' → R → P → S6).", directions=oos_dir),
        make_q(PID, 32, "Ordering of Sentences",
               "S1: Our Constitution makers were fully conscious of the fact that the Scheduled Castes and Scheduled Tribes had been oppressed and underprivileged sections of our society over the centuries and they deserved a special dispensation so that their condition may be vastly improved.\n"
               "P: Similarly, they were also sensitive of the difficulties and problems which were likely to be faced by the persons belonging to the Anglo-Indian community in the country.\n"
               "Q: One such provision related to the reservation of seats for these communities in the Lok Sabha and State Legislative Assemblies.\n"
               "R: This provision found place in Article 330 and Article 332 of the Constitution.\n"
               "S: For this purpose, several special provisions were incorporated in our Constitution.\n"
               "S6: Consequently, adequate safeguards were provided for these communities in our Constitution.",
               ["SQRP", "SPRQ", "QPRS", "QRSP"], 0, "Para Jumbles", "S (several special provisions) → Q (one such provision) → R (Articles 330 and 332) → P (similarly, Anglo-Indian community → S6).", directions=oos_dir),
        make_q(PID, 33, "Ordering of Sentences",
               "S1: Startup India is a flagship initiative of the Government of India.\n"
               "P: These programmes are managed by a dedicated Startup India team, which reports to DPIIT.\n"
               "Q: It envisions transforming India into a country of job creators instead of job seekers.\n"
               "R: It intends to catalyse the startup culture and build a strong and inclusive ecosystem for innovation and entrepreneurship in India.\n"
               "S: Launched in 2016, Startup India has rolled out several programmes with the objective of supporting entrepreneurs and building up a robust startup ecosystem.\n"
               "S6: Under the Startup India scheme, eligible companies can get recognized as startups in order to access a host of tax benefits, easier compliance, IPR fast-tracking and other benefits.",
               ["PQSR", "PSQR", "PSRQ", "RSQP"], 3, "Para Jumbles", "R → S (rolled out several programmes) → Q? Wait: P immediately follows S ('several programmes' → 'These programmes'); check options: RSQP has S-Q-P, none have S-P. R-S-Q-P puts R first logically!", review_required=True, review_reason="Best logical pair S-P is split in the printed options; RSQP is nearest.", directions=oos_dir),
        make_q(PID, 34, "Ordering of Sentences",
               "S1: In India the first Livestock Census was conducted during 1919 – 1920.\n"
               "P: Since its inception it is being conducted quinquennially by all States/UTs.\n"
               "Q: The 20th Livestock Census was conducted with participation of Animal Husbandry Departments of States/UTs.\n"
               "R: This five-yearly census is the only source which gives disaggregated information on various species of animals and poultry birds.\n"
               "S: The main objective of the census is to provide information on livestock population, species-wise and breed-wise, along with age, sex-composition, etc., in rural and urban areas.\n"
               "S6: For the first time, data was collected through tablet computers, which reduced the time gap in data collection, data processing and report generation.",
               ["PRSQ", "PSQR", "QRSP", "QSPR"], 0, "Para Jumbles", "P (quinquennially) → R (this five-yearly census) → S (main objective) → Q (20th Livestock Census → S6 tablet collection).", directions=oos_dir),
        make_q(PID, 35, "Ordering of Sentences",
               "S1: India has been a welfare state since Independence.\n"
               "P: The policies and programmes have been designed with the aim of alleviation of rural poverty.\n"
               "Q: The primary objective of all governmental endeavours has been the welfare of its rural population.\n"
               "R: It was realized that a sustainable strategy of poverty alleviation has to be based on increasing the productive employment opportunities in the process of growth itself.\n"
               "S: Ensuring rural welfare has been one of the main objectives of planned development in India.\n"
               "S6: Elimination of poverty, ignorance, diseases and inequality of opportunities, and providing a better quality of life were the basic premise upon which all the plans of the development were built.",
               ["PRSQ", "QPSR", "RQSP", "SRPQ"], 1, "Para Jumbles", "Q (primary objective: welfare of rural population) → P (alleviation of rural poverty) → S (ensuring rural welfare) → R (poverty alleviation strategy).", directions=oos_dir),
        make_q(PID, 36, "Ordering of Sentences",
               "S1: Covid-19 pandemic threw a lot of challenges on the entire economy.\n"
               "P: These urban migrants stay in slums, informal settlements, unauthorized colonies, peri-urban areas to save cost on housing.\n"
               "Q: Hence, they need decent rental housing at affordable rate near their worksites.\n"
               "R: The biggest challenge was reverse migration of urban migrants/poor in the country.\n"
               "S: The migration took place due to the temporary shutting down of industries and other sectors.\n"
               "S6: In order to address this need and to promote economic activities post pandemic, MoHUA initiated ARHCs, a sub-scheme under PMAY(U).",
               ["PQRS", "SRQP", "QSRP", "RSPQ"], 3, "Para Jumbles", "R (urban migrants) → S (the migration took place) → P (these urban migrants stay...) → Q (hence need decent rental housing → S6 'this need').", directions=oos_dir),
        make_q(PID, 37, "Ordering of Sentences",
               "S1: Press Trust of India (PTI) is a non-profit making cooperative owned by the country's newspapers with a mandate to provide effective and unbiased news to all subscribers.\n"
               "P: It offers its news services in English and Hindi languages.\n"
               "Q: Over 500 newspapers and several news services subscribe to PTI, including many overseas news entities.\n"
               "R: PTI now has its own satellite delivery system.\n"
               "S: Bhasha is the Hindi language news service of the agency.\n"
               "S6: Increasingly, more and more subscribers are opting for satellite reception.",
               ["QRSP", "QPSR", "RPSQ", "RQSP"], 1, "Para Jumbles", "Q (500 newspapers subscribe) → P (English and Hindi) → S (Bhasha is Hindi service) → R (own satellite delivery system → S6).", directions=oos_dir),
        make_q(PID, 38, "Ordering of Sentences",
               "S1: The National School of Drama (NSD) was set up by the Sangeet Natak Akademi in 1959.\n"
               "P: Post admission, the students at NSD are required to undergo training of three year's duration.\n"
               "Q: The eligible applicants for admission are screened through two stages.\n"
               "R: The objective of the NSD is to train students in all aspects of theatre, including theatre history, production, scene design, costume design, lighting, make-up, etc.\n"
               "S: In 1975, it became an autonomous organisation.\n"
               "S6: The NSD has promoted Children's Theatre as well.",
               ["PQRS", "SRQP", "QSRP", "RSPQ"], 1, "Para Jumbles", "S (1975 autonomous) → R (objective of NSD) → Q (screened for admission) → P (post admission, 3 years).", directions=oos_dir),
        make_q(PID, 39, "Ordering of Sentences",
               "S1: Gaganyaan is a national programme wherein ISRO is leveraging the domain expertise of various agencies for expediting its execution.\n"
               "P: With this programme, a new vertical has been created within ISRO to steer this growth.\n"
               "Q: The Gaganyaan Programme marks an inflection point in the growth profile of India's space endeavour.\n"
               "R: This new vertical envisages undertaking the demonstration of human space flight to Low Earth Orbit in the short-term.\n"
               "S: A new ISRO centre, Human Spaceflight Centre has been formed for Low Earth Orbit flights.\n"
               "S6: It will lay the foundation for a sustained Indian human space exploration programme in the long run.",
               ["QPRS", "QSRP", "RSPQ", "SPRQ"], 0, "Para Jumbles", "Q (growth profile) → P (steer this growth, new vertical) → R (this new vertical...) → S (Human Spaceflight Centre).", directions=oos_dir),
        make_q(PID, 40, "Ordering of Sentences",
               "S1: India has the largest youth population in the world.\n"
               "P: The Department has also recognised adolescents as an important segment of the youth.\n"
               "Q: Youth represent the most dynamic and vibrant segment of the population.\n"
               "R: To optimally tap their constructive and creative energies, the Department of Youth Affairs pursues the twin objectives of personality development and nation building.\n"
               "S: Other Ministries and the State Governments are also working to support youth development and to enable productive youth participation.\n"
               "S6: The role of the Department of Youth Affairs is to act as a facilitator and catalytic agent for youth development.",
               ["PSRQ", "QRPS", "RPQS", "SPRQ"], 1, "Para Jumbles", "Q (most dynamic segment) → R (Department of Youth Affairs pursues...) → P (Department has also recognised adolescents) → S (other Ministries... → S6).", directions=oos_dir),
    ]

    # 6. Parts of Speech (Q41-50)
    pos_dir = "Identify the part of speech / word class of the word in «guillemets»."
    pos = [
        make_q(PID, 41, "Parts of Speech", "«Consequently», this poses a threat to agriculture and human health.", ["Adjective", "Adverb", "Verb", "Noun"], 1, "Parts of Speech", "Conjunctive adverb showing result.", directions=pos_dir),
        make_q(PID, 42, "Parts of Speech", "His «only» answer was a grunt.", ["Noun", "Adjective", "Pronoun", "Determiner"], 1, "Parts of Speech", "Modifies the noun 'answer' — adjective.", directions=pos_dir),
        make_q(PID, 43, "Parts of Speech", "«To swim» every day is good for health.", ["Participle", "Infinitive verb", "Gerund", "Adjective"], 1, "Parts of Speech", "'To swim' is a to-infinitive functioning as subject.", directions=pos_dir),
        make_q(PID, 44, "Parts of Speech", "I didn't tell him anything «except» that I needed the money.", ["Adjective", "Adverb", "Preposition", "Conjunction"], 3, "Parts of Speech", "Introduces the clause 'that I needed the money' — conjunction.", directions=pos_dir),
        make_q(PID, 45, "Parts of Speech", "She married at 18 and gave birth to her first child shortly «thereafter».", ["Pronoun", "Determiner", "Adjective", "Adverb"], 3, "Parts of Speech", "Adverb of time meaning 'after that'.", directions=pos_dir),
        make_q(PID, 46, "Parts of Speech", "He is one of the tallest boys in «his» class.", ["Possessive Pronoun", "Noun", "Reflexive Pronoun", "Numeral Adjective"], 0, "Parts of Speech", "Traditional CDS grammar labels 'his' as possessive pronoun/determiner (only matching option is a).", directions=pos_dir),
        make_q(PID, 47, "Parts of Speech", "The «mighty» river Brahmaputra flows through the plains of Assam.", ["Adverb", "Adjective", "Noun", "Pronoun"], 1, "Parts of Speech", "Describes the noun 'river' — adjective.", directions=pos_dir),
        make_q(PID, 48, "Parts of Speech", "The money which one earns is not the money for «himself», it is for the family and society.", ["Noun", "Pronoun", "Verb", "Adverb"], 1, "Parts of Speech", "'Himself' is a reflexive pronoun.", directions=pos_dir),
        make_q(PID, 49, "Parts of Speech", "The Principal said, \"We should «always» be disciplined.\"", ["Preposition", "Adverb", "Adjective", "Determiner"], 1, "Parts of Speech", "Adverb of frequency.", directions=pos_dir),
        make_q(PID, 50, "Parts of Speech", "The «river» that flows through the village is a tributary of the Cauvery.", ["Pronoun", "Noun", "Verb", "Adjective"], 1, "Parts of Speech", "Common noun.", directions=pos_dir),
    ]

    # 7. Comprehension (Q51-60)
    p1 = (
        "It must not be imagined that a walking tour, as some would have us fancy, is merely a better or worse way of "
        "seeing the country. There are many ways of seeing landscape quite as good; and none more vivid, in spite of "
        "canting dilettantes, than from a railway train. But landscape on a walking tour is quite an accessory. He who "
        "is indeed of the brotherhood does not voyage in quest of the picturesque, but of certain jolly humours — of the "
        "hope and spirit with which the march begins at morning, and the peace and spiritual repletion of the evening's "
        "rest. He cannot tell whether he puts his knapsack on, or takes it off, with more delight. The excitement of the "
        "departure puts him in key for that of the arrival. Whatever he does is not only a reward in itself, but will be "
        "further rewarded in the sequel; and so pleasure leads on to pleasure in an endless chain. It is this that so few "
        "can understand; they will either be always lounging or always at five miles an hour; they do not play off the "
        "one against the other, prepare all day for the evening, and all evening for the next day. Now, to be properly "
        "enjoyed, a walking tour should be gone upon alone. If you go in a company, or even in pairs, it is no longer a "
        "walking tour in anything but name; it is something else and more in the nature of a picnic. A walking tour "
        "should be gone upon alone, because freedom is of the essence; because you should be able to stop and go on, and "
        "follow this way or that, as the freak takes you; and because you must have your own pace, and neither trot "
        "alongside a champion walker, nor mince in time with a girl. And then you must be open to all impressions and "
        "let your thoughts take colour from what you see. You should be as a pipe for any wind to play upon. \"I cannot "
        "see the wit,\" says Hazlitt, \"of walking and talking at the same time. When I am in the country I wish to "
        "vegetate like the country\" — which is the gist of all that can be said upon the matter. There should be no "
        "cackle of voices at your elbow, to jar on the meditative silence of the morning. And so long as a man is "
        "reasoning he cannot surrender himself to that fine intoxication that comes of much motion in the open air, that "
        "begins in a sort of dazzle and sluggishness of the brain, and ends in a peace that passes comprehension."
    )
    p2 = (
        "Historical analysis combines several levels of thinking and study, posing a question about the past, setting "
        "up the problem in a form intended to facilitate its solution, solving the problem, and verifying the solution "
        "or interpretation. Academic history relies on formal analysis, based on rational and systematic apprehension "
        "of relevant evidence. Yet such formal analysis can be seen as a subset of the broader category of interpretation, "
        "including responses to evidence that are impressionistic and informal rather than formal and logically structured. "
        "Indeed, the many genres of academic and popular history run the full gamut from logically systematic to "
        "impressionistic. Historians come from a widely varying range of philosophical traditions, and the varying "
        "philosophies lead to quite different ways of posing questions and answers. The distinctions among philosophical "
        "principles sketched here help to show how it is that different analytical priorities arise on the main topics "
        "proposed for analysis; they also show how historians can rely on similar data yet come to different or "
        "conflicting conclusions. Nineteenth century philosophical outlooks remain central to the world-historical "
        "analysis: most notably the dialectics of G.W.F. Hegel and the materialism of Karl Marx. Another great "
        "nineteenth-century current of thought was positivism, elaborated by Auguste Comte and focusing on study through "
        "breaking large problems into small ones, seeking deterministic relationship within the smaller problems. "
        "Philosophies of structuralism and post modernism have developed in more recent times, rejecting the positivist "
        "separation of problems into discrete sub-problems and emphasizing interaction among aspects of a problem."
    )
    rc = [
        make_q(PID, 51, "Reading Comprehension", "According to the passage, what is the primary purpose of a walking tour?",
               ["Seeing the landscape", "Quest of the picturesque", "Longing for pleasure", "Desire for education"], 2, "Reading Comprehension",
               "Landscape is an accessory; 'pleasure leads on to pleasure in an endless chain'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 52, "Reading Comprehension", "According to the passage, a walking tour should be gone upon alone because:",
               ["It is more in the nature of a picnic.", "He may put his knapsack on, or take it off, with more delight.", "It will add to individual excitement.", "It will provide freedom which is of the utmost importance."], 3, "Reading Comprehension",
               "Explicitly states: 'alone, because freedom is of the essence'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 53, "Reading Comprehension", "According to the passage, what can adversely affect the walking tour?",
               ["Walking and talking at the same time", "Walking to rise above the everyday worries of life", "Walking to experience the beauty of the surroundings", "Walking to meditate in silence"], 0, "Reading Comprehension",
               "Hazlitt remarks against 'walking and talking at the same time' and 'cackle of voices' jarring meditative silence.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 54, "Reading Comprehension", "According to the passage, how should a walking tour conclude?",
               ["With the meditative peace above the real surroundings", "With a peace that delights you", "With the impressions of the surroundings", "With the sounds of the birds around you"], 0, "Reading Comprehension",
               "Ends 'in a peace that passes comprehension'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 55, "Reading Comprehension", "What is the meaning of the word \"dilettantes\" in the passage?",
               ["Persons who cultivate an aesthetic pursuit without real interest", "Professionals", "Morning joggers", "Schooled travellers"], 0, "Reading Comprehension",
               "'Dilettante' = amateur with superficial interest in an art/subject.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 56, "Reading Comprehension", "Which of the following does not amount to historical analysis?",
               ["Posing a question about the past, setting up the problem in a form intended to facilitate its solution.", "Solving the problem and verifying the solution or interpretation.", "Combines several levels of thinking and study to arrive at a conclusion.", "Drawing from evidence to make impressionistic and informal conclusion."], 3, "Reading Comprehension",
               "Formal historical analysis relies on rational, systematic evidence — not informal/impressionistic responses.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 57, "Reading Comprehension", "'The many genres of academic and popular history run the full gamut from logically systematic to impressionistic' means:",
               ["The range of texts varies from those based on objective analysis and those based on subjective assertions.", "Historical analysis that is rarely vague to that which establishes evidence.", "Historical analysis that is always vague to that which establishes no evidence.", "Historical analysis that is rarely systematic to that which establishes evidence."], 0, "Reading Comprehension",
               "Objective systematic analysis ↔ subjective impressionistic interpretation.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 58, "Reading Comprehension", "What, according to the author, makes historians come to conflicting conclusions?\n1. They are influenced by their philosophical beliefs in asking questions on the same data.\n2. They apply different interpretations on the same data.\n3. They go for the primary data and evidence.\n4. They are influenced by the current political developments.",
               ["1 and 2 only", "3 and 4 only", "2 and 4 only", "1, 2, 3 and 4"], 0, "Reading Comprehension",
               "Explicitly attributes conflicting conclusions on similar data to varying philosophical traditions and interpretations.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 59, "Reading Comprehension", "Which word(s) from the passage can be substituted for the assertion that \"all events and human actions are ultimately shaped by causes external to the will\"?",
               ["Impressionistic", "Idealist approach to history", "Deterministic relationship", "Dialectics"], 2, "Reading Comprehension",
               "Determinism holds events are shaped by external preceding causes.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 60, "Reading Comprehension", "Which one of the following relates to the post-modernist approach to History?",
               ["Post-modernist approach builds on positivism.", "Post-modernist approach emphasises interaction among aspects of a problem.", "Post-modernist approach rejects both; the separation of problems into sub-problems and interaction among them.", "Post-modernist approach supports separation of problems and interaction among them."], 1, "Reading Comprehension",
               "Explicitly says: 'rejecting the positivist separation... and emphasizing interaction among aspects of a problem.'", passage=p2, passage_title="Passage II (Q56–60)"),
    ]

    # 8. Fill in the Blanks (Q61-70)
    fib2_dir = "Select the most appropriate preposition or determiner."
    fib2 = [
        make_q(PID, 61, "Prepositions and Determiners", "I saw Nandini _______ she was waiting for the bus.", ["during", "while", "on", "for"], 1, "Conjunctions", "'While' introduces a clause ('she was waiting').", directions=fib2_dir),
        make_q(PID, 62, "Prepositions and Determiners", "This sauce has to be used _______ 23rd September.", ["by", "for", "into", "with"], 0, "Prepositions", "'By' indicates deadline.", directions=fib2_dir),
        make_q(PID, 63, "Prepositions and Determiners", "I'll be working on this report _______ 10:30 p.m.", ["during", "since", "until", "in"], 2, "Prepositions", "'Until' denotes continuing up to a deadline.", directions=fib2_dir),
        make_q(PID, 64, "Prepositions and Determiners", "I have _______ energy left to complete the work.", ["few", "many", "little", "any"], 2, "Determiners", "Uncountable 'energy' takes 'little' (= almost none).", directions=fib2_dir),
        make_q(PID, 65, "Prepositions and Determiners", "I had _______ trouble finding the house.", ["any", "some", "few", "all"], 1, "Determiners", "Affirmative sentence with uncountable 'trouble' takes 'some'.", directions=fib2_dir),
        make_q(PID, 66, "Prepositions and Determiners", "_______ of these officers are very well-trained.", ["Much", "Not", "Most", "One"], 2, "Determiners", "Plural countable 'officers' + 'are' takes 'Most'.", directions=fib2_dir),
        make_q(PID, 67, "Prepositions and Determiners", "I don't like going to _______ dentist.", ["these", "an", "the", "no article"], 2, "Articles", "Fixed idiomatic expression: 'go to the dentist'.", directions=fib2_dir),
        make_q(PID, 68, "Prepositions and Determiners", "They placed the African elephant _______ their endangered list.", ["in", "at", "about", "on"], 3, "Prepositions", "Items are placed 'on' a list.", directions=fib2_dir),
        make_q(PID, 69, "Prepositions and Determiners", "_______ travel industry is changing rapidly.", ["An", "A", "The", "no article"], 2, "Articles", "Specific industry class: 'The travel industry'.", directions=fib2_dir),
        make_q(PID, 70, "Prepositions and Determiners", "She is _______ MP from Rajasthan.", ["any", "a", "an", "no article"], 2, "Articles", "'MP' begins with vowel sound /em/ → 'an MP'.", directions=fib2_dir),
    ]

    # 9. Spotting Errors (Q71-80)
    err_dir = "Identify the part (a), (b), or (c) with an error; choose (d) for No error."
    errors = [
        make_q(PID, 71, "Spotting Errors", "Everything (a) / what happened (b) / was because of my actions. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 1, "Error Spotting", "'Everything' takes relative pronoun 'that' (not 'what').", directions=err_dir),
        make_q(PID, 72, "Spotting Errors", "Some people (a) / could write well (b) / while others didn't. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Parallel auxiliary verb: 'while others couldn't' (not 'didn't').", directions=err_dir),
        make_q(PID, 73, "Spotting Errors", "The police are working hard (a) / until they are able to (b) / arrest the culprits. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 0, "Error Spotting", "Future/continuous duration up to 'until' needs 'will work hard' / 'will keep working hard' (not present simple 'are working' in standard key).", directions=err_dir),
        make_q(PID, 74, "Spotting Errors", "Since he was going to live in South Korea for some time, (a) / he thought he should (b) / learn something about their culture. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Singular country 'South Korea' takes 'its culture' (not 'their').", directions=err_dir),
        make_q(PID, 75, "Spotting Errors", "The company's phenomenal success (a) / are largely due to (b) / the new director and his team. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 1, "Error Spotting", "Singular subject 'success' takes 'is largely due to'.", directions=err_dir),
        make_q(PID, 76, "Spotting Errors", "I am owning (a) / two houses (b) / in Bengaluru. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 0, "Error Spotting", "Stative verb 'own' does not take continuous tense: 'I own'.", directions=err_dir),
        make_q(PID, 77, "Spotting Errors", "A boy was injured (a) / in the accident and was taken (b) / onto hospital. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Wrong preposition: 'taken to hospital' (not 'onto').", directions=err_dir),
        make_q(PID, 78, "Spotting Errors", "Mr. Malhotra is a historian (a) / who's books (b) / have won international acclaim. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 1, "Error Spotting", "Possessive relative pronoun is 'whose books' (not contraction 'who's').", directions=err_dir),
        make_q(PID, 79, "Spotting Errors", "I hate it (a) / when I break (b) / in hives. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Phrasal verb is 'break out in hives' (missing 'out').", directions=err_dir),
        make_q(PID, 80, "Spotting Errors", "Either Vikas (a) / or his friends (b) / is going to cook dinner. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Proximity rule: 'are going' agrees with nearest plural subject 'his friends'.", directions=err_dir),
    ]

    # 10. Synonyms (Q81-85)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 81, "Synonyms", "The village headman was old and «cantankerous».", ["polite", "ill-tempered", "weak", "serious"], 1, "Synonyms", "'Cantankerous' = bad-tempered/argumentative.", directions=syn_dir),
        make_q(PID, 82, "Synonyms", "Psychological problems among the youth can be attributed to the «pernicious» influence of the Internet.", ["harmful", "innocuous", "positive", "tricky"], 0, "Synonyms", "'Pernicious' = deeply harmful.", directions=syn_dir),
        make_q(PID, 83, "Synonyms", "Our teacher told us not to be «verbose» while writing.", ["exaggerate", "short", "informal", "succinct"], 0, "Synonyms", "Strictly 'verbose' = wordy/using too many words; 'short' and 'succinct' are antonyms! Best remaining match is 'exaggerate' (note UPSC occasionally has imperfect synonym choices).", review_required=True, review_reason="None of the printed choices is an exact synonym of 'verbose' (wordy); 'short'/'succinct' are antonyms.", directions=syn_dir),
        make_q(PID, 84, "Synonyms", "The actor narrated the story in a «resonant» voice.", ["soft", "harsh", "deep", "quivering"], 2, "Synonyms", "'Resonant' = deep, clear, and continuing to sound.", directions=syn_dir),
        make_q(PID, 85, "Synonyms", "They were fed-up with his «doltish» behaviour.", ["wise", "imbecilic", "clever", "precocious"], 1, "Synonyms", "'Doltish' = stupid/foolish ('imbecilic').", directions=syn_dir),
    ]

    # 11. Word Meanings (Q86-95)
    wm_dir = "Identify which meaning(s) of the given word are correct."
    wm = [
        make_q(PID, 86, "Word Meanings", "'Anarchism' — 1. Absence of government and/or authority; 2. Chaos and disorder in the absence of government", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Word Meanings", "Both definitions capture anarchism/anarchy as tested by UPSC.", directions=wm_dir),
        make_q(PID, 87, "Word Meanings", "'Pristine' — 1. In the original condition; 2. In the defiled condition", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Word Meanings", "Only 1 is correct (2 is the antonym).", directions=wm_dir),
        make_q(PID, 88, "Word Meanings", "'Enormity' — 1. The fact of something being serious and grave; 2. Abominable crime or sin", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Word Meanings", "Both definitions are standard dictionary meanings of 'enormity'.", directions=wm_dir),
        make_q(PID, 89, "Word Meanings", "'Quotidian' — 1. To quote inaccurately; 2. Someone fond of quoting others", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 3, "Word Meanings", "'Quotidian' means daily/everyday — neither 1 nor 2 is correct.", directions=wm_dir),
        make_q(PID, 90, "Word Meanings", "'Immolate' — 1. To kill somebody or self by burning; 2. To kill somebody or self or an animal as an act of sacrifice", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Word Meanings", "Both meanings are correct dictionary senses of 'immolate'.", directions=wm_dir),
        make_q(PID, 91, "Word Meanings", "'Minimise' — 1. Reduce something to the smallest possible degree; 2. Reduce expenses, or the degree of anything or of any activity", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Word Meanings", "Standard strict definition is 1 (reduce to the smallest possible degree).", directions=wm_dir),
        make_q(PID, 92, "Word Meanings", "'Deify' — 1. To treat someone in high office with utmost reverence; 2. Worship or treat someone as a god", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 1, "Word Meanings", "Only 2 ('worship as a god') defines 'deify'.", directions=wm_dir),
        make_q(PID, 93, "Word Meanings", "'Raconteur' — 1. Someone who is capable of telling stories in an interesting manner; 2. Somebody who believes in only telling tall tales", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Word Meanings", "Only 1 defines a raconteur (skilful storyteller).", directions=wm_dir),
        make_q(PID, 94, "Word Meanings", "'Emasculate' — 1. Making someone strong and powerful; 2. Increase one's musculature", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 3, "Word Meanings", "'Emasculate' means to weaken/deprive of strength — neither 1 nor 2.", directions=wm_dir),
        make_q(PID, 95, "Word Meanings", "'Perturbation' — 1. Mental anxiety and disturbance; 2. Deviation of a system or moving object caused by an outside influence", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Word Meanings", "Both psychological and scientific meanings are accurate.", directions=wm_dir),
    ]

    # 12. Keyword Usage (Q96-100)
    ku_dir = "Identify the sentence(s) with correct usage."
    ku = [
        make_q(PID, 96, "Keyword Usage", "1. «In spite» the cold he decided to climb the mountain top.\n2. «Despite of» the warning she was determined to swim the entire distance.", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 3, "Prepositions", "1 misses 'of' ('In spite of'); 2 adds extra 'of' (should be 'Despite').", directions=ku_dir),
        make_q(PID, 97, "Keyword Usage", "1. The issue of human rights is «immanent» in the constitution of most countries.\n2. They invited an «imminent» person as the chief guest for the event.", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Homophones / Usage", "1 ('immanent' = inherent) is correct; 2 needs 'eminent' (not 'imminent' = about to happen).", directions=ku_dir),
        make_q(PID, 98, "Keyword Usage", "1. «Among» those who had applied for the job I found four candidates to be outstanding.\n2. «Amidst» the confusion caused by the melee, the perpetrators slipped away.", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Prepositions", "Both 'Among' (countable group) and 'Amidst' (situation/uncountable) are correct.", directions=ku_dir),
        make_q(PID, 99, "Keyword Usage", "1. They «will» soon be applying for the permission.\n2. They «shall» be pleased with the arrangements made by us.", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Modals", "'Will' predicts future naturally; 'shall' with third person conveys command/promise rather than simple future.", directions=ku_dir),
        make_q(PID, 100, "Keyword Usage", "1. You have been frivolous, «whereas» I have been serious.\n2. The difficulties seemed insurmountable; «nevertheless», the courage to carry on was undaunted.", ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Conjunctions", "Both contrastive connectors are used accurately.", directions=ku_dir),
    ]

    # 13. Match List I with List II (Q101-105)
    mt_dir = "Match List I with List II (Code: A-B-C-D)."
    mt = [
        make_q(PID, 101, "Match the Following", "List I (Game): A. Golf, B. Cricket, C. Polo, D. Tennis | List II (Arena): 1. Court, 2. Pitch, 3. Course, 4. Ground", ["3-2-4-1", "3-4-2-1", "1-4-2-3", "1-2-4-3"], 0, "Matching List", "Golf-Course(3), Cricket-Pitch(2), Polo-Ground(4), Tennis-Court(1) → 3-2-4-1.", directions=mt_dir),
        make_q(PID, 102, "Match the Following", "List I (Animal): A. Dolphin, B. Elephant, C. Monkey, D. Cheetah | List II (Sound): 1. Trumpet, 2. Chatter, 3. Chirp, 4. Click", ["3-2-1-4", "4-2-1-3", "4-1-2-3", "3-1-2-4"], 2, "Matching List", "Dolphin-Click(4), Elephant-Trumpet(1), Monkey-Chatter(2), Cheetah-Chirp(3) → 4-1-2-3.", directions=mt_dir),
        make_q(PID, 103, "Match the Following", "List I (Animal): A. Fish, B. Ducks, C. Ants, D. Crows | List II (Grouping): 1. Colony of, 2. Flock of, 3. Paddling of, 4. School of", ["2-1-3-4", "4-3-1-2", "4-1-3-2", "2-3-1-4"], 1, "Matching List", "Fish-School(4), Ducks-Paddling(3), Ants-Colony(1), Crows-Flock(2) → 4-3-1-2.", directions=mt_dir),
        make_q(PID, 104, "Match the Following", "List I (Grouping): A. Clump of, B. Bunch of, C. Stack of, D. Bundle of | List II (Object): 1. Clothes, 2. Firewood, 3. Flowers, 4. Grass", ["1-3-2-4", "1-2-3-4", "4-2-3-1", "4-3-2-1"], 3, "Matching List", "Clump of grass(4), Bunch of flowers(3), Stack of firewood(2), Bundle of clothes(1) → 4-3-2-1.", directions=mt_dir),
        make_q(PID, 105, "Match the Following", "List I (Sport): A. Swimming, B. Kho Kho, C. Kabaddi, D. Fencing | List II (Related word): 1. Touché, 2. Butterfly, 3. Chaser, 4. Ankle hold", ["2-4-3-1", "1-4-3-2", "1-3-4-2", "2-3-4-1"], 3, "Matching List", "Swimming-Butterfly(2), Kho Kho-Chaser(3), Kabaddi-Ankle hold(4), Fencing-Touché(1) → 2-3-4-1.", directions=mt_dir),
    ]

    # 14. Combine Two Sentences (Q106-110)
    comb_dir = "Combine the two sentences into one correct sentence."
    comb = [
        make_q(PID, 106, "Combining Sentences", "He was adamant about refusing the honour bestowed upon him. He did not trust the credentials of the organisation that intended to recognise his contribution.",
               ["He was adamant about refusing the honour bestowed upon him as because he did not trust the credentials of the organisation that intended to recognise his contribution.",
                "He was adamant about refusing the honour bestowed upon him due to he did not trust the credentials of the organisation that intended to recognise his contribution.",
                "He was adamant about refusing the honour bestowed upon him since he did not trust the credentials of the organisation that intended to recognise his contribution.",
                "He was adamant about refusing the honour bestowed upon him whenever he did not trust the credentials of the organisation that intended to recognise his contribution."], 2, "Sentence Synthesis", "'Since' properly expresses cause/reason (unlike 'as because' or 'due to' + clause).", directions=comb_dir),
        make_q(PID, 107, "Combining Sentences", "He undertook the difficult task. He did so albeit the fact that he did not have any spare time.",
               ["He undertook the difficult task in spite of the fact that he did not have any spare time.",
                "He undertook the difficult task because of the fact that he did not have any spare time.",
                "He undertook the difficult task contrary to the fact that he did not have any spare time.",
                "He undertook the difficult task nevertheless for the fact that he did not have any spare time."], 0, "Sentence Synthesis", "'In spite of the fact that' properly conveys concession.", directions=comb_dir),
        make_q(PID, 108, "Combining Sentences", "He wrote the exam with the utmost confidence. He was grossly underprepared for the examination.",
               ["He wrote the exam with the utmost confidence so he was grossly underprepared for the examination.",
                "He wrote the exam with the utmost confidence for whenever he was grossly underprepared for the examination.",
                "He wrote the exam with the utmost confidence nevertheless he was grossly underprepared for the examination.",
                "He wrote the exam with the utmost confidence although he was grossly underprepared for the examination."], 3, "Sentence Synthesis", "'Although' cleanly introduces the concessive subordinate clause.", directions=comb_dir),
        make_q(PID, 109, "Combining Sentences", "He pledged to donate his body parts. He was himself the beneficiary of organ transplantation.",
               ["He pledged to donate his body parts though he was himself the beneficiary of organ transplantation.",
                "He pledged to donate his body parts because he was himself the beneficiary of organ transplantation.",
                "He pledged to donate his body parts if he was himself the beneficiary of organ transplantation.",
                "He pledged to donate his body parts but he was himself the beneficiary of organ transplantation."], 1, "Sentence Synthesis", "'Because' expresses the logical motivation.", directions=comb_dir),
        make_q(PID, 110, "Combining Sentences", "He was adamant to undertake the journey to the hills. He had promised to visit his school.",
               ["He was adamant to undertake the journey to the hills for he had promised to visit his school.",
                "He was adamant to undertake the journey to the hills even he had promised to visit his school.",
                "He was adamant to undertake the journey to the hills if he had promised to visit his school.",
                "He was adamant to undertake the journey to the hills forever he had promised to visit his school."], 0, "Sentence Synthesis", "'For' functions as a formal coordinating conjunction meaning 'because'.", directions=comb_dir),
    ]

    # 15. Sentence Improvement (Q111-115)
    si_dir = "Choose the best substitution for the part in «guillemets»."
    si = [
        make_q(PID, 111, "Sentence Improvement", "Similar mishaps are continually «happening» on the new highway because of improper signalling.", ["manifesting", "occurring", "repeating", "no improvement"], 1, "Sentence Improvement", "'Occurring' is the precise formal verb for mishaps/accidents.", directions=si_dir),
        make_q(PID, 112, "Sentence Improvement", "The visiting school children «circumnavigated around» the Dal Lake with visible delight during their visit to Srinagar.", ["circumnavigated about", "circumnavigated on", "circumnavigated", "no improvement"], 2, "Sentence Improvement", "'Circumnavigated' already means 'went around'; 'around' is redundant.", directions=si_dir),
        make_q(PID, 113, "Sentence Improvement", "The Principal of the school assembled the students and «emphasised the importance» of discipline in their everyday lives.", ["emphasised on the importance", "emphasised over the importance", "emphasised upon the importance", "no improvement"], 3, "Sentence Improvement", "'Emphasise' is transitive and takes NO preposition.", directions=si_dir),
        make_q(PID, 114, "Sentence Improvement", "The group was accused of biased participation in the discussion because their entire attention was «centred around» their own proposal.", ["centred on", "centred in", "centred over", "no improvement"], 0, "Sentence Improvement", "Correct idiom: 'centred on' (not 'centred around').", directions=si_dir),
        make_q(PID, 115, "Sentence Improvement", "He claimed that he was merely «an uninterested» participant in the negotiation.", ["an interested", "a disinterested", "a uninterested", "no improvement"], 1, "Sentence Improvement", "'Disinterested' = impartial/unbiased ('uninterested' = bored/indifferent).", directions=si_dir),
    ]

    # 16. Active / Passive Voice (Q116-120)
    ap_dir = "Change the voice as instructed."
    ap = [
        make_q(PID, 116, "Active / Passive Voice", "Change from Active to Passive voice: Respect your elders", ["You should respect elders", "Elders are respected", "Respect the elders", "Elders should be respected"], 3, "Voice", "Moral imperative passive uses 'should be + V3'.", directions=ap_dir),
        make_q(PID, 117, "Active / Passive Voice", "Change from Active to Passive voice: Shut the door", ["The door is to be shut", "Let the door be shut", "The door be shut", "No change"], 1, "Voice", "Command imperative passive: 'Let + object + be + V3'.", directions=ap_dir),
        make_q(PID, 118, "Active / Passive Voice", "Change from Passive to Active voice: Sujata was advised by her mother to carry an umbrella while stepping out into the rain",
               ["Her mother advised Sujata to carry an umbrella while stepping out into the rain",
                "Sujata advised her mother to carry an umbrella while stepping out into the rain",
                "The mother advised Sujata to carry an umbrella while stepping out into the rain",
                "No change"], 0, "Voice", "Agent 'her mother' becomes the active subject.", directions=ap_dir),
        make_q(PID, 119, "Active / Passive Voice", "Change from Passive to Active voice: He was said to be a good cricketer", ["They said he is a good cricketer", "They said he was a good cricketer", "He is a good cricketer", "No change"], 1, "Voice", "Past passive reporting 'was said' becomes 'They said he was...'.", directions=ap_dir),
        make_q(PID, 120, "Active / Passive Voice", "Change from Passive to Active voice: His hair is being cut by a professional", ["A professional will be cutting his hair", "A professional is cutting his hair", "He will be getting a professional haircut", "No change"], 1, "Voice", "Present continuous passive 'is being cut' → active 'is cutting'.", directions=ap_dir),
    ]

    write_paper(
        PID,
        "CDS (II) 2024 — English (120 Questions)",
        "CDS (II) 2024 English paper (Antonyms, Fillers, Idioms, Ordering, POS, RC, Errors, Meanings, Match, Voice)",
        "19–21",
        [
            ("Antonyms", ants),
            ("Fill in the Blanks", fib),
            ("Idioms and Phrases", idioms),
            ("Ordering of Words", oow),
            ("Ordering of Sentences", oos),
            ("Parts of Speech", pos),
            ("Reading Comprehension", rc),
            ("Prepositions and Determiners", fib2),
            ("Spotting Errors", errors),
            ("Synonyms", syns),
            ("Word Meanings", wm),
            ("Keyword Usage", ku),
            ("Match the Following", mt),
            ("Combining Sentences", comb),
            ("Sentence Improvement", si),
            ("Active / Passive Voice", ap),
        ],
    )


if __name__ == "__main__":
    build()
