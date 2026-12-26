"""Paper 9 (Pages 25-27): CDS English Paper Set 9 — 120 Questions."""

from common import make_q, write_paper

PID = "latest-cds-english-set-09"


def build():
    # 1. Paired Words (Q1-10)
    pw_dir = "Select the option that most appropriately describes the meaning of both words."
    pw = [
        make_q(PID, 1, "Paired Words", "Pontoon and Platoon",
               ["Pontoon means a wooden platform and Platoon means a bamboo structure", "Pontoon means a group of soldiers and Platoon means a series of bunkers", "Pontoon means a temporary bridge and Platoon means a group of soldiers", "Pontoon means a group of people and Platoon means a temporary bridge"], 2, "Paired Words", "Pontoon = floating/temporary bridge; Platoon = subdivision of soldiers.", directions=pw_dir),
        make_q(PID, 2, "Paired Words", "Invoke and Revoke",
               ["Invoke means to invite trouble for doing something and Revoke means to repay debts", "Invoke means to use the law to achieve something and Revoke means to officially cancel permission or agreement", "Invoke means to use the law to achieve something and Revoke means to ignore legal procedures", "Invoke means to usher newness and Revoke means to stick to tradition"], 1, "Paired Words", "Invoke = cite/call upon law; Revoke = cancel/repeal officially.", directions=pw_dir),
        make_q(PID, 3, "Paired Words", "Imminent and Eminent",
               ["Imminent means immobile and Eminent means extremely large", "Imminent means extremely large and Eminent means immobile", "Imminent means famous and respected, and Eminent means happening soon", "Imminent means happening soon and Eminent means famous and respected"], 3, "Paired Words", "Imminent = about to happen; Eminent = distinguished/famous.", directions=pw_dir),
        make_q(PID, 4, "Paired Words", "Liable and Libel",
               ["Liable means being legally responsible and Libel means publishing something that is false", "Liable means publishing something that is false and Libel means being legally responsible", "Liable means the willingness to understand and Libel means being generous", "Liable means being generous and Libel means the willingness to understand"], 0, "Paired Words", "Liable = legally responsible; Libel = published defamation.", directions=pw_dir),
        make_q(PID, 5, "Paired Words", "Incredible and Incredulous",
               ["Incredible means impossible to understand something and Incredulous means extremely grateful", "Incredible means difficult to believe and Incredulous means not willing to believe something", "Incredible means not willing to believe and Incredulous means difficult to believe something", "Incredible means extremely grateful and Incredulous means impossible to understand something"], 1, "Paired Words", "Incredible = hard to believe; Incredulous = skeptical/unwilling to believe.", directions=pw_dir),
        make_q(PID, 6, "Paired Words", "Climatic and Climactic",
               ["Climatic means related to climate and Climactic means the most exciting part of a story or situation", "Climatic means the most exciting part of a story or situation and Climactic means related to climate", "Climatic means scientific study of climate and Climactic means climbing to the top of something", "Climatic means climbing to the top of something and Climactic means the scientific study of climate"], 0, "Paired Words", "Climatic = weather/climate; Climactic = peak/climax.", directions=pw_dir),
        make_q(PID, 7, "Paired Words", "Cursor and Cursory",
               ["Cursor means a handwriting type and Cursory means very rude", "Cursor means very offensive and Cursory means related to custom", "Cursor means very old norms and Cursory means invoking a curse", "Cursor means a pointer and Cursory means something done in haste"], 3, "Paired Words", "Cursor = pointer indicator; Cursory = hasty/superficial.", directions=pw_dir),
        make_q(PID, 8, "Paired Words", "Affect and Effect",
               ["Affect means the origin of something and Effect means the consequence of an action", "Affect means to influence and Effect means the result of an action", "Affect means to impact something and Effect means to reason", "Affect means the consequence of something and Effect means to influence something"], 1, "Paired Words", "Affect (v) = influence; Effect (n) = result.", directions=pw_dir),
        make_q(PID, 9, "Paired Words", "Hard and Hardly",
               ["Hard means difficult to a great degree and Hardly means scarcely", "Hard means difficult and Hardly means very difficult", "Hard means with great force and Hardly means ever so often", "Hard means to a great degree and Hardly means never"], 0, "Paired Words", "Hard = difficult/firm; Hardly = barely/scarcely.", directions=pw_dir),
        make_q(PID, 10, "Paired Words", "Conscious and Conscience",
               ["Conscious means brightness and Conscience means social awareness", "Conscious means awareness and Conscience means being spiritually aware", "Conscious means being able to perceive and Conscience means inner sense of right and wrong", "Conscious means clarity of purpose and Conscience means perception"], 2, "Paired Words", "Conscious = aware/awake; Conscience = moral compass.", directions=pw_dir),
    ]

    # 2. Synonyms (Q11-20)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 11, "Synonyms", "To say that the pandemic is done and dusted with would be an «understatement».", ["affecting politeness", "underplaying significance", "stating vociferously", "practising subterfuge"], 1, "Synonyms", "'Understatement' = making something seem less serious/significant.", directions=syn_dir),
        make_q(PID, 12, "Synonyms", "The coach was of the opinion that his erstwhile protégé was approaching the «nadir» of his career.", ["all-time low", "zenith", "prime", "steady-state"], 0, "Synonyms", "'Nadir' = lowest point.", directions=syn_dir),
        make_q(PID, 13, "Synonyms", "After the sudden demise of the director of the company, the employees felt «stranded».", ["liberated", "marooned", "aggrieved", "passive"], 1, "Synonyms", "'Stranded' = left helpless/marooned.", directions=syn_dir),
        make_q(PID, 14, "Synonyms", "The Professor assured us that her class lectures would be «interspersed» with practical demonstrations.", ["isolated", "explained", "combined", "supplied"], 2, "Synonyms", "'Interspersed' = scattered/mixed/combined among.", directions=syn_dir),
        make_q(PID, 15, "Synonyms", "She was «effusive» in her praise.", ["expressing approval while exhibiting strong feelings", "dispassionate expression of approval", "tranquil appraisal", "soothing and encouraging"], 0, "Synonyms", "'Effusive' = warmly, enthusiastically expressive.", directions=syn_dir),
        make_q(PID, 16, "Synonyms", "It is «ingenuous» to suppose that money did not play a part in his decision.", ["naive", "clever", "erudite", "probing"], 0, "Synonyms", "'Ingenuous' = innocent, unsuspecting, naive.", directions=syn_dir),
        make_q(PID, 17, "Synonyms", "The advertisements were all posted in a «conspicuous» place.", ["niche", "venerable", "noticeable", "available"], 2, "Synonyms", "'Conspicuous' = clearly visible / noticeable.", directions=syn_dir),
        make_q(PID, 18, "Synonyms", "Early humans may have had a «rudimentary» understanding of certain mathematical concepts.", ["elementary", "nuanced", "radical", "special"], 0, "Synonyms", "'Rudimentary' = basic/elementary.", directions=syn_dir),
        make_q(PID, 19, "Synonyms", "The poorly conducted workshop was a «travesty» of the initial vision document.", ["mockery", "complication", "expansion", "demonstration"], 0, "Synonyms", "'Travesty' = grotesque distortion/mockery.", directions=syn_dir),
        make_q(PID, 20, "Synonyms", "The «abstruse» style of the speaker left the students disinterested and fidgety.", ["academic", "concise", "erudite", "recondite"], 3, "Synonyms", "'Abstruse' = hard to understand / obscure ('recondite').", directions=syn_dir),
    ]

    # 3. Word Meanings (Q21-30)
    wm_dir = "Select the most appropriate meaning of the given word."
    wm = [
        make_q(PID, 21, "Word Meanings", "Iconoclast:", ["Person who criticises a cultural icon", "Person who attracts a lot of attention", "Person who does not adhere to accepted beliefs and traditions", "Person who negates his own positions"], 2, "One Word / Meanings", "Attacks cherished/traditional beliefs or institutions.", directions=wm_dir),
        make_q(PID, 22, "Word Meanings", "Axiom:", ["Quality of being very similar or equal", "Rule or principle that most people believe to be true", "Rule that says how people should behave", "The mathematical principle of being exactly equal"], 1, "One Word / Meanings", "Self-evidently true principle/statement.", directions=wm_dir),
        make_q(PID, 23, "Word Meanings", "Holistic:", ["Relating to complete systems rather than individual parts", "Relating to a particular work in certain industries", "Related to routine tasks", "Related to holy rituals"], 0, "One Word / Meanings", "Considering the whole system rather than isolated parts.", directions=wm_dir),
        make_q(PID, 24, "Word Meanings", "Obsequious:", ["Excessively confident about oneself in a way that annoys people", "Overly eager to help or obey someone important", "Too emotional or dramatic", "Far too important and respected to be criticised"], 1, "One Word / Meanings", "Servile/sycophantic.", directions=wm_dir),
        make_q(PID, 25, "Word Meanings", "Pachyderm:", ["A thick-skinned mammal", "A strong-corded silk fabric", "A thick flour paste", "Patchy skin"], 0, "One Word / Meanings", "E.g., elephant, rhinoceros, hippopotamus.", directions=wm_dir),
        make_q(PID, 26, "Word Meanings", "Ubiquitous:", ["Something with limited presence", "Something with skewed presence", "Something with wide presence", "Something with selective presence"], 2, "One Word / Meanings", "Present everywhere / widespread.", directions=wm_dir),
        make_q(PID, 27, "Word Meanings", "Desiccate:", ["To remove salt from diet", "To chop into little shards", "To dry out items of consumption", "To slice vegetables thinly"], 2, "One Word / Meanings", "To thoroughly remove moisture / dry out.", directions=wm_dir),
        make_q(PID, 28, "Word Meanings", "Deleterious:", ["Effecting a deletion", "An untrue proposition", "Causing harm or damage", "The process of deletion"], 2, "One Word / Meanings", "Harmful or damaging.", directions=wm_dir),
        make_q(PID, 29, "Word Meanings", "Equivocate:", ["To give equal weightage to both arguments", "To advocate equally for both sides", "To change sides frequently", "To use vague language to conceal the truth"], 3, "One Word / Meanings", "Use ambiguous language to mislead or avoid commitment.", directions=wm_dir),
        make_q(PID, 30, "Word Meanings", "Indolent:", ["Lazy", "Bountiful", "Indulgent", "Poverty-stricken"], 0, "One Word / Meanings", "'Indolent' = habitually lazy.", directions=wm_dir),
    ]

    # 4. Ordering of Sentences (Q31-40)
    oos_dir = "Order the jumbled sentences P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 31, "Ordering of Sentences",
               "S1: The word science originates from the Latin verb Scientia meaning \"to know\".\n"
               "P: Science, in a broad sense, is as old as the human species.\n"
               "Q: From the sixteenth century onwards, great strides were also made in science in Europe.\n"
               "R: The early civilisations of Egypt, India, China, Greece, Mesopotamia and many others made vital contributions to its progress.\n"
               "S: The Sanskrit word Vijñāna and the Arabic word Ilm convey a similar meaning, namely knowledge.\n"
               "S6: By the middle of the twentieth century, science had become a truly international enterprise, with many cultures and countries contributing to its rapid growth.",
               ["QPRS", "SPRQ", "SQRP", "SQPR"], 1, "Para Jumbles", "S (Sanskrit & Arabic equivalents) → P (old as humans) → R (early civilisations) → Q (16th-century Europe → S6).", directions=oos_dir),
        make_q(PID, 32, "Ordering of Sentences",
               "S1: Britain was the first country to experience modern industrialisation.\n"
               "P: Stability meant that the Kingdom had common laws, a single currency and a market that was not fragmented by local authorities levying taxes on goods that passed through their area, thus increasing their price.\n"
               "Q: It had been politically stable since the seventeenth century, with England, Wales and Scotland unified under a monarchy.\n"
               "R: By the end of the seventeenth century, money was widely used as the medium of exchange.\n"
               "S: As a consequence, a large section of the people received their income in the form of wages and salaries, rather than in goods.\n"
               "S6: This gave people a wider choice of ways to spend their earnings and expanded the market for the sale of goods.",
               ["QPRS", "QPSR", "SQRP", "SQPR"], 0, "Para Jumbles", "Q (politically stable) → P (stability meant...) → R (money widely used) → S (as a consequence, wages → S6 'earnings').", directions=oos_dir),
        make_q(PID, 33, "Ordering of Sentences",
               "S1: William I had the land mapped, and distributed it in sections to one hundred eighty Norman nobles who had migrated with him to Britain.\n"
               "P: They could not, however, use their knights for private warfare, which was forbidden in England.\n"
               "Q: They soon began to gift some of their own lands to knights who would serve them just as they in turn served the king.\n"
               "R: They were obliged to supply a certain number of knights to the king.\n"
               "S: These noble lords became the chief tenants of the king and were expected to give him military help.\n"
               "S6: Thus, Anglo-Saxon peasants became tenants of various levels of landholders.",
               ["PRQS", "PSQR", "SQRP", "SRQP"], 3, "Para Jumbles", "S (these noble lords) → R (obliged to supply knights) → Q (gift lands to knights) → P (however, no private warfare).", directions=oos_dir),
        make_q(PID, 34, "Ordering of Sentences",
               "S1: In an economic sense, feudalism refers to a kind of system of agricultural production.\n"
               "P: In fact, the latter cultivated their own land as well as that of the lord.\n"
               "Q: It is based on the relationship between lords and peasants, who worked on the former's land.\n"
               "R: They also had judicial control over the peasants.\n"
               "S: The peasants also performed other labour for the lords, who in exchange provided military protection.\n"
               "S6: Thus, feudalism went beyond economic aspects to cover the social and political aspects of life as well.",
               ["QPSR", "QSPR", "SRQP", "SQPR"], 0, "Para Jumbles", "Q (lords and peasants) → P (the latter = peasants) → S (performed other labour, military protection) → R (also had judicial control → S6).", directions=oos_dir),
        make_q(PID, 35, "Ordering of Sentences",
               "S1: The Japanese empire was considered rich.\n"
               "P: However, paying for these imports with gold and silver strained the economy and led the Tokugawa to put restrictions on the export of precious metals.\n"
               "Q: Over time, the silk from Nishijin came to be known as the best in the world.\n"
               "R: They also took steps to develop the silk industry in Nishijin in Kyoto so as to reduce imports.\n"
               "S: This was because it imported luxury goods like silk from China and textiles from India.\n"
               "S6: Soon, other developments such as the increased use of money and the creation of a stock market in rice show that the economy was developing in new ways.",
               ["QPSR", "QSPR", "SPRQ", "SQPR"], 2, "Para Jumbles", "S (because it imported...) → P (paying for these imports...) → R (develop silk in Nishijin) → Q (silk from Nishijin best).", directions=oos_dir),
        make_q(PID, 36, "Ordering of Sentences",
               "S1: A seasoned cricketer catches a cricket ball coming in with great speed far more easily than a novice, who can hurt his hands in the act.\n"
               "P: The novice, on the other hand, keeps his hands fixed and tries to catch the ball almost instantly.\n"
               "Q: One reason is that the seasoned cricketer allows a longer time for his hands to stop the ball.\n"
               "R: Consequently, he needs to provide a much greater force to stop the ball instantly, and this hurts.\n"
               "S: He does this by drawing his hands backward in the act of catching the ball.\n"
               "S6: The conclusion is clear: force not only depends on the change in momentum, but also on how fast the change is brought about.",
               ["RSQP", "QPSR", "RPSQ", "QSPR"], 3, "Para Jumbles", "Q (longer time) → S (he does this by drawing hands backward) → P (novice keeps hands fixed) → R (consequently hurts → S6).", directions=oos_dir),
        make_q(PID, 37, "Ordering of Sentences",
               "S1: People fall down from staircases in different ways in different countries.\n"
               "P: They rely, instead, on the ease and safety of lifts and escalators which are ubiquitous in such places.\n"
               "Q: This is not because the Japanese are more reckless staircase users, but simply because Americans don't much use the stairs in public places.\n"
               "R: Staircase injuries, therefore, happen mostly in the home.\n"
               "S: For instance, someone in Japan is far more likely to be hurt in a staircase fall in an office, department store or railway station than is anyone in the United States.\n"
               "S6: This is because for the Americans, their home is usually the only place where they regularly use the stairs.",
               ["QPRS", "SPQR", "SQRP", "SQPR"], 3, "Para Jumbles", "S (Japan vs US) → Q (not because Japanese reckless) → P (Americans rely on lifts) → R (therefore injuries in the home → S6).", directions=oos_dir),
        make_q(PID, 38, "Ordering of Sentences",
               "S1: The lantana plant is not native to India.\n"
               "P: Since then, it has spread over six lakh square kilometres, covering fifty percent of the country's natural areas.\n"
               "Q: Research also shows that the lantana has invaded most pasture lands in the country.\n"
               "R: It was introduced in the country as an ornamental plant by the British in the 1800s.\n"
               "S: A 2020 estimate by researchers shows that the plant occupies forty percent of forests, including tiger reserves.\n"
               "S6: However, eradicating lantana is a long and arduous process which can only be carried out with a lot of technical expertise and financial commitment.",
               ["QSRP", "RPSQ", "RQSP", "SQPR"], 1, "Para Jumbles", "R (introduced in 1800s) → P (since then, spread...) → S (2020 estimate) → Q (research also shows).", directions=oos_dir),
        make_q(PID, 39, "Ordering of Sentences",
               "S1: Biodiversity is crucial for the sustenance of life.\n"
               "P: Corporations have a social responsibility to help navigate discourses on biodiversity and leverage opportunities for sustainable development.\n"
               "Q: Conserving biodiversity requires the urgent collaboration between, and involvement of, individuals and corporations.\n"
               "R: Further, customers' demand for greener products can be a catalyst for sustainability.\n"
               "S: Redesigning manufacturing processes, adopting new technologies, and shifting to a paperless environment are ways to achieve such development.\n"
               "S6: After all, products that benefit customers must also positively impact the environment.",
               ["QPRS", "SPQR", "PQRS", "QPSR"], 3, "Para Jumbles", "Q (individuals and corporations) → P (corporations... sustainable development) → S (such development) → R (customers' demand → S6).", directions=oos_dir),
        make_q(PID, 40, "Ordering of Sentences",
               "S1: Among the momentous watersheds through which human beings have passed since their appearance over 100,000 years ago, none has been more profound in its consequences than the shift to agriculture.\n"
               "P: They did this by purposefully transforming landscapes with their agricultural fields and pastures.\n"
               "Q: They lived much like the way in which their own hominid predecessors had lived for millions of years, as integral components of the Earth's ecosystems.\n"
               "R: However, with the invention of practices of agriculture, these new farmers and herders began manipulating their surroundings to an unprecedented degree.\n"
               "S: Before that, for countless generations, nearly all humans had lived as hunters and gatherers, dwelling together in small, stable, nomadic bands that operated in close harmony with nature.\n"
               "S6: Unfortunately, such transformations disrupted delicate natural balances as humans sought enhanced control over their new modes of subsistence.",
               ["RPQS", "PRQS", "RQSP", "SQRP"], 3, "Para Jumbles", "S (before that, hunters & gatherers) → Q (lived like predecessors) → R (however, with agriculture...) → P (did this by transforming landscapes → S6 'such transformations').", directions=oos_dir),
    ]

    # 5. Idioms & Phrases (Q41-50)
    idiom_dir = "Select the most appropriate meaning of the given idiom/phrase."
    idioms = [
        make_q(PID, 41, "Idioms and Phrases", "Mealy-mouthed", ["Habituated to inflicting harsh words on others", "Possessing exquisite culinary sensibilities", "Lacking braveness to state things forthrightly", "Exhibiting tendency for gluttony"], 2, "Idioms & Phrases", "Afraid to speak plainly/directly.", directions=idiom_dir),
        make_q(PID, 42, "Idioms and Phrases", "Live in each other's pockets", ["To have a lot of money that is shared with others", "To exchange wealth readily with each other", "To live by borrowing from each other", "To spend too much time together"], 3, "Idioms & Phrases", "Be constantly together, lacking independence/privacy.", directions=idiom_dir),
        make_q(PID, 43, "Idioms and Phrases", "Play possum", ["Pretend to be dead", "Take big risks", "Behave in a stupid way", "Be excessively happy"], 0, "Idioms & Phrases", "Pretend to be dead or asleep/unconscious to avoid danger.", directions=idiom_dir),
        make_q(PID, 44, "Idioms and Phrases", "Work like a dog", ["To work in the hope of reward", "To work faithfully", "To work very hard", "To make a mess while working"], 2, "Idioms & Phrases", "Work extremely hard.", directions=idiom_dir),
        make_q(PID, 45, "Idioms and Phrases", "Open a can of worms", ["To create suspense about how things will turn out", "To spark a situation that creates problems and complications", "To create trouble by saying the right thing at the wrong time", "To create something without anyone knowing about it"], 1, "Idioms & Phrases", "Create a messy situation full of unforeseen complications.", directions=idiom_dir),
        make_q(PID, 46, "Idioms and Phrases", "More than meets the eye", ["A pleasant feast for the eyes beyond one's imagination", "A beautiful spectacle unfolding before one's eyes", "The disguised significance of something beyond the obvious", "A pair of beautiful eyes"], 2, "Idioms & Phrases", "Hidden complexity or deeper meaning not obvious at first glance.", directions=idiom_dir),
        make_q(PID, 47, "Idioms and Phrases", "Hold the fort", ["To reach high places", "To breach all opposition", "Be present at the precise moment when one is required", "Be responsible on behalf of someone who is absent"], 3, "Idioms & Phrases", "Take care of things temporarily in someone's absence.", directions=idiom_dir),
        make_q(PID, 48, "Idioms and Phrases", "It's all Greek to me", ["It is foreign to me", "It appears classical to me", "I can't understand it at all", "It's frustrating because it is unfamiliar"], 2, "Idioms & Phrases", "Completely incomprehensible.", directions=idiom_dir),
        make_q(PID, 49, "Idioms and Phrases", "To close ranks", ["To engage in fierce competition", "To stop communicating with one's colleagues", "To stop hiring people for new jobs", "To unite in order to defend a common interest"], 3, "Idioms & Phrases", "Unite closely against an external threat/criticism.", directions=idiom_dir),
        make_q(PID, 50, "Idioms and Phrases", "Be under a cloud", ["To be the object of suspicion", "To be filled with gloom", "To operate as an undercover agent", "To hide one's misdeeds"], 0, "Idioms & Phrases", "Under suspicion or out of favour.", directions=idiom_dir),
    ]

    # 6. Antonyms (Q51-60)
    ant_dir = "Select the option opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 51, "Antonyms", "To him everything I did was considered «contemptuous».", ["condescending", "patronising", "arrogant", "reverential"], 3, "Antonyms", "'Contemptuous' = scornful; opposite is 'reverential' (deeply respectful).", directions=ant_dir),
        make_q(PID, 52, "Antonyms", "Social media trends are «ephemeral».", ["everlasting", "evanescent", "transient", "fleeting"], 0, "Antonyms", "'Ephemeral' = short-lived; opposite is 'everlasting'.", directions=ant_dir),
        make_q(PID, 53, "Antonyms", "As a person Mohan is generally considered to be «parsimonious».", ["frugal", "sparing", "partisan", "extravagant"], 3, "Antonyms", "'Parsimonious' = stingy/miserly; opposite is 'extravagant'.", directions=ant_dir),
        make_q(PID, 54, "Antonyms", "Ramesh has a «tempestuous» relationship with his neighbours.", ["tumultuous", "belligerent", "tranquil", "riotous"], 2, "Antonyms", "'Tempestuous' = stormy/volatile; opposite is 'tranquil'.", directions=ant_dir),
        make_q(PID, 55, "Antonyms", "Arvind had an «arduous» task to attend to.", ["strenuous and exacting", "onerous and overbearing", "difficult and exacerbating", "easy and effortless"], 3, "Antonyms", "'Arduous' = very difficult; opposite is 'easy and effortless'.", directions=ant_dir),
        make_q(PID, 56, "Antonyms", "Malaika has been in a «perpetual» dilemma since the time she heard the disturbing news.", ["eternal", "transitory", "continuous", "unceasing"], 1, "Antonyms", "'Perpetual' = never-ending; opposite is 'transitory' (temporary).", directions=ant_dir),
        make_q(PID, 57, "Antonyms", "They were «distraught» on receiving the news.", ["flustered", "composed", "rattled", "perturbed"], 1, "Antonyms", "'Distraught' = deeply upset/agitated; opposite is 'composed'.", directions=ant_dir),
        make_q(PID, 58, "Antonyms", "She is considered to be «demure» by her family members.", ["sedate", "modest", "brazen", "solemn"], 2, "Antonyms", "'Demure' = shy/modest; opposite is 'brazen' (shameless/bold).", directions=ant_dir),
        make_q(PID, 59, "Antonyms", "What he got by way of a settlement was a «pittance».", ["bonanza", "petty amount", "instalment", "miniscule amount"], 0, "Antonyms", "'Pittance' = tiny sum; opposite is 'bonanza' (large windfall).", directions=ant_dir),
        make_q(PID, 60, "Antonyms", "His academic papers often are viewed as being «ponderous».", ["profound", "difficult", "elegant", "informative"], 2, "Antonyms", "'Ponderous' = heavy, dull, clumsy; opposite is 'elegant'.", directions=ant_dir),
    ]

    # 7. Word Class (Q61-70)
    pos_dir = "Determine which word class the word in «guillemets» belongs to."
    pos = [
        make_q(PID, 61, "Word Classes", "Who came «first» in the race?", ["Preposition", "Adjective", "Adverb", "Article"], 2, "Parts of Speech", "Modifies the verb 'came' — adverb.", directions=pos_dir),
        make_q(PID, 62, "Word Classes", "It is «obligatory» for all employees to wear protective clothing.", ["Noun", "Adjective", "Adverb", "Participle"], 1, "Parts of Speech", "Predicate adjective.", directions=pos_dir),
        make_q(PID, 63, "Word Classes", "Turn «right» at the end of the street.", ["Adjective", "Adverb", "Noun", "Preposition"], 1, "Parts of Speech", "Modifies the verb 'Turn' — adverb of direction.", directions=pos_dir),
        make_q(PID, 64, "Word Classes", "«Swimming» is good for health.", ["Participle", "Verb", "Noun", "Gerund"], 3, "Parts of Speech", "Verb-ing acting as subject noun — gerund.", directions=pos_dir),
        make_q(PID, 65, "Word Classes", "My arms are aching «terribly».", ["Noun", "Adjective", "Adverb", "Participle"], 2, "Parts of Speech", "Adverb modifying 'aching'.", directions=pos_dir),
        make_q(PID, 66, "Word Classes", "The local council could not «finance» the project as planned.", ["Noun", "Verb", "Adverb", "Participle"], 1, "Parts of Speech", "Infinitive verb after modal 'could not'.", directions=pos_dir),
        make_q(PID, 67, "Word Classes", "We met a lot of interesting people «during» our winter holidays.", ["Conjunction", "Preposition", "Article", "Participle"], 1, "Parts of Speech", "'During' is a preposition taking 'our winter holidays'.", directions=pos_dir),
        make_q(PID, 68, "Word Classes", "Vicky refused to join the trek to the hills because he is afraid of «heights».", ["Verb", "Adverb", "Noun", "Adjective"], 2, "Parts of Speech", "Plural noun object of 'of'.", directions=pos_dir),
        make_q(PID, 69, "Word Classes", "The number of boxes sold «leapt» from 19,400 to 33,542.", ["Noun", "Adjective", "Adverb", "Verb"], 3, "Parts of Speech", "Past tense of the verb 'leap'.", directions=pos_dir),
        make_q(PID, 70, "Word Classes", "Amar ensured the «timely» delivery of the products.", ["Adverb", "Adjective", "Noun", "Preposition"], 1, "Parts of Speech", "'Timely' modifies the noun 'delivery' — adjective (not adverb despite '-ly').", directions=pos_dir),
    ]

    # 8. Prepositions & Determiners (Q71-80)
    prep_dir = "Select the most appropriate preposition or determiner for the blank."
    preps = [
        make_q(PID, 71, "Prepositions and Determiners", "The information is available ______ the Internet.", ["with", "on", "in", "at"], 1, "Prepositions", "'On the Internet'.", directions=prep_dir),
        make_q(PID, 72, "Prepositions and Determiners", "I don't want ______ more vegetables.", ["one", "much", "many", "any"], 3, "Determiners", "Negative sentence takes 'any more vegetables'.", directions=prep_dir),
        make_q(PID, 73, "Prepositions and Determiners", "What other sport do you play ______ hockey?", ["beside", "besides", "instead", "expect"], 1, "Prepositions", "'Besides' = in addition to.", directions=prep_dir),
        make_q(PID, 74, "Prepositions and Determiners", "I called the office two or three times, but ______ time no one responded.", ["all", "some", "any", "each"], 3, "Determiners", "Singular 'time' takes 'each time'.", directions=prep_dir),
        make_q(PID, 75, "Prepositions and Determiners", "You can park on ______ side of the street.", ["all", "no", "either", "both"], 2, "Determiners", "Singular 'side' of a two-sided street takes 'either side'.", directions=prep_dir),
        make_q(PID, 76, "Prepositions and Determiners", "I'm not speaking to Ravi. I've fallen ______ with him.", ["away", "back", "out", "through"], 2, "Phrasal Verbs", "'Fall out with' = quarrel with.", directions=prep_dir),
        make_q(PID, 77, "Prepositions and Determiners", "Dr. Kumar is very busy with her practice. She has ______ time for other things.", ["few", "a few", "little", "a little"], 2, "Determiners", "Uncountable 'time' + negative sense ('very busy') → 'little'.", directions=prep_dir),
        make_q(PID, 78, "Prepositions and Determiners", "Harish wanted to report on the war ______ the danger involved.", ["though", "in spite of", "although", "even though"], 1, "Prepositions", "Noun phrase 'the danger involved' requires prepositional phrase 'in spite of'.", directions=prep_dir),
        make_q(PID, 79, "Prepositions and Determiners", "______ student could tell you where the college library is located.", ["All", "Some", "Few", "Any"], 3, "Determiners", "Singular countable 'student' takes 'Any student'.", directions=prep_dir),
        make_q(PID, 80, "Prepositions and Determiners", "The two groups entered ______ an agreement after a protracted discussion.", ["unto", "at", "in", "into"], 3, "Prepositions", "Fixed collocation: 'enter into an agreement'.", directions=prep_dir),
    ]

    # 9. Similar Sounding Words (Q81-90)
    ssw_dir = "Select the sentence(s) in which the similar-sounding word(s) are used correctly."
    ssw = [
        make_q(PID, 81, "Similar Sounding Words",
               "crops, corps, corpse\n1. What are the benefits of growing GM «crops»?\n2. The volunteer «corps» was organising a blood donation camp.\n3. He was sleeping like a «corpse».",
               ["2 and 3 only", "2 only", "1 and 3 only", "1, 2 and 3"], 3, "Homophones / Usage", "All three usages are correct.", directions=ssw_dir),
        make_q(PID, 82, "Similar Sounding Words",
               "censer, censor, censure\n1. The news reports have been heavily «censored».\n2. The «censure» board must regulate the cinematic content.\n3. Incense was wafting out of the «censer» carried by the priest.",
               ["1 and 2 only", "3 only", "1 and 3 only", "1, 2 and 3"], 2, "Homophones / Usage", "1 and 3 are correct; 2 needs 'censor board' (not 'censure').", directions=ssw_dir),
        make_q(PID, 83, "Similar Sounding Words",
               "pair, pear, pare\n1. My last «pair» of jeans don't fit any more.\n2. Dessert was a delicious «pear» custard.\n3. They had to «pare» the novel down to make it into a two-hour film.",
               ["1 and 2 only", "1 only", "2 and 3 only", "1, 2 and 3"], 2, "Homophones / Usage", "In 1, 'pair' is singular so verb should be 'doesn't fit' (not 'don't'); 2 and 3 are correct.", directions=ssw_dir),
        make_q(PID, 84, "Similar Sounding Words",
               "fate, fete, faith\n1. The working committee will meet to discuss the «fete» of the erring employee.\n2. The students organized a «fate» to felicitate the winners.\n3. The accused person has lost «faith» in the fairness of the judgement.",
               ["2 and 3 only", "1 and 3 only", "3 only", "1, 2 and 3"], 2, "Homophones / Usage", "Only 3 is correct; 1 needs 'fate' and 2 needs 'fete'.", directions=ssw_dir),
        make_q(PID, 85, "Similar Sounding Words",
               "bear, bare, bier\n1. She could not «bare» the extreme heat of Delhi in the month of May.\n2. The walls of the store looked «bear» after the oil paintings had been sold.\n3. The body was placed on a «bier» before the funeral service.",
               ["2 only", "2 and 3", "1 and 3", "3 only"], 3, "Homophones / Usage", "Only 3 ('bier' = funeral stand) is correct; 1 needs 'bear' and 2 needs 'bare'.", directions=ssw_dir),
        make_q(PID, 86, "Similar Sounding Words",
               "tire, tier, tyre\n1. The headmaster appealed to the students not to «tier» the new school master unnecessarily.\n2. Our guest could not visit us yesterday as his car's «tyre» got damaged.\n3. My uncle lives on the third «tire» of the building.",
               ["3 only", "2 and 3 only", "2 only", "1, 2 and 3"], 2, "Homophones / Usage", "Only 2 ('tyre') is correct; 1 needs 'tire' and 3 needs 'tier'.", directions=ssw_dir),
        make_q(PID, 87, "Similar Sounding Words",
               "cite, sight, site\n1. The officer has left for her weekly inspection of the «cite».\n2. The fresh flowers at the desk made for a pretty «sight».\n3. Journalists should «site» their sources accurately.",
               ["1 and 3 only", "2 only", "1 and 2 only", "1, 2 and 3"], 1, "Homophones / Usage", "Only 2 ('sight') is correct; 1 needs 'site' and 3 needs 'cite'.", directions=ssw_dir),
        make_q(PID, 88, "Similar Sounding Words",
               "raze, raise, rays\n1. It is expected that the young executives will ask for a «raze» pretty soon.\n2. The plan proposes to «raise» the colonial building and construct a new memorial.\n3. The heat «rays» emanated from the infrared device.",
               ["1 and 2 only", "3 only", "2 and 3 only", "1, 2 and 3"], 1, "Homophones / Usage", "Only 3 ('rays') is correct; 1 needs 'raise' and 2 needs 'raze' (demolish).", directions=ssw_dir),
        make_q(PID, 89, "Similar Sounding Words",
               "idyll, idle, idol\n1. The writer's words conjure up the «idol» of a bountiful and peaceful land.\n2. An «idle» mind is the Devil's workshop.\n3. An immense «idyll» was found at the archaeological site yesterday.",
               ["1 and 3 only", "1, 2 and 3", "2 and 3 only", "2 only"], 3, "Homophones / Usage", "Only 2 ('idle') is correct; 1 needs 'idyll' and 3 needs 'idol'.", directions=ssw_dir),
        make_q(PID, 90, "Similar Sounding Words",
               "insure, ensure, unsure\n1. One should be wary of visiting websites they are «unsure» of.\n2. Meena says she always tries to «insure» that she has some loose cash in her handbag.\n3. Kewal was «ensure» of the possible consequences of his decision.",
               ["1 and 2 only", "2 and 3 only", "1 only", "1, 2 and 3"], 2, "Homophones / Usage", "Only 1 ('unsure') is correct; 2 needs 'ensure' and 3 needs 'unsure'.", directions=ssw_dir),
    ]

    # 10. Sentence Co-relationship (Q91-100)
    cr_dir = "Select the most appropriate co-relationship of S2 to S1."
    cr_opts = ["contradicts the assertion of the first", "contrasts the assertion of the first", "confirms the assertion of the first", "qualifies the assertion of the first"]
    cr = [
        make_q(PID, 91, "Sentence Co-relationship", "S1: Summer in Delhi is extremely hot.\nS2: Summer in Shimla is quite cold.", cr_opts, 1, "Sentence Co-relationship", "Opposite climates in two cities — contrast.", directions=cr_dir),
        make_q(PID, 92, "Sentence Co-relationship", "S1: Bananas are a good source of potassium.\nS2: Doctors often recommend bananas to maintain healthy levels of potassium.", cr_opts, 2, "Sentence Co-relationship", "Medical recommendation confirms S1.", directions=cr_dir),
        make_q(PID, 93, "Sentence Co-relationship", "S1: Electric cars produce no exhaust emissions.\nS2: However, the electricity to charge them may come from fossil fuel sources.", cr_opts, 3, "Sentence Co-relationship", "Limits/adds nuance to the broad environmental claim — qualifies S1.", directions=cr_dir),
        make_q(PID, 94, "Sentence Co-relationship", "S1: Mount Everest is the tallest peak in the world.\nS2: K2 in the Karakoram Range is taller than Mount Everest.", cr_opts, 0, "Sentence Co-relationship", "Direct logical contradiction of S1.", directions=cr_dir),
        make_q(PID, 95, "Sentence Co-relationship", "S1: True knowledge is true power.\nS2: A little knowledge however is a dangerous thing.", cr_opts, 3, "Sentence Co-relationship", "'However' restricts/qualifies S1 to full ('true') knowledge vs partial knowledge.", directions=cr_dir),
        make_q(PID, 96, "Sentence Co-relationship", "S1: Slow and steady wins the race.\nS2: Haste makes waste.", cr_opts, 2, "Sentence Co-relationship", "Both proverbs reinforce/confirm the same wisdom.", directions=cr_dir),
        make_q(PID, 97, "Sentence Co-relationship", "S1: Many hands make light work.\nS2: Too many cooks spoil the broth.", cr_opts, 0, "Sentence Co-relationship", "Opposite proverbial claims (contradicts / contrasts — standard key favours 'contradicts' or 'contrasts').", directions=cr_dir),
        make_q(PID, 98, "Sentence Co-relationship", "S1: The new laptop model is very desirable.\nS2: The battery life of the laptop could be better.", cr_opts, 3, "Sentence Co-relationship", "Adds a limiting caveat — qualifies S1.", directions=cr_dir),
        make_q(PID, 99, "Sentence Co-relationship", "S1: Research shows exercise improves mood.\nS2: A 2022 study links daily walks to reduced depression.", cr_opts, 2, "Sentence Co-relationship", "Specific study confirms S1.", directions=cr_dir),
        make_q(PID, 100, "Sentence Co-relationship", "S1: Some people doubt that God exists.\nS2: Belief in the existence of God is universal.", cr_opts, 0, "Sentence Co-relationship", "'Universal' directly contradicts 'some people doubt'.", directions=cr_dir),
    ]

    # 11. Match List I with List II (Q101-110)
    mt_dir = "Match List I with List II using the code A-B-C-D."
    mt = [
        make_q(PID, 101, "Match the Following", "I: A. Fortuitous, B. Fortitudinous, C. Formidable, D. Forlorn | II: 1. Exhibiting exceptional bravery, 2. Daunting, 3. Sad and solitary, 4. Happening by chance", ["3 2 1 4", "4 1 2 3", "4 2 1 3", "3 1 2 4"], 1, "Matching List", "Fortuitous=4, Fortitudinous=1, Formidable=2, Forlorn=3 → 4 1 2 3.", directions=mt_dir),
        make_q(PID, 102, "Match the Following", "I: A. Tautological, B. Ontological, C. Epistemological, D. Epidemiological | II: 1. Related to knowledge, 2. Repetitious, 3. Related to diseases, 4. Related to existence", ["3 1 4 2", "3 4 1 2", "2 4 1 3", "2 1 4 3"], 2, "Matching List", "Tautological=2, Ontological=4, Epistemological=1, Epidemiological=3 → 2 4 1 3.", directions=mt_dir),
        make_q(PID, 103, "Match the Following", "I: A. Epitaph, B. Epistle, C. Epithet, D. Epigram | II: 1. Words written about a dead person, 2. An adjective to describe character or characteristic, 3. A short phrase expressing an idea in a clever way, 4. A formal letter", ["1 4 2 3", "1 2 4 3", "3 4 2 1", "3 2 4 1"], 0, "Matching List", "Epitaph=1, Epistle=4, Epithet=2, Epigram=3 → 1 4 2 3.", directions=mt_dir),
        make_q(PID, 104, "Match the Following", "I: A. Nihilism, B. Fatalism, C. Hedonism, D. Egoism | II: 1. The belief that pleasure is the most important thing in life, 2. The fact of accepting that you cannot prevent something from happening, 3. The fact of thinking that you are better or more important than anyone else, 4. The denial of all reality", ["3 1 2 4", "4 2 1 3", "4 1 2 3", "3 2 1 4"], 1, "Matching List", "Nihilism=4, Fatalism=2, Hedonism=1, Egoism=3 → 4 2 1 3.", directions=mt_dir),
        make_q(PID, 105, "Match the Following", "I: A. Blizzard, B. Tornado, C. Thunderstorm, D. Typhoons | II: 1. Tropical cyclones over the western Pacific Ocean, 2. A storm with thunder and lightning, and usually heavy rain, 3. Severe snowstorm with strong winds, 4. A violently rotating destructive column of air that extends from a thunderstorm to the ground", ["3 4 2 1", "1 2 4 3", "3 2 4 1", "1 4 2 3"], 0, "Matching List", "Blizzard=3, Tornado=4, Thunderstorm=2, Typhoons=1 → 3 4 2 1.", directions=mt_dir),
        make_q(PID, 106, "Match the Following", "I: A. Implication, B. Complication, C. Supplication, D. Application | II: 1. The act of communicating with / praying to a deity, 2. A verbal or written request for an official purpose, 3. A meaning not clearly stated but which can be inferred, 4. A situation or condition that is complex or confused", ["3 1 4 2", "2 4 1 3", "3 4 1 2", "2 1 4 3"], 2, "Matching List", "Implication=3, Complication=4, Supplication=1, Application=2 → 3 4 1 2.", directions=mt_dir),
        make_q(PID, 107, "Match the Following", "I: A. Ascribe, B. Prescribe, C. Proscribe, D. Inscribe | II: 1. Associate ownership or authorship with, 2. Carve, cut or etch into a material or surface, 3. Lay down a rule, 4. Officially forbid", ["1 3 4 2", "2 4 3 1", "1 4 3 2", "2 3 4 1"], 0, "Matching List", "Ascribe=1, Prescribe=3, Proscribe=4, Inscribe=2 → 1 3 4 2.", directions=mt_dir),
        make_q(PID, 108, "Match the Following", "I: A. Pragmatist, B. Promethean, C. Promontory, D. Prolix | II: 1. Using too many words, 2. Daringly original and creative, 3. A headland that juts into a large water body, 4. A person concerned with practical matters", ["4 2 3 1", "4 3 2 1", "1 3 2 4", "1 2 3 4"], 0, "Matching List", "Pragmatist=4, Promethean=2, Promontory=3, Prolix=1 → 4 2 3 1.", directions=mt_dir),
        make_q(PID, 109, "Match the Following", "I: A. Bequeath, B. Mortgage, C. Endowment, D. Lease | II: 1. To pledge property as a security, 2. To leave property for beneficiary via a will, 3. Agreement for use of property against rent, 4. To grant funds for running a socially-beneficial institution", ["2 4 1 3", "2 1 4 3", "3 1 4 2", "3 4 1 2"], 1, "Matching List", "Bequeath=2, Mortgage=1, Endowment=4, Lease=3 → 2 1 4 3.", directions=mt_dir),
        make_q(PID, 110, "Match the Following", "I: A. Incensed, B. Incendiary, C. Incautious, D. Incandescent | II: 1. Designed to cause fires, 2. Unmindful of potential risks, 3. Giving out light when heated, 4. Enraged", ["4 2 1 3", "4 1 2 3", "3 2 1 4", "3 1 2 4"], 1, "Matching List", "Incensed=4, Incendiary=1, Incautious=2, Incandescent=3 → 4 1 2 3.", directions=mt_dir),
    ]

    # 12. Spotting Errors (Q111-115)
    err_dir = "Identify which part (a), (b), or (c) has an error; else (d) No error."
    errors = [
        make_q(PID, 111, "Spotting Errors", "Today she was an accomplished (a) / singer because she had trained (b) / under an acclaimed guru in her youth. (c) / No error. (d)",
               ["Today she was an accomplished", "singer because she had trained", "under an acclaimed guru in her youth.", "No error."], 0, "Error Spotting", "'Today' calls for present tense: 'Today she is an accomplished'.", directions=err_dir),
        make_q(PID, 112, "Spotting Errors", "Either my brothers (a) / or my friend (b) / are coming to receive me at the airport. (c) / No error. (d)",
               ["Either my brothers", "or my friend", "are coming to receive me at the airport.", "No error."], 2, "Error Spotting", "Proximity rule: singular 'my friend' takes 'is coming'.", directions=err_dir),
        make_q(PID, 113, "Spotting Errors", "The pair of trousers (a) / you bought for me (b) / do not fit me. (c) / No error. (d)",
               ["The pair of trousers", "you bought for me", "do not fit me.", "No error."], 2, "Error Spotting", "Singular head noun 'The pair' takes 'does not fit me'.", directions=err_dir),
        make_q(PID, 114, "Spotting Errors", "Paridhi knew she still had to buy the groceries (a) / pick up dry-cleaning (b) / and prepare the presentation for the next day's meeting. (c) / No error. (d)",
               ["Paridhi knew she still had to buy the groceries", "pick up dry-cleaning", "and prepare the presentation for the next day's meeting.", "No error."], 1, "Error Spotting", "Needs article 'the dry-cleaning' (parallel with 'the groceries', 'the presentation').", directions=err_dir),
        make_q(PID, 115, "Spotting Errors", "The spectators (a) / thronged the stadium to watch (b) / favourite star perform. (c) / No error. (d)",
               ["The spectators", "thronged the stadium to watch", "favourite star perform.", "No error."], 2, "Error Spotting", "Missing possessive determiner: 'their favourite star perform'.", directions=err_dir),
    ]

    # 13. Reading Comprehension (Q116-120)
    rc_p = (
        "Urban areas face an immanent conflict between automobiles and cities, causing air pollution (claiming millions "
        "of lives) and congestion costs (rising time and petrol use). Another cost is psychological: deprivation of "
        "contact with nature—an \"asphalt complex\". Harvard biologist E.O. Wilson's \"biophilia hypothesis\" argues "
        "that humans have an innate need for nature and deprivation reduces well-being. Psychologists term this "
        "\"ecopsychology\"; leader Theodore Roszak cites a Pennsylvania hospital study where patients overlooking gardens "
        "(grass, trees, flowers, birds) recovered faster than those overlooking a parking lot."
    )
    rc = [
        make_q(PID, 116, "Reading Comprehension", "The \"asphalt complex\" refers to:",
               ["The inability of city dwellers to connect with nature", "The complexity of urban life and air pollution", "The causality between urban pollution and automobiles", "The air pollution that results from the construction of asphalt roads"], 0, "Reading Comprehension", "Defined as 'deprivation of contact with nature'.", passage=rc_p, passage_title="Passage (Q116–120) — Source Summary"),
        make_q(PID, 117, "Reading Comprehension", "The passage draws attention to which one among the following?",
               ["The need to build more and better roads", "The need for ecologists to learn from psychologists", "The need to ban cars in cities", "The need to remain close to nature even within our cities"], 3, "Reading Comprehension", "Highlights innate need for contact with nature and faster recovery near gardens.", passage=rc_p, passage_title="Passage (Q116–120) — Source Summary"),
        make_q(PID, 118, "Reading Comprehension", "The \"biophilia hypothesis\":",
               ["Argues that psychological disorders are caused by biological organisms", "Is the design of a biological experiment which studies families that live in cities", "Formulates that separation from nature leads to infelicitous mental states", "Describes a philosophy that studies humans in relation to natural phenomena"], 2, "Reading Comprehension", "Deprivation from nature reduces human well-being.", passage=rc_p, passage_title="Passage (Q116–120) — Source Summary"),
        make_q(PID, 119, "Reading Comprehension", "Which one of the following includes the most appropriate and relevant set of keywords that match the concept of 'ecopsychology', as given in the passage?",
               ["Wilson, automobile and city, deprivation of nature", "Urban dwellers, ecologists, trees and flowers", "Roszak, Pennsylvania, nature-induced recovery of patients", "Well-being denial, human need, \"asphalt complex\""], 2, "Reading Comprehension", "Roszak, Pennsylvania hospital study, and nature-induced recovery directly illustrate ecopsychology.", passage=rc_p, passage_title="Passage (Q116–120) — Source Summary"),
        make_q(PID, 120, "Reading Comprehension", "In this passage, the word 'immanent' is closest in meaning to:",
               ["Inevitable", "Intentional", "Serendipitous", "Inherent"], 3, "Reading Comprehension", "'Immanent' = inherent / operating within.", passage=rc_p, passage_title="Passage (Q116–120) — Source Summary"),
    ]

    write_paper(
        PID,
        "CDS English Paper Set 9 — 120 Questions",
        "Full 120-question CDS English paper (Paired Words, Synonyms, Meanings, Ordering, Idioms, Antonyms, Match, Errors, RC)",
        "25–27",
        [
            ("Paired Words", pw),
            ("Synonyms", syns),
            ("Word Meanings", wm),
            ("Ordering of Sentences", oos),
            ("Idioms and Phrases", idioms),
            ("Antonyms", ants),
            ("Word Classes", pos),
            ("Prepositions and Determiners", preps),
            ("Similar Sounding Words", ssw),
            ("Sentence Co-relationship", cr),
            ("Match the Following", mt),
            ("Spotting Errors", errors),
            ("Reading Comprehension", rc),
        ],
    )


if __name__ == "__main__":
    build()
