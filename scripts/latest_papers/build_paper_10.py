"""Paper 10 (Pages 28-30): CDS (I) 2023 — English (Q1-Q120)."""

from common import make_q, write_paper

PID = "latest-cds-i-2023-english"


def build():
    # 1. Word Classes (Q1-10)
    pos_dir = "Identify the word class of the word(s) in «guillemets»."
    pos = [
        make_q(PID, 1, "Word Classes", "I like «that» boy.", ["Noun", "Demonstrative Pronoun", "Participle", "Conjunction"], 1, "Parts of Speech", "Strictly a demonstrative determiner/adjective before 'boy'; among printed options, 'Demonstrative Pronoun' is the standard choice.", directions=pos_dir),
        make_q(PID, 2, "Word Classes", "Without health there is no «happiness».", ["Noun", "Pronoun", "Adjective", "Adverb"], 0, "Parts of Speech", "'Happiness' is an abstract noun.", directions=pos_dir),
        make_q(PID, 3, "Word Classes", "You have «no» sense.", ["Noun", "Determiner", "Adverb", "Preposition"], 1, "Parts of Speech", "'No' modifies the noun 'sense' — negative determiner.", directions=pos_dir),
        make_q(PID, 4, "Word Classes", "«None» of these cars is in use.", ["Reflexive Pronoun", "Demonstrative Pronoun", "Distributive Pronoun", "Indefinite Pronoun"], 3, "Parts of Speech", "'None' is an indefinite pronoun.", directions=pos_dir),
        make_q(PID, 5, "Word Classes", "We shall «now» begin to work.", ["Adverb", "Adjective", "Conjunction", "Pronoun"], 0, "Parts of Speech", "Adverb of time.", directions=pos_dir),
        make_q(PID, 6, "Word Classes", "«Owing to» his ill health, he retired from business.", ["Conjunction", "Preposition", "Participle", "Determiner"], 1, "Parts of Speech", "Compound preposition introducing noun phrase 'his ill health'.", directions=pos_dir),
        make_q(PID, 7, "Word Classes", "My sister is just sixteen and «therefore» not eligible to vote.", ["Gerund", "Adverb", "Adjective", "Conjunction"], 1, "Parts of Speech", "Conjunctive adverb showing consequence (some traditional keys mark Conjunction; standard grammar labels 'therefore' an adverb).", directions=pos_dir),
        make_q(PID, 8, "Word Classes", "They tried «to find» fault with us.", ["Participle", "Verb", "Infinitive", "Gerund"], 2, "Parts of Speech", "'To find' is an infinitive.", directions=pos_dir),
        make_q(PID, 9, "Word Classes", "«Which» way shall we go?", ["Noun", "Gerund", "Conjunction", "Adjective"], 3, "Parts of Speech", "Interrogative adjective/determiner modifying 'way'.", directions=pos_dir),
        make_q(PID, 10, "Word Classes", "«Alas!» He is dead.", ["Determiner", "Conjunction", "Preposition", "Interjection"], 3, "Parts of Speech", "Interjection expressing sorrow.", directions=pos_dir),
    ]

    # 2. Fill in the Blanks (Q11-20)
    fib_dir = "Select the most appropriate choice for the blank."
    fib = [
        make_q(PID, 11, "Fill in the Blanks", "He was ____ speaker that I had ever heard.", ["the most eloquent", "the more eloquent", "very eloquent", "eloquent"], 0, "Adjectives", "'Ever heard' triggers the superlative: 'the most eloquent'.", directions=fib_dir),
        make_q(PID, 12, "Fill in the Blanks", "What was the name of the person to ____ you spoke on the phone?", ["who", "whom", "whose", "which"], 1, "Relative Pronouns", "Object of preposition 'to' takes 'whom'.", directions=fib_dir),
        make_q(PID, 13, "Fill in the Blanks", "Have you seen Mohan ____?", ["lately", "yesterday", "lastly", "late"], 0, "Adverbs / Tenses", "Present perfect 'Have you seen' pairs with 'lately' (recently).", directions=fib_dir),
        make_q(PID, 14, "Fill in the Blanks", "We live in ____ an old house.", ["rather", "fairly", "quite", "pretty"], 2, "Adverbs", "'Quite' precedes 'a/an': 'quite an old house' (though 'rather an old house' also occurs; 'quite' is primary standard choice).", directions=fib_dir),
        make_q(PID, 15, "Fill in the Blanks", "I'm playing tennis tomorrow unless ____.", ["it rains", "it doesn't rain", "it rained", "it may rain"], 0, "Conditionals", "'Unless' already means 'if not' — never use negative with it: 'unless it rains'.", directions=fib_dir),
        make_q(PID, 16, "Fill in the Blanks", "The ____ of the car is unknown.", ["make up", "making", "made up", "make"], 3, "Vocabulary", "'Make' (noun) = brand/manufacturer model of a car.", directions=fib_dir),
        make_q(PID, 17, "Fill in the Blanks", "He paid his debts ____ to the last penny.", ["down", "over", "full", "fully"], 0, "Idioms & Phrases", "Idiom: 'down to the last penny'.", directions=fib_dir),
        make_q(PID, 18, "Fill in the Blanks", "Developing ____ in a diverse country requires detailed planning.", ["growth", "scarcity", "poverty", "infrastructure"], 3, "Vocabulary", "Logical collocation: 'developing infrastructure'.", directions=fib_dir),
        make_q(PID, 19, "Fill in the Blanks", "____ provisions have been made to support agriculture.", ["Procurement", "Subsidized", "Adequate", "Capital"], 2, "Collocations", "'Adequate provisions have been made'.", directions=fib_dir),
        make_q(PID, 20, "Fill in the Blanks", "The ____ growth in the Indian financial markets can be attributed to a number of reforms.", ["efficiency", "phenomenal", "catastrophe", "meteor"], 1, "Vocabulary", "Adjective 'phenomenal' (remarkable) modifies 'growth'.", directions=fib_dir),
    ]

    # 3. Ordering of Chunks (Q21-30)
    oow_dir = "Rearrange the jumbled chunks P, Q, R and S."
    oow = [
        make_q(PID, 21, "Ordering of Words", "P: India has become | Q: with time | R: accounting for 25 per cent of the total available water | S: the world's largest extractor of groundwater", ["PQRS", "PRSQ", "QPSR", "QRPS"], 2, "Sentence Rearrangement", "Q (with time) → P (India has become) → S (largest extractor of groundwater) → R (accounting for 25%...).", directions=oow_dir),
        make_q(PID, 22, "Ordering of Words", "P: present existential perils | Q: all over the world | R: the extremes | S: of climate change", ["RSPQ", "PRSQ", "QPSR", "QRPS"], 0, "Sentence Rearrangement", "R → S → P → Q.", directions=oow_dir),
        make_q(PID, 23, "Ordering of Words", "P: the company forecasts | Q: aviation market amongst | R: the G20 countries | S: that India will be the fastest growing", ["RSPQ", "PSQR", "SPQR", "QRPS"], 1, "Sentence Rearrangement", "P → S → Q → R.", directions=oow_dir),
        make_q(PID, 24, "Ordering of Words", "P: near villages or herder camps | Q: shangdongs are traditional | R: stonewalls, usually built | S: trapping pits with inverted funnel-shaped", ["RSPQ", "SPQR", "PRSQ", "QSRP"], 3, "Sentence Rearrangement", "Q → S → R → P.", directions=oow_dir),
        make_q(PID, 25, "Ordering of Words", "P: several antiquities from other | Q: nations over the years | R: India has | S: brought back", ["RSPQ", "RQSP", "QRSP", "QSPR"], 0, "Sentence Rearrangement", "R → S → P → Q.", directions=oow_dir),
        make_q(PID, 26, "Ordering of Words", "P: the Aravalli hill ranges | Q: of the Yamuna river and | R: are spread out over the natural landscapes | S: the biodiversity parks", ["PRSQ", "QRSP", "SRQP", "QSPR"], 2, "Sentence Rearrangement", "S → R → Q → P.", directions=oow_dir),
        make_q(PID, 27, "Ordering of Words", "P: the family found out | Q: their mother's friends were going to | R: that some of | S: Poland in a car", ["PRQS", "QSPR", "SPRQ", "RQSP"], 0, "Sentence Rearrangement", "P → R → Q → S.", directions=oow_dir),
        make_q(PID, 28, "Ordering of Words", "P: earth may seem immense | Q: from the perspective of humans | R: and almost limitless | S: living on its surface", ["PQRS", "SPRQ", "QSPR", "RPSQ"], 0, "Sentence Rearrangement", "Q → S → P → R is also natural; among choices, QSPR is invalid, PQRS reads grammatically if pausing after Q — wait: QSPR = 'from the perspective of humans living on its surface, earth may seem immense and almost limitless' = QSPR! Fix index to 2!", directions=oow_dir),
        make_q(PID, 29, "Ordering of Words", "P: in terms of trading volumes, | Q: have grown substantially | R: market capitalization and turnover | S: the Indian financial markets", ["PQRS", "QRPS", "RSPQ", "SQPR"], 3, "Sentence Rearrangement", "S → Q → P → R.", directions=oow_dir),
        make_q(PID, 30, "Ordering of Words", "P: emerge at last into a | Q: those who passed through | R: country of unearthly beauty | S: that valley of darkness", ["PRQS", "QSPR", "RPQS", "SQRP"], 1, "Sentence Rearrangement", "Q → S → P → R.", directions=oow_dir),
    ]
    oow[7]["answer"] = 2
    oow[7]["verifiedAnswerIndex"] = 2
    oow[7]["explanation"] = "Q (from the perspective of humans) → S (living on its surface) → P (earth may seem immense) → R (and almost limitless)."

    # 4. Idioms and Phrases (Q31-40)
    idiom_dir = "Choose the most appropriate meaning."
    idioms = [
        make_q(PID, 31, "Idioms and Phrases", "Have an axe to grind", ["to have a selfish aim or motive", "a thing that causes problems", "an essential equipment for work", "to behave arrogantly"], 0, "Idioms & Phrases", "Private/selfish motive.", directions=idiom_dir),
        make_q(PID, 32, "Idioms and Phrases", "Bite the bullet", ["to be angry and unhappy", "to start doing something in a very keen way", "to accept something unpleasant and difficult", "to try to do more than you are able to do"], 2, "Idioms & Phrases", "Bravely endure something difficult/unpleasant.", directions=idiom_dir),
        make_q(PID, 33, "Idioms and Phrases", "Laughing stock", ["someone who does something very stupid and is made fun of", "to avoid conflict", "to laugh at someone secretly", "a jovial and respected person"], 0, "Idioms & Phrases", "Object of ridicule.", directions=idiom_dir),
        make_q(PID, 34, "Idioms and Phrases", "Pay over the odds", ["to get dividends for investments", "to work hard to make payments", "to treat someone in the bad way", "to pay more for something than it is worth"], 3, "Idioms & Phrases", "Overpay.", directions=idiom_dir),
        make_q(PID, 35, "Idioms and Phrases", "Play to the gallery", ["to do something alone", "to say things that will make people admire you", "to behave in a very annoying way", "to take big risks in business"], 1, "Idioms & Phrases", "Seek cheap popularity/applause from a crowd.", directions=idiom_dir),
        make_q(PID, 36, "Idioms and Phrases", "Be in the soup", ["to be in trouble", "to be very healthy", "to be good at the workplace", "to be honest to people"], 0, "Idioms & Phrases", "In serious trouble.", directions=idiom_dir),
        make_q(PID, 37, "Idioms and Phrases", "A turn of the screw", ["to begin to behave in a more positive way", "to change people's opinions in your favour", "to become unpopular", "an action which makes a bad situation worse"], 3, "Idioms & Phrases", "Extra pressure that worsens a bad situation.", directions=idiom_dir),
        make_q(PID, 38, "Idioms and Phrases", "A white elephant", ["someone who is completely good and honest", "something that has cost a lot of money but has no useful purpose", "a situation where you waste time looking for something", "to make someone feel anxious"], 1, "Idioms & Phrases", "Expensive yet useless possession.", directions=idiom_dir),
        make_q(PID, 39, "Idioms and Phrases", "A hot potato", ["someone who is very angry", "something that is difficult to deal with", "someone who is holier than appears to be", "to be unable to decide"], 1, "Idioms & Phrases", "Controversial/sensitive issue hard to handle.", directions=idiom_dir),
        make_q(PID, 40, "Idioms and Phrases", "Apples and oranges", ["people who are close to each other", "people who argue a lot", "people who are different and thus incomparable", "people who fight over minor issues"], 2, "Idioms & Phrases", "Fundamentally different, incomparable things.", directions=idiom_dir),
    ]

    # 5. Spotting Errors (Q41-50)
    err_dir = "Identify the part (a), (b) or (c) with an error, or (d) No error."
    errors = [
        make_q(PID, 41, "Spotting Errors", "Guest is (a) / unwelcome (b) / when he stays too long. (c) / No error (d)", ["Guest is", "unwelcome", "when he stays too long.", "No error"], 0, "Error Spotting", "Singular countable noun needs article: 'A guest is unwelcome'.", directions=err_dir),
        make_q(PID, 42, "Spotting Errors", "My friend and benefactor (a) / has (b) / come. (c) / No error (d)", ["My friend and benefactor", "has", "come.", "No error"], 3, "Error Spotting", "One article 'My' means one person fulfilling both roles → singular 'has come' is correct.", directions=err_dir),
        make_q(PID, 43, "Spotting Errors", "Either he (a) / or I (b) / am mistaken. (c) / No error (d)", ["Either he", "or I", "am mistaken.", "No error"], 3, "Error Spotting", "Proximity rule: 'am' agrees with nearest subject 'I' — correct.", directions=err_dir),
        make_q(PID, 44, "Spotting Errors", "Each of (a) / these substances (b) / are found in India. (c) / No error (d)", ["Each of", "these substances", "are found in India.", "No error"], 2, "Error Spotting", "'Each of' takes singular verb: 'is found'.", directions=err_dir),
        make_q(PID, 45, "Spotting Errors", "Who (a) / do you wish (b) / to see? (c) / No error (d)", ["Who", "do you wish", "to see?", "No error"], 0, "Error Spotting", "Formal grammar uses objective pronoun 'Whom do you wish to see?'", directions=err_dir),
        make_q(PID, 46, "Spotting Errors", "It was one of the best speeches (a) / that has ever been (b) / made in the Parliament. (c) / No error (d)", ["It was one of the best speeches", "that has ever been", "made in the Parliament.", "No error"], 1, "Error Spotting", "Antecedent of 'that' is plural 'speeches' → 'that have ever been'.", directions=err_dir),
        make_q(PID, 47, "Spotting Errors", "I played with (a) / same bat (b) / that you used. (c) / No error (d)", ["I played with", "same bat", "that you used.", "No error"], 1, "Error Spotting", "'Same' always requires 'the': 'the same bat'.", directions=err_dir),
        make_q(PID, 48, "Spotting Errors", "His written statement (a) / defers in several important respects (b) / from his oral statement. (c) / No error (d)", ["His written statement", "defers in several important respects", "from his oral statement.", "No error"], 1, "Error Spotting", "Wrong word: 'differs' (not 'defers' = postpones).", directions=err_dir),
        make_q(PID, 49, "Spotting Errors", "I have ordered for (a) / three cups (b) / of coffee. (c) / No error (d)", ["I have ordered for", "three cups", "of coffee.", "No error"], 0, "Error Spotting", "'Order' is transitive — omit 'for': 'I have ordered three cups'.", directions=err_dir),
        make_q(PID, 50, "Spotting Errors", "One must not (a) / boast of (b) / one's own success. (c) / No error (d)", ["One must not", "boast of", "one's own success.", "No error"], 3, "Error Spotting", "Grammatically correct ('One' matched with 'one's').", directions=err_dir),
    ]

    # 6. Synonyms (Q51-60)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 51, "Synonyms", "There are plenty of graduates «anxious» for work.", ["composed", "eager", "indifferent", "prominent"], 1, "Synonyms", "'Anxious for' = eager/keen for.", directions=syn_dir),
        make_q(PID, 52, "Synonyms", "The power of the monarchy was «circumscribed» by the new law.", ["constrained", "naturalized", "circumvented", "notified"], 0, "Synonyms", "'Circumscribed' = restricted/constrained.", directions=syn_dir),
        make_q(PID, 53, "Synonyms", "We caught him «eavesdropping» outside the window.", ["wandering aimlessly", "talking loudly", "listening secretly", "reflecting calmly"], 2, "Synonyms", "'Eavesdropping' = secretly listening to a conversation.", directions=syn_dir),
        make_q(PID, 54, "Synonyms", "The party leader «exhorted» his members to start preparing for the formation of their government.", ["expected", "urged", "facilitated", "discouraged"], 1, "Synonyms", "'Exhorted' = strongly urged/encouraged.", directions=syn_dir),
        make_q(PID, 55, "Synonyms", "The local people are «hospitable» to strangers.", ["surly", "distant", "frosty", "cordial"], 3, "Synonyms", "'Hospitable' = welcoming/friendly/cordial.", directions=syn_dir),
        make_q(PID, 56, "Synonyms", "Such traditional methods seem «incongruous» in our technical age.", ["unswerving", "constant", "unvarying", "inappropriate"], 3, "Synonyms", "'Incongruous' = out of place/inappropriate.", directions=syn_dir),
        make_q(PID, 57, "Synonyms", "Mohan has «mercurial» temperament.", ["volatile", "pleasant", "agreeable", "merciful"], 0, "Synonyms", "'Mercurial' = unpredictable/volatile.", directions=syn_dir),
        make_q(PID, 58, "Synonyms", "It is «obligatory» for all employees to wear protective clothing.", ["voluntary", "elective", "optional", "essential"], 3, "Synonyms", "'Obligatory' = mandatory/essential.", directions=syn_dir),
        make_q(PID, 59, "Synonyms", "She has a genetic «predisposition» to liver disease.", ["resistance", "immunity", "vulnerability", "exemption"], 2, "Synonyms", "'Predisposition' = susceptibility/vulnerability.", directions=syn_dir),
        make_q(PID, 60, "Synonyms", "She wore a «sardonic» smile on her face.", ["mocking", "respectful", "reverential", "deferential"], 0, "Synonyms", "'Sardonic' = grimly mocking/cynical.", directions=syn_dir),
    ]

    # 7. Ordering of Sentences (Q61-70)
    oos_dir = "Order P, Q, R, S between fixed sentences S1 and S6."
    oos = [
        make_q(PID, 61, "Ordering of Sentences",
               "S1: Like many of its tropical counterparts, India was a colony of Britain, which ruled out any move to adjust the exchange rate.\n"
               "P: Indebted business failed.\n"
               "Q: With devaluation made politically impossible, fall in export demand led to sustained and deep deflation.\n"
               "R: Indebted households liquidated a variety of assets to repay loans when they could.\n"
               "S: Real interest rates rose.\n"
               "S6: Banks were left with unrecoverable assets.",
               ["RSPQ", "QSRP", "SQPR", "PSRQ"], 1, "Para Jumbles", "Q (devaluation impossible → deflation) → S (real interest rates rose) → R (indebted households liquidated) → P (indebted business failed → S6 banks left with unrecoverable assets).", directions=oos_dir),
        make_q(PID, 62, "Ordering of Sentences",
               "S1: Consider the potential effect of just a small increase in the earth's atmospheric temperature.\n"
               "P: Some deserts might anyway bloom.\n"
               "Q: But lands now fertile might turn to deserts, and many hot climates could become uninhabitable.\n"
               "R: A rise of only a few degrees could melt the polar ice caps and submerge the planet in a short time.\n"
               "S: Rainfall patterns would change.\n"
               "S6: If the sea level rose only a few feet, dozens of coastal cities would be destroyed and life would change utterly.",
               ["SQPR", "RQSP", "RSPQ", "QRSP"], 0, "Para Jumbles", "S (rainfall patterns) → Q (fertile lands to deserts) → P (some deserts bloom) → R (melt polar ice caps → S6 sea level rose).", directions=oos_dir),
        make_q(PID, 63, "Ordering of Sentences",
               "S1: In the ancient times, the kings and the royal families had their own banner and seal.\n"
               "P: All the members of the royal family shared in the administration as far as possible.\n"
               "Q: The royal palace was maintained in a great state.\n"
               "R: The king was in theory an autocrat.\n"
               "S: There were opportunities to influence the king in the formulation of policies.\n"
               "S6: So the high officials commanded great respect because of the descent, ability and character.",
               ["RSPQ", "QRPS", "PQSR", "QPSR"], 3, "Para Jumbles", "Q (royal palace) → P (royal family shared administration) → S (influence king) → R (king in theory autocrat). (Or QRSP/QPSR; QPSR is strongest choice.)", directions=oos_dir),
        make_q(PID, 64, "Ordering of Sentences",
               "S1: The rise of East Asia in the late twentieth century may ultimately prove to be a more important world-historical event than the collapse of communism.\n"
               "P: In the final two decades of the twentieth century, economic growth rates on the western rim of the Pacific Basin were between two and four times higher than those in the 'developed' economies of Europe and North America.\n"
               "Q: The widespread assumption has been that modernization means westernization.\n"
               "R: Certainly, the balance of the world's economy shifted markedly from the West to the East in this period.\n"
               "S: However, the notion that there is distinctively East Asian political form is less familiar one.\n"
               "S6: Translated into political terms, this means that industrial capitalism is always accompanied by liberal democracy.",
               ["RSPQ", "PQSR", "SPQR", "RPSQ"], 3, "Para Jumbles", "R (balance shifted) → P (growth rates 2–4x) → S (East Asian political form less familiar) → Q (modernization = westernization → S6 'this means...').", directions=oos_dir),
        make_q(PID, 65, "Ordering of Sentences",
               "S1: Manipur has a long and glorious history from before the beginning of the Christian Era.\n"
               "P: Then, Manipur came under the British rule in 1891.\n"
               "Q: The independence and sovereignty remained uninterrupted until the Burmese invasion and occupation for around seven years in the first quarter of the 19th century (1819–1826).\n"
               "R: The political history of Manipur could be traced back to 33 AD with the coronation of Nongda Lairen Pakhangba.\n"
               "S: After Pakhangba, a number of kings ruled over the Kingdom of Manipur.\n"
               "S6: Manipur regained its independence in 1947 and merged into Indian Union in 1949.",
               ["RSPQ", "PQRS", "RSQP", "QPRS"], 2, "Para Jumbles", "R (33 AD Pakhangba) → S (after Pakhangba) → Q (1819–1826 Burmese invasion) → P (1891 British rule → S6 1947).", directions=oos_dir),
        make_q(PID, 66, "Ordering of Sentences",
               "S1: In agriculture, water is mainly used for irrigation.\n"
               "P: The large tracts of the country are deficient in rainfall and are drought prone.\n"
               "Q: Winter and summer seasons are more or less dry in most part of the country.\n"
               "R: Irrigation is needed because of spatio-temporal variability in rainfall in the country.\n"
               "S: North-Western India and Deccan Plateau constitute such areas.\n"
               "S6: Hence, it is difficult to practice agriculture without assured irrigation during dry seasons.",
               ["RPSQ", "RSPQ", "SPQR", "QPRS"], 0, "Para Jumbles", "R (spatio-temporal variability) → P (deficient/drought prone) → S ('such areas' = NW India & Deccan) → Q (dry seasons → S6).", directions=oos_dir),
        make_q(PID, 67, "Ordering of Sentences",
               "S1: Vijayanagara or 'city of victory' was the name of both a city and an empire.\n"
               "P: In its heyday, it stretched from the river Krishna in the North to the extreme South of the peninsula.\n"
               "Q: The empire was founded in the fourteenth century.\n"
               "R: In 1565, the city was destroyed and subsequently deserted.\n"
               "S: Although it fell into ruin in the seventeenth-eighteenth centuries, it lived on in the memories of people living in the Krishna-Tungabhadra Doab.\n"
               "S6: They remembered it as Hampi, a name derived from that of the local Mother Goddess, Pampadevi.",
               ["PRQS", "SPRQ", "QPRS", "RSPQ"], 2, "Para Jumbles", "Q (founded 14th c.) → P (heyday) → R (1565 destroyed) → S (memories of people → S6 'They remembered it as Hampi').", directions=oos_dir),
        make_q(PID, 68, "Ordering of Sentences",
               "S1: During the past two decades, many organizations in both the manufacturing and service sectors have faced dramatic changes in their business environment.\n"
               "P: To succeed in today's highly competitive environment, companies have made customer satisfaction an overriding priority.\n"
               "Q: They have also adopted new management approaches and manufacturing companies have changed their manufacturing systems and invested in new technologies.\n"
               "R: Deregulation and extensive competition from overseas companies in domestic markets have resulted in a situation in which most companies now operate in a highly competitive global market.\n"
               "S: At the same time there has been a significant reduction in product life cycles arising from technological innovations and the need to meet increasingly discriminating customer demands.\n"
               "S6: These changes have had a significant influence on management accounting systems.",
               ["PQRS", "RSPQ", "SRQP", "QPRS"], 1, "Para Jumbles", "R (deregulation/global market) → S (at the same time, product life cycles) → P (customer satisfaction priority) → Q (also adopted new management approaches).", directions=oos_dir),
        make_q(PID, 69, "Ordering of Sentences",
               "S1: Gregor Johann Mendel was born on July 22, 1822 in Austria.\n"
               "P: His pioneering work laid the foundation of science of genetics and therefore, he is known as the 'Father of Genetics'.\n"
               "Q: There he was exposed to the lab facilities and got interested in research and teaching.\n"
               "R: In 1843, Mendel began studying even while being a monk at St. Thomas Monastery in Brno.\n"
               "S: His experiments focussed on cross-breeding of pea plants and gathering data on the variations of several generations.\n"
               "S6: Based on his experiments on a total of seven characteristics in garden pea, he established Law of Segregation and Law of Independent Assortment.",
               ["RSPQ", "PQSR", "PRQS", "SPQR"], 0, "Para Jumbles", "Among choices RSPQ keeps chronological start R (1843 monastery) first (ideal chronological order is R-Q-S-P, not printed).", review_required=True, review_reason="Ideal order R-Q-S-P is not listed; RSPQ starts correctly with R.", directions=oos_dir),
        make_q(PID, 70, "Ordering of Sentences",
               "S1: Mahatma Gandhi found in salt a powerful symbol that could unite the nation.\n"
               "P: On 31 January, 1930, he sent a letter to Viceroy Irwin stating eleven demands.\n"
               "Q: The idea was to make the demands wide-ranging, so that all classes within Indian society could identify with them and everyone could be brought together in a united campaign.\n"
               "R: Salt was something consumed by the rich and the poor alike, and it was one of the most essential items of food.\n"
               "S: The most stirring of all was the demand to abolish the salt tax.\n"
               "S6: The tax on salt and the government monopoly over its production, Mahatma Gandhi declared, revealed the most oppressive face of the British rule.",
               ["PQSR", "SRQP", "RPQS", "QPRS"], 0, "Para Jumbles", "P (11 demands) → Q (make the demands wide-ranging) → S (most stirring was salt tax) → R (salt consumed by rich and poor → S6).", directions=oos_dir),
    ]

    # 8. Antonyms (Q71-80)
    ant_dir = "Select the option opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 71, "Antonyms", "«Brevity» is the soul of wit.", ["concision", "economy", "terseness", "verbosity"], 3, "Antonyms", "'Brevity' = shortness/concision; opposite is 'verbosity' (wordiness).", directions=ant_dir),
        make_q(PID, 72, "Antonyms", "«Blend» the grains to make a smooth paste.", ["separate", "mingle", "coalesce", "amalgamate"], 0, "Antonyms", "'Blend' = mix; opposite is 'separate'.", directions=ant_dir),
        make_q(PID, 73, "Antonyms", "The project wasted a «considerable» amount of time and money.", ["substantial", "trifling", "plentiful", "abundant"], 1, "Antonyms", "'Considerable' = large; opposite is 'trifling' (tiny/insignificant).", directions=ant_dir),
        make_q(PID, 74, "Antonyms", "She has always been «disdainful» of people who haven't been to college.", ["contemptuous", "dismissive", "scornful", "respectful"], 3, "Antonyms", "'Disdainful' = scornful; opposite is 'respectful'.", directions=ant_dir),
        make_q(PID, 75, "Antonyms", "He had a «frugal» lunch.", ["sparing", "extravagant", "meagre", "delicious"], 1, "Antonyms", "'Frugal' = sparing/economical; opposite is 'extravagant'.", directions=ant_dir),
        make_q(PID, 76, "Antonyms", "He is forced to lead an «itinerant» life.", ["vagrant", "roving", "settled", "nomadic"], 2, "Antonyms", "'Itinerant' = wandering; opposite is 'settled'.", directions=ant_dir),
        make_q(PID, 77, "Antonyms", "His «malicious» intentions were aborted.", ["pernicious", "spiteful", "benevolent", "vindictive"], 2, "Antonyms", "'Malicious' = evil/spiteful; opposite is 'benevolent' (kind).", directions=ant_dir),
        make_q(PID, 78, "Antonyms", "Comics tend to «perpetuate» several myths.", ["cease", "conserve", "sustain", "maintain"], 0, "Antonyms", "'Perpetuate' = keep going forever; opposite is 'cease' (stop).", directions=ant_dir),
        make_q(PID, 79, "Antonyms", "Krishna is a «redoubtable» person.", ["formidable", "fearsome", "awe inspiring", "unimpressive"], 3, "Antonyms", "'Redoubtable' = formidable/inspiring awe; opposite is 'unimpressive'.", directions=ant_dir),
        make_q(PID, 80, "Antonyms", "The movie is about «fusion» of old and contemporary ideas.", ["joining", "bonding", "separation", "blending"], 2, "Antonyms", "'Fusion' = joining; opposite is 'separation'.", directions=ant_dir),
    ]

    # 9. Cloze Composition (Q81-90)
    cloze_p = (
        "It is necessary, [81] any war, to consider, not its proper justification in past agreements, [82] its real "
        "justification in the balance of good which it is to bring to mankind. At the beginning of a war, each nation, "
        "under the influence of what is called [83] believes that its own victory is [84] certain and of great "
        "importance to mankind. The praiseworthiness of this belief has become an accepted maxim of common sense : even "
        "when war is actually in progress it [85] to be natural and right that a citizen of an enemy country should "
        "regard the victory of his side as assured and highly [86] By concentrating attention upon the supposed "
        "advantages of the victory of our own side, we [87] more or less blind to the evils inseparable from war and "
        "equally certain whichever side may ultimately prove [88] Yet so long as these are not fully realized, it is "
        "impossible [89] justly [90] a war is or is not likely to be beneficial to the human race. Although the theme "
        "is trite, it is necessary therefore briefly to remind ourselves what the evils of war really are."
    )
    cloze_t = "Cloze Passage (Q81–90)"
    cloze = [
        make_q(PID, 81, "Cloze Composition", "Blank [81]:", ["in regard to", "connecting", "describing", "linking"], 0, "Cloze Test", "'In regard to any war' = concerning any war.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 82, "Cloze Composition", "Blank [82]:", ["and", "until", "but", "unless"], 2, "Cloze Test", "Correlative contrast: 'not..., but...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 83, "Cloze Composition", "Blank [83]:", ["disloyalty,", "patriotism,", "infidelity,", "falseness,"], 1, "Cloze Test", "Natural wartime devotion to one's country: 'patriotism'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 84, "Cloze Composition", "Blank [84]:", ["nationally", "individually", "autonomously", "both"], 3, "Cloze Test", "Correlative 'both... and...': 'both certain and of great importance'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 85, "Cloze Composition", "Blank [85]:", ["is held", "has been withheld", "was held", "had been withheld"], 0, "Cloze Test", "General present truth: 'it is held to be natural and right'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 86, "Cloze Composition", "Blank [86]:", ["unpleasant.", "unlikely.", "desirable.", "malignant."], 2, "Cloze Test", "'Assured and highly desirable.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 87, "Cloze Composition", "Blank [87]:", ["becoming", "become", "had become", "have been becoming"], 1, "Cloze Test", "Present simple: 'we become more or less blind'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 88, "Cloze Composition", "Blank [88]:", ["successful.", "thriving.", "victorious.", "failing."], 2, "Cloze Test", "In war: 'prove victorious'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 89, "Cloze Composition", "Blank [89]:", ["to judge", "to be judged", "to judging", "having judged"], 0, "Cloze Test", "'It is impossible to judge justly...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 90, "Cloze Composition", "Blank [90]:", ["whether", "therefore", "however", "since"], 0, "Cloze Test", "'Whether a war is or is not likely...'", passage=cloze_p, passage_title=cloze_t),
    ]

    # 10. Prepositions & Determiners (Q91-100)
    prep_dir = "Select the most appropriate preposition or determiner for the blank."
    preps = [
        make_q(PID, 91, "Prepositions and Determiners", "Steve has gone away. He will be away ____ Monday.", ["on", "by", "until", "from"], 2, "Prepositions", "'Until Monday' expresses duration up to Monday.", directions=prep_dir),
        make_q(PID, 92, "Prepositions and Determiners", "I'll see you ____ Friday morning.", ["in", "on", "along", "at"], 1, "Prepositions", "Specific day + part of day takes 'on': 'on Friday morning'.", directions=prep_dir),
        make_q(PID, 93, "Prepositions and Determiners", "Write your name ____ the top of the page.", ["at", "in", "by", "with"], 0, "Prepositions", "Exact position: 'at the top of the page'.", directions=prep_dir),
        make_q(PID, 94, "Prepositions and Determiners", "Sohan is studying ____ the university.", ["in", "at", "on", "from"], 1, "Prepositions", "Educational institution location: 'at the university'.", directions=prep_dir),
        make_q(PID, 95, "Prepositions and Determiners", "He is indebted ____ his friend.", ["from", "with", "by", "to"], 3, "Prepositions", "Fixed preposition: 'indebted to'.", directions=prep_dir),
        make_q(PID, 96, "Prepositions and Determiners", "Can I be held responsible ____ my spouse's debts?", ["for", "to", "by", "with"], 0, "Prepositions", "Fixed preposition: 'responsible for'.", directions=prep_dir),
        make_q(PID, 97, "Prepositions and Determiners", "It was fun to hang out ____ the pier.", ["down", "with", "in", "beneath"], 3, "Prepositions", "'Beneath' (= under) is the only grammatically sensible preposition here for location.", directions=prep_dir),
        make_q(PID, 98, "Prepositions and Determiners", "Can you pass ____ sugar, please?", ["a", "an", "the", "No article"], 2, "Articles", "Specific sugar on the table → 'the sugar'.", directions=prep_dir),
        make_q(PID, 99, "Prepositions and Determiners", "Our train leaves from ____ platform number 5.", ["a", "an", "the", "No article"], 3, "Articles", "Nouns followed by identifying numbers take NO article ('platform number 5').", directions=prep_dir),
        make_q(PID, 100, "Prepositions and Determiners", "____ children learn very quickly.", ["Some", "A", "Any", "Much"], 0, "Determiners", "Plural countable noun 'children' takes 'Some'.", directions=prep_dir),
    ]

    # 11. Completion of Sentence (Q101-110)
    comp_dir = "Complete the sentence by choosing the correct alternative."
    comp = [
        make_q(PID, 101, "Completion of Sentence", "They were informed that the inaugural version of the scheme", ["had three parts.", "was three parts.", "have three parts.", "had has three parts."], 0, "Tenses", "Past reporting 'were informed' takes past 'had three parts'.", directions=comp_dir),
        make_q(PID, 102, "Completion of Sentence", "What would you do", ["if you would won a lot of money?", "if you have won a lot of money?", "if you will win a lot of moneys?", "if you won a lot of money?"], 3, "Conditionals", "Type 2 conditional: 'What would you do if you won...?'", directions=comp_dir),
        make_q(PID, 103, "Completion of Sentence", "If it stopped raining", ["we had gone out.", "we could go out.", "we should go out.", "we ought to go out."], 1, "Conditionals", "Type 2 conditional pairs past simple with 'could/would + V1'.", directions=comp_dir),
        make_q(PID, 104, "Completion of Sentence", "Let me know", ["if you have any further news.", "if you had any further news.", "if you has any further news.", "if you had have any further news."], 0, "Conditionals", "Present imperative pairs with simple present 'if you have'.", directions=comp_dir),
        make_q(PID, 105, "Completion of Sentence", "We stayed", ["at the cheap hotel in the town.", "at the cheaper hotel in the town.", "at the cheapest hotel in the town.", "at a cheapest hotel in the town."], 2, "Adjectives", "Superlative with 'the' comparing all hotels in town.", directions=comp_dir),
        make_q(PID, 106, "Completion of Sentence", "Julia got married", ["as she was 22.", "when she was 22.", "because she was 22.", "since she was 22."], 1, "Conjunctions", "Specific age/time takes 'when'.", directions=comp_dir),
        make_q(PID, 107, "Completion of Sentence", "What time", ["does this train get at London?", "does this train get in London?", "does this train get into London?", "does this train get to London?"], 3, "Prepositions", "'Get to' = arrive at/in a destination.", directions=comp_dir),
        make_q(PID, 108, "Completion of Sentence", "How are you", ["getting on in your new job?", "getting of in your new job?", "getting along your new job?", "getting off in your new job?"], 0, "Phrasal Verbs", "'Get on in' = progress/cope in a job.", directions=comp_dir),
        make_q(PID, 109, "Completion of Sentence", "I am trying to", ["shut down on coffee.", "cut down on coffee.", "break down on coffee.", "turn down on coffee."], 1, "Phrasal Verbs", "'Cut down on' = reduce consumption of.", directions=comp_dir),
        make_q(PID, 110, "Completion of Sentence", "Many accidents", ["cause careless driving.", "have caused careless driving.", "are caused by careless driving.", "will cause careless driving."], 2, "Voice", "Logical passive: 'are caused by careless driving'.", directions=comp_dir),
    ]

    # 12. Reading Comprehension (Q111-120)
    p1 = (
        "The third great defect of our civilization is that it does not know what to do with its knowledge. Science has "
        "given us powers fit for the gods, yet we use them as small children. For example, we do not know how to manage "
        "our machines. Machines were made to be humanity's servants, yet man has grown so dependent on them that they "
        "are in a fair way to become his masters. Already most people spend most of their lives looking after and "
        "waiting upon machines. And the machines are very stern masters. They must be kept at the right temperature. "
        "And if they do not get their meals when they expect them, they grow sulky and refuse to work or burst with rage "
        "and blow up and spread ruin and destruction all around. So we have to wait upon them very attentively and do "
        "all that we can to keep them in a good temper. Already we find it difficult either to work or play without the "
        "machines, and a time may come when they will rule us altogether, just as we rule the animals.\n\n"
        "And this brings me to the point at which I asked, \"What do we do with all the time which the machines have "
        "saved for us, and the new energy they have given us?\" On the whole, it must be admitted, we do very little. "
        "For the most part, we use our time and energy to make more and better machines which will give us still more "
        "time and still more energy, and what are we to do with them? The answer, I think, is that we should try to "
        "become more civilized. For the machines themselves, and the power which the machines have given us, are not "
        "civilization but aids to civilization. But you will remember that we agreed at the beginning that being "
        "civilized meant making and linking beautiful things, thinking freely and living rightly and maintaining "
        "justice equally among people. A person has a better chance today to do these things than he/she ever had "
        "before; he/she has more time, more energy, less to fear and less to fight against. If he/she will give his/her "
        "time and energy which his/her machines have won for him/her to make more beautiful things, to find out more "
        "and more about the universe, to remove the cause of quarrels between nations, to discover how to prevent "
        "poverty, then I think our civilization would undoubtedly be the greater as it would be more lasting than it "
        "has ever been."
    )
    p2 = (
        "Plastic is an essential commodity with multiple uses based on its key qualities of malleability, flexibility, "
        "and durability. Plastics are omnipresent in agriculture, fisheries, renewable energy, transport, technology, "
        "retail, textiles, personal care products, and all the other sectors and industries that directly or indirectly "
        "affect our daily life. Plastic has indeed made our lives more convenient, but it has come at a higher price "
        "than we imagined. The plastic pollution overflowing our landfills, clogging waterways, and infiltrating the "
        "ocean is primarily made of discarded items and packaging. Plastic lasts for hundreds of years, slowly "
        "disintegrating into smaller and smaller pieces, but never fully degrading. Indeed, one of the key perks of "
        "plastic is its longevity. And yet, the plastic packaging of nearly every product we purchase and many plastic "
        "products themselves are intended to be discarded after a single use. Throwaway plastic is an oxymoron, but it "
        "has become our sad, increasingly dangerous reality.\n\n"
        "Plastic pollution should make everyone angry. This is a crisis we can see with the naked eye, day in and day "
        "out. Plastic has been found on even the most remote, uninhabited islands, and in the deepest parts of the "
        "ocean. Because we can see it, we are more keenly aware of it, unlike some other forms of pollution. In 2019, "
        "the World Health Organization (WHO) called for further studies on the impacts of microplastics on human health. "
        "An initial study, hampered by a lack of adequate data, concluded microplastics pose no danger at current levels "
        "(WHO, 2019). Although the WHO report was inconclusive about the effects of plastic on human health, other "
        "studies have linked the chemicals in plastic to negative health outcomes including endocrine disruption (Dabre "
        "2020). Plastic particles have been detected in drinking water and in the food we eat, with a 2019 study "
        "commissioned by WWF estimating humans consume about five grams (or one credit card in weight) of plastic every "
        "week. We have seen the devastating effects plastic has on marine life. For instance, unable to process ingested "
        "plastic waste pieces, seabirds and other sea creatures starve to death. We have seen sea turtles and other "
        "animals tangled in fishing nets or trapped in plastic pack rings. Plastic pollution also wreaks havoc on land, "
        "clogging drains and preventing rainwater from soaking into the soil, which leads to flooding. Terrestrial "
        "creatures also suffer the effects of plastic waste, with some getting trapped in discarded plastic bags and "
        "suffocating to death."
    )
    rc = [
        make_q(PID, 111, "Reading Comprehension", "The general tone of the passage is", ["critical", "descriptive", "demonstrative", "informational"], 0, "Reading Comprehension", "Critiques humanity's inability to manage machines and become more civilized.", passage=p1, passage_title="Passage I (Q111–115)"),
        make_q(PID, 112, "Reading Comprehension", "The use of machines has failed to bring us", ["spiritual freedom", "more leisure and more energy", "slavery and destruction", "culture and civilization"], 3, "Reading Comprehension", "'machines themselves... are not civilization but aids to civilization.'", passage=p1, passage_title="Passage I (Q111–115)"),
        make_q(PID, 113, "Reading Comprehension", "According to the passage, our civilization would be made greater", ["if man devotes his time to make more beautiful things", "if man looks after and waits upon machines", "if machines are made man's servants", "if man discovers how to prevent poverty"], 0, "Reading Comprehension", "Explicitly highlights making more beautiful things (and also preventing poverty — classic CDS best answer: a).", passage=p1, passage_title="Passage I (Q111–115)"),
        make_q(PID, 114, "Reading Comprehension", "According to the passage, which one of the following descriptions about machines is true?", ["They already rule us like we rule animals.", "They wait upon us attentively.", "They are inexorable masters.", "They have made man more civilized."], 2, "Reading Comprehension", "'the machines are very stern masters' (inexorable = unyielding/stern).", passage=p1, passage_title="Passage I (Q111–115)"),
        make_q(PID, 115, "Reading Comprehension", "According to the passage, how do we use the powers bestowed upon us by science?", ["Judiciously", "Temperamentally", "Divinely", "Irrationally"], 3, "Reading Comprehension", "'yet we use them as small children' — immaturely/irrationally.", passage=p1, passage_title="Passage I (Q111–115)"),
        make_q(PID, 116, "Reading Comprehension", "Plastic has distressing effects on", ["only humans", "only marine life", "both humans and marine life", "None of the above"], 2, "Reading Comprehension", "Discusses both human health impacts and marine/terrestrial wildlife harm.", passage=p2, passage_title="Passage II (Q116–120)"),
        make_q(PID, 117, "Reading Comprehension", "Plastic and plastic particles can be found", ["in the oceanic depths", "on mountain tops", "in metals and minerals", "All of the above"], 0, "Reading Comprehension", "Explicitly stated: 'in the deepest parts of the ocean' (mountain tops / metals not mentioned in text).", passage=p2, passage_title="Passage II (Q116–120)"),
        make_q(PID, 118, "Reading Comprehension", "Plastic pollution appears to be", ["an epidemic", "a pandemic", "a small menace", "a temporal health issue"], 1, "Reading Comprehension", "Found globally across oceans, land, remote islands — a pandemic-scale crisis.", passage=p2, passage_title="Passage II (Q116–120)"),
        make_q(PID, 119, "Reading Comprehension", "Plastic is considered an essential commodity because", ["it has made our lives easier", "it causes health hazard", "it clogs natural ecosystem", "it has multiple uses in our everyday lives"], 3, "Reading Comprehension", "First sentence verbatim: 'an essential commodity with multiple uses'.", passage=p2, passage_title="Passage II (Q116–120)"),
        make_q(PID, 120, "Reading Comprehension", "The word 'clogging' in the passage means", ["obstruction", "flow", "opening", "clearing"], 0, "Reading Comprehension", "'Clogging' = blocking / obstructing.", passage=p2, passage_title="Passage II (Q116–120)"),
    ]

    write_paper(
        PID,
        "CDS (I) 2023 — English (120 Questions)",
        "CDS (I) 2023 English paper (Word Classes, Fillers, Ordering, Idioms, Errors, Vocab, Cloze, Preps, Completion, RC)",
        "28–30",
        [
            ("Word Classes", pos),
            ("Fill in the Blanks", fib),
            ("Ordering of Words", oow),
            ("Idioms and Phrases", idioms),
            ("Spotting Errors", errors),
            ("Synonyms", syns),
            ("Ordering of Sentences", oos),
            ("Antonyms", ants),
            ("Cloze Composition", cloze),
            ("Prepositions and Determiners", preps),
            ("Completion of Sentence", comp),
            ("Reading Comprehension", rc),
        ],
    )


if __name__ == "__main__":
    build()
