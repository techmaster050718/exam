"""Paper 3 (Pages 7-9): CDS (I) 2022 — English (Q1-Q120)."""

from common import make_q, write_paper

PID = "latest-cds-i-2022-english"


def build():
    # 1. Spotting Errors (Q1-10)
    err_dir = "Identify the error part (a), (b), or (c); select (d) for No error."
    errors = [
        make_q(PID, 1, "Spotting Errors", "This task is being undertaken (a) / for the benefit of young people in needed (b) / at the instance of the Chief of the Group. (c) / No error (d)",
               ["This task is being undertaken", "for the benefit of young people in needed", "at the instance of the Chief of the Group.", "No error"], 1, "Error Spotting",
               "Idiom is 'in need' (noun), not 'in needed'.", directions=err_dir),
        make_q(PID, 2, "Spotting Errors", "If I am (a) / the principal of the school (b) / I would abolish all examinations. (c) / No error (d)",
               ["If I am", "the principal of the school", "I would abolish all examinations.", "No error"], 0, "Error Spotting",
               "Unreal present conditional (Type 2) requires subjunctive 'If I were'.", directions=err_dir),
        make_q(PID, 3, "Spotting Errors", "My mother is thinking (a) / that I should (b) / stop drinking. (c) / No error (d)",
               ["My mother is thinking", "that I should", "stop drinking.", "No error"], 0, "Error Spotting",
               "Stative opinion verb 'think' takes simple present: 'My mother thinks'.", directions=err_dir),
        make_q(PID, 4, "Spotting Errors", "The students have (a) / a good time (b) / in the class today. (c) / No error (d)",
               ["The students have", "a good time", "in the class today.", "No error"], 0, "Error Spotting",
               "Ongoing experience right now requires continuous tense: 'are having a good time'.", directions=err_dir),
        make_q(PID, 5, "Spotting Errors", "More than thirty lakh people (a) / were inoculated against COVID-19 (b) / on March 15th. (c) / No error (d)",
               ["More than thirty lakh people", "were inoculated against COVID-19", "on March 15th.", "No error"], 3, "Error Spotting",
               "Grammatically correct.", directions=err_dir),
        make_q(PID, 6, "Spotting Errors", "LIC was found (a) / on September 1, 1956 (b) / via the Life Insurance Corporation Act. (c) / No error (d)",
               ["LIC was found", "on September 1, 1956", "via the Life Insurance Corporation Act.", "No error"], 0, "Error Spotting",
               "Past participle of 'found' (establish) is 'founded': 'LIC was founded'.", directions=err_dir),
        make_q(PID, 7, "Spotting Errors", "Full many a flower (a) / are born (b) / to blush unseen. (c) / No error (d)",
               ["Full many a flower", "are born", "to blush unseen.", "No error"], 1, "Error Spotting",
               "'Many a + singular noun' takes a singular verb: 'is born'.", directions=err_dir),
        make_q(PID, 8, "Spotting Errors", "I shall be glad to help (a) / every one of my boys (b) / in their studies. (c) / No error (d)",
               ["I shall be glad to help", "every one of my boys", "in their studies.", "No error"], 2, "Error Spotting",
               "Traditional CDS grammar matches singular 'every one of my boys' with 'in his studies'.", directions=err_dir),
        make_q(PID, 9, "Spotting Errors", "Most heart attacks (a) / involve discomfort (b) / in the centre or left side of the chest. (c) / No error (d)",
               ["Most heart attacks", "involve discomfort", "in the centre or left side of the chest.", "No error"], 3, "Error Spotting",
               "Grammatically correct.", directions=err_dir),
        make_q(PID, 10, "Spotting Errors", "For most food park (a) / marketing initiatives are restricted to (b) / a few hundred kilometres. (c) / No error (d)",
               ["For most food park", "marketing initiatives are restricted to", "a few hundred kilometres.", "No error"], 0, "Error Spotting",
               "Needs plural noun 'most food parks' (or 'most food-park marketing initiatives' — standard CDS key marks part (a)).", directions=err_dir),
    ]

    # 2. Fill in the Blanks (Q11-20)
    fib_dir = "Select the most appropriate word/phrase."
    fib = [
        make_q(PID, 11, "Fill in the Blanks", "Fifteen years __________, Elizabeth left her career and moved to India with her spouse.",
               ["ago", "before", "since", "behind"], 0, "Fill in the Blanks",
               "Simple past ('left... moved') with time elapsed from present uses 'ago'.", directions=fib_dir),
        make_q(PID, 12, "Fill in the Blanks", "The Government has __________ into a specific agreement with a charitable trust to provide medicines to poor patients.",
               ["enter", "entered", "entering", "been entered"], 1, "Fill in the Blanks",
               "Active present perfect: 'has entered into'.", directions=fib_dir),
        make_q(PID, 13, "Fill in the Blanks", "Whatever __________, please keep calm.",
               ["has happened", "is happening", "has been happening", "happens"], 3, "Fill in the Blanks",
               "General/future advice uses simple present: 'Whatever happens, please keep calm.'", directions=fib_dir),
        make_q(PID, 14, "Fill in the Blanks", "__________ road we take, we shall be late.",
               ["Whatever", "What", "Whichever", "Which"], 2, "Determiners",
               "'Whichever' is used for choosing from a limited set of options (roads).", directions=fib_dir),
        make_q(PID, 15, "Fill in the Blanks", "The news is __________ good to be true.",
               ["so", "too", "very", "enough"], 1, "Fill in the Blanks",
               "Fixed structure: 'too + adjective + to + infinitive'.", directions=fib_dir),
        make_q(PID, 16, "Fill in the Blanks", "There is nothing __________ than a busy life.",
               ["good", "easier", "best", "better"], 3, "Adjectives",
               "Comparative of 'good' before 'than' is 'better'.", directions=fib_dir),
        make_q(PID, 17, "Fill in the Blanks", "I wish I __________ young again.",
               ["were", "was", "had been", "have been"], 0, "Subjunctive",
               "Hypothetical wish uses subjunctive 'were'.", directions=fib_dir),
        make_q(PID, 18, "Fill in the Blanks", "He must work very hard and make up __________ lost time.",
               ["with", "for", "during", "again"], 1, "Phrasal Verbs",
               "'Make up for' = compensate for.", directions=fib_dir),
        make_q(PID, 19, "Fill in the Blanks", "Your attempt can hardly be called successful, for it __________ had no good results.",
               ["have", "did", "didn't", "has"], 3, "Subject-Verb Agreement",
               "Singular subject 'it' + past participle 'had' → 'has had'.", directions=fib_dir),
        make_q(PID, 20, "Fill in the Blanks", "As per the existing market rate, twelve dozen __________ one hundred rupees.",
               ["costs", "cost", "costed", "is costing"], 1, "Subject-Verb Agreement",
               "'Twelve dozen' refers to countable items (plural subject in standard CDS key) → 'cost'.", directions=fib_dir),
    ]

    # 3. Idioms and Phrases (Q21-30)
    idiom_dir = "Choose the most appropriate meaning."
    idioms = [
        make_q(PID, 21, "Idioms and Phrases", "Be out for the count",
               ["Sleeping deeply", "Counting money carefully", "To count each step one takes", "To be very happy"], 0, "Idioms & Phrases",
               "In a deep sleep or unconscious.", directions=idiom_dir),
        make_q(PID, 22, "Idioms and Phrases", "Go by the book",
               ["To buy a book of one's choice", "To understand the book", "To follow someone who reads books", "To follow rules exactly"], 3, "Idioms & Phrases",
               "To act strictly according to official rules.", directions=idiom_dir),
        make_q(PID, 23, "Idioms and Phrases", "Double-talk",
               ["Interfering while someone is talking", "Speaking with double meaning", "Speaking to confuse people and avoid truth", "Talking repeatedly and annoying people"], 2, "Idioms & Phrases",
               "Deliberately ambiguous or deceptive speech to avoid truth.", directions=idiom_dir),
        make_q(PID, 24, "Idioms and Phrases", "At somebody's elbow",
               ["To be dominated by someone", "To be near someone in order to help", "To be kept in house", "To make people important"], 1, "Idioms & Phrases",
               "Close beside someone, ready to assist.", directions=idiom_dir),
        make_q(PID, 25, "Idioms and Phrases", "Treading on eggshells",
               ["Taking care of eggs to save the lives of young chicks", "Intending to grow very fast", "Making best bets in one's trade", "To be careful in speech and actions"], 3, "Idioms & Phrases",
               "Being very cautious not to upset or offend someone.", directions=idiom_dir),
        make_q(PID, 26, "Idioms and Phrases", "Everyone and his brother",
               ["An individual and all his relatives", "To think about universal brotherhood", "A large number of people", "To treat people as relatives"], 2, "Idioms & Phrases",
               "A huge crowd / almost everybody.", directions=idiom_dir),
        make_q(PID, 27, "Idioms and Phrases", "Feet of clay",
               ["Very soft feet", "Difficulty in running", "Slow in actions", "Hidden faults"], 3, "Idioms & Phrases",
               "A fundamental weakness or hidden flaw in someone admired.", directions=idiom_dir),
        make_q(PID, 28, "Idioms and Phrases", "Feel the pinch",
               ["Being hurt and wounded by someone", "To remain silent on injustice", "Having financial problems all of a sudden", "Feeling disappointment"], 2, "Idioms & Phrases",
               "Experience financial hardship.", directions=idiom_dir),
        make_q(PID, 29, "Idioms and Phrases", "The feathers fly",
               ["To add more success to one's career", "To fight and argue a lot", "To lead a carefree life", "To get into a romantic relationship"], 1, "Idioms & Phrases",
               "To engage in a fierce quarrel or fight.", directions=idiom_dir),
        make_q(PID, 30, "Idioms and Phrases", "A foregone conclusion",
               ["A generous gift", "A confusing idea", "An obvious speculation", "An inevitable result"], 3, "Idioms & Phrases",
               "A result that is certain/inevitable before it happens.", directions=idiom_dir),
    ]

    # 4. Ordering of Words (Q31-40)
    oow_dir = "Rearrange jumbled parts P, Q, R, S into a meaningful sentence."
    oow = [
        make_q(PID, 31, "Ordering of Words", "(P) as soon as / (Q) the government was pressed to do / (R) something for the poor / (S) the session commenced",
               ["QRSP", "RQPS", "PSQR", "SQRP"], 0, "Sentence Rearrangement",
               "Q (pressed to do) → R (something for the poor) → S? Wait: 'the government was pressed to do something for the poor as soon as the session commenced' = QRPS (note PDF options: a QRSP, b RQPS, c PSQR, d SQRP -> PSQR = 'as soon as the session commenced the government was pressed to do something for the poor'!).",
               directions=oow_dir),
        make_q(PID, 32, "Ordering of Words", "(P) they do not come within my subject / (Q) lightly esteemed by me / (R) if I don't speak to them, it's because / (S) and not because they are",
               ["SPRQ", "QRPS", "RSPQ", "RPSQ"], 3, "Sentence Rearrangement",
               "R (it's because) → P (they do not come within my subject) → S (and not because they are) → Q (lightly esteemed by me).", directions=oow_dir),
        make_q(PID, 33, "Ordering of Words", "(P) no magnanimous victor / (Q) the fortune of war had / (R) put in his power so cruelly / (S) would treat those whom",
               ["PQRS", "PSQR", "SQRP", "RPQS"], 1, "Sentence Rearrangement",
               "P → S (would treat those whom) → Q (fortune of war had) → R (put in his power so cruelly).", directions=oow_dir),
        make_q(PID, 34, "Ordering of Words", "(P) call in question / (Q) whatever else one may say of him / (R) no one dare / (S) his honesty of purpose",
               ["QSPR", "SPRQ", "QRPS", "PQRS"], 2, "Sentence Rearrangement",
               "Q → R (no one dare) → P (call in question) → S (his honesty of purpose).", directions=oow_dir),
        make_q(PID, 35, "Ordering of Words", "(P) has become / (Q) ever since the COVID-19 pandemic began, / (R) a fixture of everyday life / (S) calibrating disease-related risk",
               ["QSPR", "SRQP", "PQRS", "QPRS"], 0, "Sentence Rearrangement",
               "Q → S (calibrating disease-related risk) → P (has become) → R (a fixture of everyday life).", directions=oow_dir),
        make_q(PID, 36, "Ordering of Words", "(P) late sixties / (Q) he still enjoys vigorous / (R) he is in his / (S) health; although",
               ["QPRS", "SPRQ", "QSRP", "PQRS"], 2, "Sentence Rearrangement",
               "Q (enjoys vigorous) → S (health; although) → R (he is in his) → P (late sixties).", directions=oow_dir),
        make_q(PID, 37, "Ordering of Words", "(P) inviting as the retort of abuse / (Q) nothing is so easy and / (R) and sarcasm but it is a paltry / (S) and an unprofitable contest",
               ["QRSP", "RSPQ", "QRPS", "QPRS"], 3, "Sentence Rearrangement",
               "Q (nothing is so easy and) → P (inviting as the retort of abuse) → R (and sarcasm but it is a paltry) → S (and an unprofitable contest).", directions=oow_dir),
        make_q(PID, 38, "Ordering of Words", "(P) introduces antithetical ideas / (Q) an epigram is a brief and / (R) pointed saying that frequently / (S) that cause one to think afresh",
               ["PQRS", "QRPS", "SQRP", "QPRS"], 1, "Sentence Rearrangement",
               "Q → R (pointed saying that frequently) → P (introduces antithetical ideas) → S (that cause one to think afresh).", directions=oow_dir),
        make_q(PID, 39, "Ordering of Words", "(P) of antithesis whereby two / (Q) predicted at once / (R) oxymoron is a special form / (S) contradictory qualities are",
               ["PQRS", "PRQS", "RPSQ", "SPRQ"], 2, "Sentence Rearrangement",
               "R (special form) → P (of antithesis whereby two) → S (contradictory qualities are) → Q (predicted at once). (Standard rhetorical phrasing: 'predicated'.)", directions=oow_dir),
        make_q(PID, 40, "Ordering of Words", "(P) and marble; they thus mock him / (Q) people talk of memorials to / (R) him in statues of bronze / (S) and belie his message",
               ["QRSP", "PQRS", "QRPS", "RQSP"], 2, "Sentence Rearrangement",
               "Q → R (statues of bronze) → P (and marble; they thus mock him) → S (and belie his message).", directions=oow_dir),
    ]
    # Wait! Fix Q31 answer index! 'PSQR' is index 2! Let's fix it right here:
    oow[0] = make_q(PID, 31, "Ordering of Words", "(P) as soon as / (Q) the government was pressed to do / (R) something for the poor / (S) the session commenced",
                    ["QRSP", "RQPS", "PSQR", "SQRP"], 2, "Sentence Rearrangement",
                    "P (as soon as) → S (the session commenced) → Q (the government was pressed to do) → R (something for the poor).", directions=oow_dir)

    # 5. Ordering of Sentences (Q41-50)
    oos_dir = "Order P, Q, R, S between fixed sentences S1 and S6."
    oos = [
        make_q(PID, 41, "Ordering of Sentences",
               "S1: Hunger and malnutrition are outcomes of food insecurity or the inability to access adequate food and nutrition.\n"
               "P: In 2001-03, every fifth Indian was found to be undernourished.\n"
               "Q: The rate of decline in the proportion of the undernourished through the 1990s was much slower in comparison to the decline in poverty headcount ratio.\n"
               "R: Hunger-related poverty remains one of the major deprivations in India.\n"
               "S: In fact, the proportion of undernourished people remained stagnant at 21% in the second half of 1990s, and the number actually increased.\n"
               "S6: It is most likely that India is going to miss the Millennium Development Goal in this regard.",
               ["RPQS", "RQPS", "SRPQ", "QPRS"], 1, "Para Jumbles",
               "R (major deprivation in India) → Q (rate of decline in 1990s slower) → P (2001-03, every fifth Indian) → S (stagnant at 21% in late 1990s). Note RQPS is standard key (or RPQS).", directions=oos_dir),
        make_q(PID, 42, "Ordering of Sentences",
               "S1: The Indian Meteorological Department (IMD) was established in 1975.\n"
               "P: The Meteorological Department is perhaps also burdened with the most critical form of soothsaying i.e., forecasting the monsoon.\n"
               "Q: The Crop Yield Formation Unit of the department has developed statistical models using correlation and regression techniques.\n"
               "R: The IMD issued the first operational long range forecast of seasonal south-west monsoon rainfall in India in 1986.\n"
               "S: It is the natural meteorological service and the principal agency in all matters related to meteorology.\n"
               "S6: These predictions have an effect on the Indian economy that belies any belief that the economy of our country is not solely dependent on agriculture and the rains that feed it.",
               ["RSPQ", "SRQP", "SQRP", "PQRS"], 1, "Para Jumbles",
               "S (defines IMD; note PDF printed 1975 instead of historical 1875) → R (first forecast in 1986) → Q (statistical models) → P (forecasting the monsoon → 'These predictions' in S6).", directions=oos_dir),
        make_q(PID, 43, "Ordering of Sentences",
               "S1: Let us posit two questions : one, what ails our parliamentary system ?\n"
               "P: To search for an answer, we begin with Rudolf's observation that the parliamentary life has deteriorated in India.\n"
               "Q: Two, how democratic is our democracy ?\n"
               "R: For a system to survive, grow and prosper, it needs to be supported by a democratic political culture.\n"
               "S: There is an organic connectivity between a parliamentary system and parliamentary democracy.\n"
               "S6: Given the current political scenario, it appears that India has yet to develop a strong parliamentary culture.",
               ["QRPS", "SPRQ", "PQRS", "QPRS"], 3, "Para Jumbles",
               "Q (second question 'Two,...') → P (to search for an answer...) → R (democratic political culture) → S (organic connectivity → S6).", directions=oos_dir),
        make_q(PID, 44, "Ordering of Sentences",
               "S1: People of every country think very highly of themselves and consider their country the best or the greatest.\n"
               "P: And discard what is bad.\n"
               "Q: No country can be absolutely good, just as no man can be thoroughly good.\n"
               "R: One must cultivate the ability to discern the good from the bad.\n"
               "S: We have to keep what is good.\n"
               "S6: We should accept whatever good we may find in other countries.",
               ["QPRS", "SPQR", "QRSP", "PQRS"], 2, "Para Jumbles",
               "Q (no country is absolutely good) → R (discern good from bad) → S (keep what is good) → P (and discard what is bad).", directions=oos_dir),
        make_q(PID, 45, "Ordering of Sentences",
               "S1: Poverty is wrongly considered an evil.\n"
               "P: Most of the great men on Earth are those who have sprung from the ranks of the poor.\n"
               "Q: The home of poverty, free from care and social envy, is characterised by love and unity among its members.\n"
               "R: The children of rich men are not so fortunate as those of poor men.\n"
               "S: The poor lead a happier life than the rich.\n"
               "S6: To abolish poverty would be to destroy the soil upon which mankind produces the virtues conducive to higher civilisation.",
               ["QPRS", "SRQP", "SPQR", "QRPS"], 1, "Para Jumbles",
               "S (poor lead a happier life) → R (children of rich not so fortunate) → Q (home of poverty... love and unity) → P (most great men sprung from poor → S6).", directions=oos_dir),
        make_q(PID, 46, "Ordering of Sentences",
               "S1: 'All work and no play makes Jack a dull boy' — There is a lot of truth in this proverb.\n"
               "P: Then, they can go back to their books, refreshed.\n"
               "Q: Games provide the best form of recreation in schools.\n"
               "R: Unless pupils enjoy some sort of recreation, they become dull and their reading suffers as a consequence.\n"
               "S: Pupils should play for an hour or two.\n"
               "S6: Games provide recreation for the pupils, and also make their bodies strong.",
               ["RQSP", "PQRS", "PRSQ", "QPRS"], 0, "Para Jumbles",
               "R (unless pupils enjoy recreation) → Q (games provide best recreation) → S (pupils should play) → P (then go back refreshed).", directions=oos_dir),
        make_q(PID, 47, "Ordering of Sentences",
               "S1: Sometimes we have to put up with something irksome or unpleasant.\n"
               "P: Suppose we shift into a house near a factory which keeps going all day.\n"
               "Q: As time goes by, we are able to adapt ourselves to it so that it becomes a part of our life.\n"
               "R: Thus, we can get used to anything.\n"
               "S: At first, the noise of the machinery makes it impossible for us to sleep at night.\n"
               "S6: But we find ourselves getting accustomed to it in due course of time.",
               ["QPSR", "PQRS", "QRPS", "SRQP"], 1, "Para Jumbles",
               "Standard UPSC options printed QPSR / PQRS / QRPS / SRQP; intended logical sequence is P-S-Q-R (among the given options, PQRS starts with P and ends with R — flagged for review).",
               review_required=True, review_reason="Optimal order is PSQR, which is not listed in the printed options; PQRS is nearest.", directions=oos_dir),
        make_q(PID, 48, "Ordering of Sentences",
               "S1: A large city is the best school for studying life.\n"
               "P: If we live in a city for a year or two, we will be able to acquire a good knowledge of life.\n"
               "Q: In a large city we encounter different types of persons.\n"
               "R: The rich and the poor, the proud and the humble, the deceitful and the innocent, the rough and the gentle.\n"
               "S: The various facets of life can be found reflected in a large city.\n"
               "S6: Thus a city can teach us many aspects of life.",
               ["PQSR", "SRPQ", "QPSR", "QRSP"], 3, "Para Jumbles",
               "Q (different types of persons) → R (the rich and the poor...) → S (various facets reflected) → P (live in a city for a year or two → S6).", directions=oos_dir),
        make_q(PID, 49, "Ordering of Sentences",
               "S1: Great talkers are never great doers.\n"
               "P: Rather they serve themselves and never the community.\n"
               "Q: But when the time for action comes, they keep themselves away.\n"
               "R: We come across people who are eloquent over great things.\n"
               "S: Many who deliver wonderful speeches about their own greatness, do no valuable service to the country.\n"
               "S6: Those who do nothing are usually the most talkative.",
               ["PRSQ", "RQSP", "RSQP", "PQRS"], 1, "Para Jumbles",
               "R (eloquent over great things) → Q (but when time for action comes...) → S (deliver speeches... do no service) → P (rather they serve themselves).", directions=oos_dir),
        make_q(PID, 50, "Ordering of Sentences",
               "S1: Leisure is perhaps as important as work.\n"
               "P: And we feel very tired.\n"
               "Q: Unless we have some break, we cannot carry on and our health may suffer.\n"
               "R: Sometimes we work continuously.\n"
               "S: After a little relaxation, we can work more energetically and efficiently.\n"
               "S6: We should take care to make proper use of leisure.",
               ["RQPS", "SRPQ", "QPSR", "RPQS"], 3, "Para Jumbles",
               "R (work continuously) → P (and feel very tired) → Q (unless we have some break) → S (after a little relaxation → S6).", directions=oos_dir),
    ]

    # 6. Synonyms (Q51-60)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 51, "Synonyms", "Please use «conversational» language.",
               ["formal", "complex", "dialogical", "informal"], 3, "Synonyms",
               "'Conversational' = informal, everyday spoken style.", directions=syn_dir),
        make_q(PID, 52, "Synonyms", "My neighbour is «malicious».",
               ["generous", "affectionate", "spiteful", "magnanimous"], 2, "Synonyms",
               "'Malicious' = intending harm / spiteful.", directions=syn_dir),
        make_q(PID, 53, "Synonyms", "I was awe-inspired by his «designation».",
               ["position", "looks", "social status", "personality"], 0, "Synonyms",
               "'Designation' = official title or position.", directions=syn_dir),
        make_q(PID, 54, "Synonyms", "Words of «endearment» always touch me.",
               ["praise", "fondness", "conviction", "wisdom"], 1, "Synonyms",
               "'Endearment' = expression of love/affection/fondness.", directions=syn_dir),
        make_q(PID, 55, "Synonyms", "We should follow patience and «forbearance».",
               ["constraint", "encouragement", "restraint", "support"], 2, "Synonyms",
               "'Forbearance' = patient self-control / restraint.", directions=syn_dir),
        make_q(PID, 56, "Synonyms", "His «gibbous» looks make him different from others.",
               ["hunched", "smart", "charming", "disabled"], 0, "Synonyms",
               "'Gibbous' = humped, protuberant, or hunched.", directions=syn_dir),
        make_q(PID, 57, "Synonyms", "She «tormented» me with her detached behaviour.",
               ["threatened", "ignored", "cajoled", "distressed"], 3, "Synonyms",
               "'Tormented' = caused severe suffering/distress.", directions=syn_dir),
        make_q(PID, 58, "Synonyms", "Her «peerless» manners were noticed.",
               ["lovable", "rowdy", "irrelevant", "unequalled"], 3, "Synonyms",
               "'Peerless' = matchless / unequalled.", directions=syn_dir),
        make_q(PID, 59, "Synonyms", "He studied «mensuration» carefully.",
               ["measurement", "questions", "conclusions", "lessons"], 0, "Synonyms",
               "'Mensuration' = the branch of mathematics dealing with measurement.", directions=syn_dir),
        make_q(PID, 60, "Synonyms", "They «smothered» the fire in the building.",
               ["lighted", "surrounded", "doused", "saw"], 2, "Synonyms",
               "'Smother a fire' = extinguish/douse it.", directions=syn_dir),
    ]

    # 7. Antonyms (Q61-70)
    ant_dir = "Select the option opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 61, "Antonyms", "He «discontinued» the work due to pressure.",
               ["deputed", "resumed", "ceased", "concealed"], 1, "Antonyms",
               "Opposite of 'discontinued' is 'resumed'.", directions=ant_dir),
        make_q(PID, 62, "Antonyms", "The teacher «chided» the pupil.",
               ["admonished", "reprimanded", "commended", "reproved"], 2, "Antonyms",
               "'Chided' = scolded; opposite is 'commended' (praised).", directions=ant_dir),
        make_q(PID, 63, "Antonyms", "I «cherish» your company.",
               ["deprecate", "value", "adore", "sustain"], 0, "Antonyms",
               "'Cherish' = hold dear; opposite is 'deprecate' (express disapproval of).", directions=ant_dir),
        make_q(PID, 64, "Antonyms", "The house was full of «chaos» when I reached.",
               ["disorder", "confusion", "uniformity", "order"], 3, "Antonyms",
               "Opposite of 'chaos' is 'order'.", directions=ant_dir),
        make_q(PID, 65, "Antonyms", "We worship «celestial» beings.",
               ["utopian", "earthly", "transcendental", "ritual"], 1, "Antonyms",
               "'Celestial' = heavenly; opposite is 'earthly'.", directions=ant_dir),
        make_q(PID, 66, "Antonyms", "Mohan is quite «reticent».",
               ["garrulous", "taciturn", "reserved", "quiet"], 0, "Antonyms",
               "'Reticent' = reserved/quiet; opposite is 'garrulous' (excessively talkative).", directions=ant_dir),
        make_q(PID, 67, "Antonyms", "He was rather «childish».",
               ["infantile", "harmonious", "seasoned", "exquisite"], 2, "Antonyms",
               "'Childish' = immature; opposite is 'seasoned' (mature/experienced).", directions=ant_dir),
        make_q(PID, 68, "Antonyms", "John is a «magniloquent» person.",
               ["pompous", "turgid", "lofty", "terse"], 3, "Antonyms",
               "'Magniloquent' = lofty/pompous in speech; opposite is 'terse' (brief/concise).", directions=ant_dir),
        make_q(PID, 69, "Antonyms", "His «clandestine» affairs were suspicious.",
               ["covert", "conspicuous", "furtive", "unknown"], 1, "Antonyms",
               "'Clandestine' = secret; opposite is 'conspicuous' (clearly visible).", directions=ant_dir),
        make_q(PID, 70, "Antonyms", "Some animals live a «dormant» life.",
               ["latent", "inert", "sluggish", "active"], 3, "Antonyms",
               "'Dormant' = inactive/sleeping; opposite is 'active'.", directions=ant_dir),
    ]

    # 8. Cloze Composition (Q71-80)
    cloze_p = (
        "Bad habits such as over-eating, drinking, or smoking [71] very easy to acquire. One should fight [72] the "
        "force of habit. Even good things can be very harmful when done [73] excess. The wise man is conscious [74] "
        "his bad habits and checks them promptly. The use of tobacco has spread all [75] the world. Those who have "
        "acquired this bad habit would [76] be able to get rid of it. Alcohol, which is more common in cold countries "
        "than in warmer ones, does nobody any good and should be avoided [77] Alcohol, even if taken in small "
        "quantities, [78] to affect one's health. For the victims of alcoholism, [79] helps, but this condition cannot "
        "be cured. Symptoms of alcoholism include repeated alcohol consumption [80] related legal and health issues."
    )
    cloze_t = "Cloze Passage (Q71–80)"
    cloze = [
        make_q(PID, 71, "Cloze Composition", "Select the most appropriate word for blank [71]:",
               ["have", "are", "will", "shall"], 1, "Cloze Test", "'Bad habits... are very easy to acquire.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 72, "Cloze Composition", "Select the most appropriate word for blank [72]:",
               ["from", "for", "of", "against"], 3, "Cloze Test", "'Fight against the force of habit.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 73, "Cloze Composition", "Select the most appropriate word for blank [73]:",
               ["to", "in", "with", "as"], 1, "Cloze Test", "Fixed phrase: 'in excess'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 74, "Cloze Composition", "Select the most appropriate word for blank [74]:",
               ["about", "with regard to", "of", "with"], 2, "Cloze Test", "Fixed preposition: 'conscious of'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 75, "Cloze Composition", "Select the most appropriate word for blank [75]:",
               ["around", "of", "over", "in"], 2, "Cloze Test", "Idiom: 'all over the world'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 76, "Cloze Composition", "Select the most appropriate word for blank [76]:",
               ["barely", "scarcely", "seldom", "hardly"], 3, "Cloze Test", "'Would hardly be able to get rid of it.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 77, "Cloze Composition", "Select the most appropriate word for blank [77]:",
               ["particularly.", "altogether.", "at habitually.", "discreetly."], 1, "Cloze Test", "'Should be avoided altogether.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 78, "Cloze Composition", "Select the most appropriate word for blank [78]:",
               ["tends", "does", "levels", "denies"], 0, "Cloze Test", "'Tends to affect one's health.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 79, "Cloze Composition", "Select the most appropriate word for blank [79]:",
               ["diagnose", "challenge", "treatment", "chronic"], 2, "Cloze Test", "Noun needed as subject of 'helps': 'treatment helps'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 80, "Cloze Composition", "Select the most appropriate word for blank [80]:",
               ["serious", "despite", "meaning", "therapeutic"], 1, "Cloze Test", "'Repeated alcohol consumption despite related legal and health issues.'", passage=cloze_p, passage_title=cloze_t),
    ]

    # 9. Completion of Sentence (Q81-90)
    comp_dir = "Choose the correct alternative to complete the sentence."
    comp = [
        make_q(PID, 81, "Completion of Sentence", "I stopped seeing her",
               ["for she moved to the city.", "as long as she moved to the city.", "no sooner than she moved to the city.", "because she moved to the city."], 3, "Sentence Completion",
               "'Because' gives the direct natural reason for stopping seeing her.", directions=comp_dir),
        make_q(PID, 82, "Completion of Sentence", "He led the caravan",
               ["whenever he wanted to go.", "whichever he wanted to go.", "wherever he wanted to go.", "whomsoever he wanted to go."], 2, "Sentence Completion",
               "'Wherever' indicates place/direction.", directions=comp_dir),
        make_q(PID, 83, "Completion of Sentence", "Unless you work harder",
               ["you will succumb.", "you will pass.", "you will fail.", "you will be promoted."], 2, "Sentence Completion",
               "'Unless' = if not: 'If you do not work harder, you will fail.'", directions=comp_dir),
        make_q(PID, 84, "Completion of Sentence", "Had I the wings of a bird",
               ["I would fly away.", "I should fly away.", "I will have flown away.", "I could have flown away."], 0, "Conditionals",
               "Inverted Type 2 conditional ('If I had wings, I would fly away').", directions=comp_dir),
        make_q(PID, 85, "Completion of Sentence", "He would be happier",
               ["was he more honest.", "had he more honest.", "should he be more honest.", "were he more honest."], 3, "Conditionals",
               "Inverted subjunctive conditional: 'were he more honest'.", directions=comp_dir),
        make_q(PID, 86, "Completion of Sentence", "No sooner did I arrive at the airport",
               ["then the flight took off.", "than the flight took off.", "did the flight take off.", "than the flight shall take off."], 1, "Correlatives",
               "'No sooner... than' with consistent past tense.", directions=comp_dir),
        make_q(PID, 87, "Completion of Sentence", "I couldn't be angry with him",
               ["had I tried.", "should I try.", "if I tried.", "even I tried."], 2, "Conditionals",
               "'Even if I tried' / 'if I tried' matches Type 2 conditional with 'couldn't'.", directions=comp_dir),
        make_q(PID, 88, "Completion of Sentence", "He knows only",
               ["so much as I have told him.", "whichever I have told him.", "so far as I have told him.", "what I have told him."], 3, "Sentence Completion",
               "Natural, grammatical clause: 'only what I have told him'.", directions=comp_dir),
        make_q(PID, 89, "Completion of Sentence", "As you have made your bed",
               ["you must learn to lie.", "you must adjust with the situation.", "so you must lie on it.", "so that you can lie on it."], 2, "Proverbs",
               "Proverb: 'As you make your bed, so you must lie on it.'", directions=comp_dir),
        make_q(PID, 90, "Completion of Sentence", "The younger man has more money",
               ["then brains.", "of brains.", "than brains.", "for brains."], 2, "Comparatives",
               "Comparative conjunction is 'than' (not 'then').", directions=comp_dir),
    ]

    # 10. Prepositions and Determiners (Q91-100)
    prep_dir = "Choose the most appropriate preposition/determiner."
    preps = [
        make_q(PID, 91, "Prepositions and Determiners", "He succeeded __________ dint of perseverance and hard work.",
               ["in", "of", "by", "with"], 2, "Prepositions", "Idiom: 'by dint of' = by means of.", directions=prep_dir),
        make_q(PID, 92, "Prepositions and Determiners", "__________ his ill health, he retired from his business.",
               ["With regard to", "Due", "As", "Owing to"], 3, "Prepositions", "'Owing to' introduces a noun phrase meaning 'because of'.", directions=prep_dir),
        make_q(PID, 93, "Prepositions and Determiners", "These are the good rules to live __________.",
               ["with", "by", "off", "in"], 1, "Prepositions", "Idiom: 'live by rules'.", directions=prep_dir),
        make_q(PID, 94, "Prepositions and Determiners", "People who are averse __________ hard work do not succeed in life.",
               ["to", "with", "of", "regarding"], 0, "Prepositions", "Fixed preposition: 'averse to'.", directions=prep_dir),
        make_q(PID, 95, "Prepositions and Determiners", "A woman who always connives __________ her children to hide their faults, is their worst enemy.",
               ["with", "by", "at", "for"], 0, "Prepositions", "'Connive with someone' (to secretly cooperate); note 'connive at' means overlook a fault.", directions=prep_dir),
        make_q(PID, 96, "Prepositions and Determiners", "We travelled __________ Mr. Barthwal's car.",
               ["at", "with", "inside", "in"], 3, "Prepositions", "'In' is used with a specific person's car ('in Mr. Barthwal's car').", directions=prep_dir),
        make_q(PID, 97, "Prepositions and Determiners", "Suresh came home __________ train.",
               ["on", "with", "by", "off"], 2, "Prepositions", "Mode of transport without article uses 'by train'.", directions=prep_dir),
        make_q(PID, 98, "Prepositions and Determiners", "Few things are impossible __________ achieve with diligence and skill.",
               ["for", "to", "in", "onto"], 1, "Prepositions", "'Impossible to achieve'.", directions=prep_dir),
        make_q(PID, 99, "Prepositions and Determiners", "It is natural for everyone to aspire __________ distinction.",
               ["with", "about", "into", "for"], 3, "Prepositions", "'Aspire for/to' — here 'for' is the standard choice.", directions=prep_dir),
        make_q(PID, 100, "Prepositions and Determiners", "He is liable __________ his wife's debts.",
               ["for", "to", "with", "at"], 0, "Prepositions", "'Liable for' = legally responsible for (a debt/payment).", directions=prep_dir),
    ]

    # 11. Reading Comprehension (Q101-110)
    rc1_p = (
        "All organisms such as plants, animals, microorganisms and human beings as well as the physical surroundings "
        "interact with each other and maintain a balance in nature. All the interacting organisms in an area together "
        "with the non-living constituents of the environment form an ecosystem. Thus, an ecosystem consists of biotic "
        "components comprising living organisms and abiotic components comprising physical factors like temperature, "
        "rainfall, wind, soil and minerals. For example, if you visit a garden you will find different plants, such as "
        "grasses, trees; flower-bearing plants like rose, jasmine, sunflower; and animals like frogs, insects and birds. "
        "All these living organisms interact with each other and their growth, reproduction and other activities are "
        "affected by the abiotic components of the ecosystem. So a garden is an ecosystem. Other types of ecosystems "
        "are forests, ponds and lakes. These are natural ecosystems while gardens and crop-fields are human-made ecosystems."
    )
    rc2_p = (
        "As we discussed food and sang every song we could remember and talked incessantly, we were slowly moving deeper "
        "into the Atlantic, and we got the feeling, really, that we belonged there, and that the ships that passed on "
        "the horizon were only hurrying strangers. We were actually living on the ocean. We discovered that the birds "
        "all seemed to league up at night-time, resting on the water by the hundreds. When we came poking along, we "
        "seemed so much a part of the sea that the birds wouldn't move until we were about five yards away. Then they'd "
        "flutter off, leaving feathers floating in the water, and settle again a few yards away. The dolphins and "
        "porpoises would come up at sunset and move in among us and the birds. They'd come up very lazily under the "
        "birds, which would go up on their heels and flap their wings a bit, and then settle right down again. Two "
        "whales joined us one evening and played ring-around-rosie so close to us that Chay could have reached out an "
        "oar and tapped one. We had calculated that we had just enough rations to make England, but the easterly winds "
        "caused an agonizing reappraisal. It would have been an interesting experience, running right down like that, "
        "but we felt we must not risk other people's lives by making them search for us. We decided to accept rations "
        "from the next ship that stopped. Was it a mature decision ? This was also the time when the strain of the "
        "voyage really began to tell on us. I wrote in my log : 'I have known fear many times in my life, and indeed I "
        "have often striven to develop a situation that provided fear in both boxing and parachuting. I have never known "
        "anything like this — cannot be over tomorrow, or for many tomorrows. Somehow it is like being rubbed down with "
        "sandpaper. I honestly do not know how many storms there have been now, and each leaves us progressively weaker.' "
        "'Tonight we lie and wait. Nothing could save us if we get into difficulties. No ship could get us off these seas "
        "even if it arrived in time. We are completely in God's hands, at the mercy of the weather. All night the wind "
        "screams louder and louder, and the sound of the sea grows. We talk of many things — the night train to Scotland, "
        "the many things we've done, and slowly we are overtaken by an enormous feeling of humility and a desire to "
        "return to try and live a better life. The weather reached a climax at 0300 and then declined rapidly. Thank "
        "goodness we could not see the sea.'"
    )
    rc = [
        make_q(PID, 101, "Reading Comprehension", "The general tone of the passage is",
               ["critical.", "satirical.", "analytical.", "informational."], 3, "Reading Comprehension",
               "Explains facts about ecosystems objectively — informational tone.", passage=rc1_p, passage_title="Passage I (Q101–105)"),
        make_q(PID, 102, "Reading Comprehension", "Which of the following is a non-living constituent of the environment?",
               ["Wind", "Bacteria", "Grasses", "Frog"], 0, "Reading Comprehension",
               "Wind is listed as an abiotic (non-living) component.", passage=rc1_p, passage_title="Passage I (Q101–105)"),
        make_q(PID, 103, "Reading Comprehension", "Abiotic components of the ecosystem refer to",
               ["living organisms.", "non-living organisms.", "natural surroundings.", "physical factors."], 3, "Reading Comprehension",
               "Explicitly defined as 'physical factors like temperature, rainfall, wind, soil and minerals'.", passage=rc1_p, passage_title="Passage I (Q101–105)"),
        make_q(PID, 104, "Reading Comprehension", "Which of the following is not a natural ecosystem?",
               ["Crop-field", "Forest", "Pond", "Lake"], 0, "Reading Comprehension",
               "Gardens and crop-fields are human-made ecosystems.", passage=rc1_p, passage_title="Passage I (Q101–105)"),
        make_q(PID, 105, "Reading Comprehension", "The word 'constituent' in the passage implies",
               ["constellation.", "consternation.", "component.", "constriction."], 2, "Reading Comprehension",
               "'Constituent' = component/part.", passage=rc1_p, passage_title="Passage I (Q101–105)"),
        make_q(PID, 106, "Reading Comprehension", "\"We were actually living on the ocean,\" implies",
               ["they were homeless.", "they were on a long voyage into the Atlantic.", "they were without any source of income.", "they were fishing deep into the Atlantic for their living."], 1, "Reading Comprehension",
               "Describes their prolonged Atlantic voyage.", passage=rc2_p, passage_title="Passage II (Q106–110)"),
        make_q(PID, 107, "Reading Comprehension", "\"... the birds all seemed to league up at night-time,\" implies",
               ["left alone at night-time.", "isolated at night-time.", "get together at night-time.", "stay in groups at night-time."], 2, "Reading Comprehension",
               "'League up' means gather/get together in groups.", passage=rc2_p, passage_title="Passage II (Q106–110)"),
        make_q(PID, 108, "Reading Comprehension", "What did the author write in his log?",
               ["They faced the worst kind of fear ever experienced.", "They were excellent in boxing and parachuting.", "They faced the storms bravely.", "They starved for food."], 0, "Reading Comprehension",
               "'I have never known anything like this' — referring to fear far worse than boxing/parachuting.", passage=rc2_p, passage_title="Passage II (Q106–110)"),
        make_q(PID, 109, "Reading Comprehension", "They lost all hope of survival because",
               ["it was freezing cold.", "there was no help coming to them.", "they were facing a severe sea-storm.", "they were frightened by the whales and dolphins."], 2, "Reading Comprehension",
               "Severe sea-storm made survival seem hopeless ('Nothing could save us... No ship could get us off these seas').", passage=rc2_p, passage_title="Passage II (Q106–110)"),
        make_q(PID, 110, "Reading Comprehension", "\"We are overtaken by an enormous feeling of humility,\" implies that they",
               ["have lost faith in themselves.", "were ready to accept help from the ships around them.", "needed equipment and food to survive.", "have accepted the strength and power of nature with modesty."], 3, "Reading Comprehension",
               "Confronted with nature's overwhelming fury, they felt humbled.", passage=rc2_p, passage_title="Passage II (Q106–110)"),
    ]

    # 12. Parts of Speech (Q111-120)
    pos_dir = "Identify the part of speech of the word/phrase shown in «guillemets»."
    pos = [
        make_q(PID, 111, "Parts of Speech", "The conclusions that they came to are highly «questionable».",
               ["Noun", "Adjective", "Adverb", "Gerund"], 1, "Parts of Speech",
               "Predicate adjective describing 'conclusions'.", directions=pos_dir),
        make_q(PID, 112, "Parts of Speech", "This year marks the «quincentenary» of Columbus's voyage to America.",
               ["Noun", "Adjective", "Adverb", "Article"], 0, "Parts of Speech",
               "Preceded by 'the', 'quincentenary' (500th anniversary) is a noun.", directions=pos_dir),
        make_q(PID, 113, "Parts of Speech", "I still cherish the memories of those «far-off» days.",
               ["Preposition", "Conjunction", "Adjective", "Adverb"], 2, "Parts of Speech",
               "Modifies the noun 'days' — adjective.", directions=pos_dir),
        make_q(PID, 114, "Parts of Speech", "I don't think I'll come on Saturday. I have a lot of work to do. «Besides», I don't really like parties.",
               ["Adjective", "Adverb", "Preposition", "Conjunction"], 1, "Parts of Speech",
               "Conjunctive adverb introducing an additional reason.", directions=pos_dir),
        make_q(PID, 115, "Parts of Speech", "The «bottomline» is that we have to make a decision today.",
               ["Noun", "Pronoun", "Adverb", "Adjective"], 0, "Parts of Speech",
               "Subject noun preceded by 'The'.", directions=pos_dir),
        make_q(PID, 116, "Parts of Speech", "Try to knock that vase «over».",
               ["Preposition", "Conjunction", "Adjective", "Adverb"], 3, "Parts of Speech",
               "Adverbial particle modifying the verb 'knock' (no noun object follows 'over').", directions=pos_dir),
        make_q(PID, 117, "Parts of Speech", "I'd like an ice cream. Are you having «one» too?",
               ["Noun", "Pronoun", "Adjective", "Adverb"], 1, "Parts of Speech",
               "'One' replaces the noun phrase 'an ice cream' — pronoun.", directions=pos_dir),
        make_q(PID, 118, "Parts of Speech", "My parents lent me the money. «Otherwise», I could not have afforded the trip.",
               ["Adjective", "Adverb", "Conjunction", "Participle"], 1, "Parts of Speech",
               "Conjunctive adverb meaning 'if not'.", directions=pos_dir),
        make_q(PID, 119, "Parts of Speech", "She wrote me an «anguished» letter from her prison cell.",
               ["Noun", "Verb", "Adjective", "Adverb"], 2, "Parts of Speech",
               "Modifies the noun 'letter' — participial adjective.", directions=pos_dir),
        make_q(PID, 120, "Parts of Speech", "There is «a» visitor for you.",
               ["Relation Pronoun", "Definite Article", "Indefinite Article", "Adverb"], 2, "Parts of Speech",
               "'A' is an indefinite article.", directions=pos_dir),
    ]

    write_paper(
        PID,
        "CDS (I) 2022 — English (120 Questions)",
        "CDS Exam (I) 2022 English paper (Errors, Fillers, Idioms, Ordering, Vocab, Cloze, Completion, Preps, RC, POS)",
        "7–9",
        [
            ("Spotting Errors", errors),
            ("Fill in the Blanks", fib),
            ("Idioms and Phrases", idioms),
            ("Ordering of Words", oow),
            ("Ordering of Sentences", oos),
            ("Synonyms", syns),
            ("Antonyms", ants),
            ("Cloze Composition", cloze),
            ("Completion of Sentence", comp),
            ("Prepositions and Determiners", preps),
            ("Reading Comprehension", rc),
            ("Parts of Speech", pos),
        ],
    )


if __name__ == "__main__":
    build()
