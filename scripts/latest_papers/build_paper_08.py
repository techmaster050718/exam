"""Paper 8 (Pages 22-24): CDS (I) 2024 — English (Q1-Q120)."""

from common import make_q, write_paper

PID = "latest-cds-i-2024-english"


def build():
    # 1. Antonyms (Q1-5)
    ant_dir = "Choose the word opposite in meaning to the word in «guillemets»."
    ants = [
        make_q(PID, 1, "Antonyms", "She accepted the prospect of her medical treatment with «equanimity».", ["tranquillity", "agitation", "composure", "placidity"], 1, "Antonyms", "'Equanimity' = calmness; opposite is 'agitation'.", directions=ant_dir),
        make_q(PID, 2, "Antonyms", "He had been «vehement» in opposing the idea.", ["ardent", "subdued", "fervent", "impassioned"], 1, "Antonyms", "'Vehement' = forceful/intense; opposite is 'subdued'.", directions=ant_dir),
        make_q(PID, 3, "Antonyms", "He indulges in «nefarious» activities.", ["flagitious", "execrable", "admirable", "abominable"], 2, "Antonyms", "'Nefarious' = wicked; opposite is 'admirable'.", directions=ant_dir),
        make_q(PID, 4, "Antonyms", "When he was born, his family was «indigent».", ["pretentious", "impecunious", "affluent", "ruined"], 2, "Antonyms", "'Indigent' = poor; opposite is 'affluent' (wealthy).", directions=ant_dir),
        make_q(PID, 5, "Antonyms", "All of us are living in «turbulent» times.", ["capricious", "desolate", "tranquil", "obstreperous"], 2, "Antonyms", "'Turbulent' = chaotic/unstable; opposite is 'tranquil' (calm).", directions=ant_dir),
    ]

    # 2. Fill in the Blanks (Q6-15)
    fib_dir = "Select the most appropriate choice for each blank."
    fib = [
        make_q(PID, 6, "Fill in the Blanks", "I shall not be going to the theatre ____.", ["if it may snow", "if it snow", "if it snows", "if snowed"], 2, "Conditionals", "First conditional uses simple present in the if-clause: 'if it snows'.", directions=fib_dir),
        make_q(PID, 7, "Fill in the Blanks", "____ than a hundred passengers were killed in the recent train accident.", ["Less", "No less", "Fewest", "No fewer"], 3, "Determiners", "Countable plural 'passengers' + 'than' → 'No fewer'.", directions=fib_dir),
        make_q(PID, 8, "Fill in the Blanks", "Each of these paintings ____ made by a famous painter.", ["are", "is", "be", "should"], 1, "Subject-Verb Agreement", "'Each of' takes singular verb 'is'.", directions=fib_dir),
        make_q(PID, 9, "Fill in the Blanks", "This is an area of ____ dense population.", ["extremely", "totally", "tangentially", "languidly"], 0, "Adverbs", "'Extremely dense' is natural and idiomatic.", directions=fib_dir),
        make_q(PID, 10, "Fill in the Blanks", "Reading ability in young children ____ by speech disorders.", ["effected", "affected", "is effected", "is affected"], 3, "Voice / Vocabulary", "Passive present: 'is affected' (= influenced).", directions=fib_dir),
        make_q(PID, 11, "Fill in the Blanks", "She has faced almost ____ difficulty in arranging the funds for the event.", ["big", "insurmountable", "gigantic", "large"], 1, "Collocations", "Abstract 'difficulty' pairs cleanly with 'insurmountable'.", directions=fib_dir),
        make_q(PID, 12, "Fill in the Blanks", "Our school building is ____ dilapidated.", ["visibly", "little", "deeply", "satisfactorily"], 0, "Collocations", "'Visibly dilapidated' (clearly in ruin/disrepair).", directions=fib_dir),
        make_q(PID, 13, "Fill in the Blanks", "Ranikhet is a place of remarkably ____ beauty.", ["scenery", "scenic", "scene", "scenically"], 1, "Word Form", "Adjective 'scenic' modifies 'beauty'.", directions=fib_dir),
        make_q(PID, 14, "Fill in the Blanks", "The criminal on the run managed to ____ capture by the police officer.", ["invade", "evade", "slip", "run away"], 1, "Vocabulary", "'Evade capture' = escape/avoid being caught.", directions=fib_dir),
        make_q(PID, 15, "Fill in the Blanks", "I am ____ on the ambitious project of learning one new language every year.", ["sailing", "embarking", "adventuring", "concurring"], 1, "Phrasal Verbs", "Fixed collocation: 'embark on a project'.", directions=fib_dir),
    ]

    # 3. Idioms (Q16-20)
    idiom_dir = "Select the most appropriate meaning of each idiom/phrase."
    idioms = [
        make_q(PID, 16, "Idioms and Phrases", "Walking on eggshells", ["Careful not to offend or upset others", "Walking with great care", "Making a noisy entry", "Undertaking an uncomfortable journey"], 0, "Idioms & Phrases", "Acting cautiously to avoid upsetting someone.", directions=idiom_dir),
        make_q(PID, 17, "Idioms and Phrases", "Feather your own nest", ["To make one's lodgings comfortable", "To make money for oneself by way of dishonest means", "To look at something with a lot of pleasure", "To make something more important than it really is"], 1, "Idioms & Phrases", "Enrich oneself, often selfishly or dishonestly.", directions=idiom_dir),
        make_q(PID, 18, "Idioms and Phrases", "Neither fish nor fowl", ["Difficult to describe or classify", "Neither this or that", "Strict rules and regulations", "Feel awkward because of unfamiliarity"], 0, "Idioms & Phrases", "Not fitting neatly into any recognizable category.", directions=idiom_dir),
        make_q(PID, 19, "Idioms and Phrases", "Elephant in the room", ["The important topic", "The unavoidable mind-set", "The obvious problem that is being avoided", "The prized possession in the room"], 2, "Idioms & Phrases", "A glaring issue everyone ignores.", directions=idiom_dir),
        make_q(PID, 20, "Idioms and Phrases", "The ship has sailed", ["The matter is carried over", "The matter is decided", "The opportunity has passed", "Seeking new opportunities"], 2, "Idioms & Phrases", "It is too late; the chance is gone.", directions=idiom_dir),
    ]

    # 4. Ordering of Words (Q21-30)
    oow_dir = "Rearrange parts P, Q, R, S into the most appropriate sequence."
    oow = [
        make_q(PID, 21, "Ordering of Words", "P: directive principles of state policy which though not justiciable are / Q: fundamental to the governance of the country and it is the duty / R: the Constitution lays down certain / S: of the state to apply these principles in making laws", ["PQRS", "QRPS", "RPQS", "SPRQ"], 2, "Sentence Rearrangement", "R → P → Q → S.", directions=oow_dir),
        make_q(PID, 22, "Ordering of Words", "P: are evolving rapidly / Q: the geo-political and geo-economic landscape / R: where aspects related to application of military force / S: in a multipolar world is dynamic", ["QRSP", "QSRP", "SPRQ", "SQRP"], 1, "Sentence Rearrangement", "Q → S → R → P.", directions=oow_dir),
        make_q(PID, 23, "Ordering of Words", "P: international security, taking into account its national security interests and priorities / Q: India has participated actively in multilateral forums / R: relating to disarmament, non-proliferation and / S: in the international security arena", ["PQRS", "SRPQ", "QPRS", "QRPS"], 3, "Sentence Rearrangement", "Q → R → P → S.", directions=oow_dir),
        make_q(PID, 24, "Ordering of Words", "P: linked to the formal education system through / Q: a close coordination with the / R: children in the age group of 5–8 years are directly / S: Sarva Shiksha Abhiyan", ["RPSQ", "QSPR", "RPQS", "QRPS"], 2, "Sentence Rearrangement", "R → P → Q → S.", directions=oow_dir),
        make_q(PID, 25, "Ordering of Words", "P: our spiritual heritage / Q: and has become part of / R: practised as part of healthy lifestyle / S: yoga is being", ["PQRS", "PRSQ", "SRPQ", "SRQP"], 3, "Sentence Rearrangement", "S → R → Q → P.", directions=oow_dir),
        make_q(PID, 26, "Ordering of Words", "P: who has been troubling / Q: better than the one / R: would know the trouble / S: she who has been in trouble", ["PSQR", "SPRQ", "SRQP", "PQRS"], 2, "Sentence Rearrangement", "S → R → Q → P.", directions=oow_dir),
        make_q(PID, 27, "Ordering of Words", "P: \"all that glitters is not gold\" / Q: the speaker reiterated before the audience / R: is still valid / S: the fact that the old epithet", ["QRPS", "QSPR", "RPSQ", "SPQR"], 1, "Sentence Rearrangement", "Q → S → P → R.", directions=oow_dir),
        make_q(PID, 28, "Ordering of Words", "P: a decade sooner than 2050 / Q: that the population will peak / R: the second scenario suggested / S: at 8.5 billion by 2040", ["PSQR", "RQSP", "RPSQ", "PRSQ"], 1, "Sentence Rearrangement", "R → Q → S → P.", directions=oow_dir),
        make_q(PID, 29, "Ordering of Words", "P: turbulent times / Q: not only during war and / R: peace is always the only alternative / S: but also during peaceful times", ["RPSQ", "PRSQ", "RQPS", "SPQR"], 2, "Sentence Rearrangement", "R → Q → P → S.", directions=oow_dir),
        make_q(PID, 30, "Ordering of Words", "P: generations of Indian women / Q: many policies and behaviours / R: 'population bomb' related narratives mobilised / S: that shaped the lives of", ["RQSP", "PSQR", "RPSQ", "PQRS"], 0, "Sentence Rearrangement", "R → Q → S → P.", directions=oow_dir),
    ]

    # 5. Ordering of Sentences (Q31-40)
    oos_dir = "Arrange P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 31, "Ordering of Sentences",
               "S1: The Attorney-General of India is appointed by the President of India.\n"
               "P: In the performance of his duties, the Attorney-General shall have the right of audience in all courts in the territory of India.\n"
               "Q: The Attorney-General shall hold office during the pleasure of the President.\n"
               "R: Any person qualified to be a judge of the Supreme Court can be appointed for the post.\n"
               "S: The duty of the Attorney-General is to give advice to the Government of India upon such legal matters, and to perform such other duties of a legal character, as may from time to time be referred to him or assigned to him by the President, and to discharge the functions conferred on him by or under the Constitution or any other law for the time being in force.\n"
               "S6: He shall receive such remuneration as the President may determine.",
               ["PSRQ", "QPRS", "RSPQ", "SRPQ"], 2, "Para Jumbles", "R (qualification) → S (duty) → P (performance of duties) → Q (pleasure of President → S6 remuneration).", directions=oos_dir),
        make_q(PID, 32, "Ordering of Sentences",
               "S1: COVID-19 was a health catastrophe that caused great distress.\n"
               "P: India also undertook the Vande Bharat Mission.\n"
               "Q: Made-in-India vaccines were sent to more than 90 countries on a commercial and grant basis.\n"
               "R: India justified its credentials as a global HADR player deploying Rapid Response Teams to Maldives, Kuwait and Mauritius and launching the multiphased mission SAGAR.\n"
               "S: During the pandemic, India re-established its credentials as the Pharmacy of the World by supplying medicines and equipment to over 150 countries in the face of daunting logistical challenges.\n"
               "S6: It triggered the movement of more than 7 million people through lockdown and post-lockdown periods.",
               ["SQRP", "SPRQ", "QPRS", "QRSP"], 0, "Para Jumbles", "S (medicines) → Q (vaccines) → R (HADR/SAGAR) → P (Vande Bharat Mission → S6 '7 million people').", directions=oos_dir),
        make_q(PID, 33, "Ordering of Sentences",
               "S1: The New Development Bank (NDB) has been instituted with a vision to support and foster infrastructure and sustainable initiatives in emerging economies.\n"
               "P: The purpose of the Bank is to mobilise resources for infrastructure and sustainable projects in BRICS and other emerging economies.\n"
               "Q: Each member country has a shareholding of 20 per cent.\n"
               "R: The founding members of the NDB—Brazil, Russia, India, China and South Africa—brought in capital USD 1 billion as initial contribution.\n"
               "S: India and other four founding members have equal shareholding in the Bank.\n"
               "S6: India is one of the largest borrowers from the Bank in the sectors of transport, health, water and financial sectors.",
               ["PQSR", "SPRQ", "QSRP", "RSQP"], 3, "Para Jumbles", "R (founding members) → S (equal shareholding) → Q (20% each) → P (purpose). Note PRSQ is also strong; among choices RSQP keeps R-S-Q together.", directions=oos_dir),
        make_q(PID, 34, "Ordering of Sentences",
               "S1: Ayurveda literally means 'science of life'.\n"
               "P: Ayurveda has evolved from the various Vedic hymns rooted in the fundamental philosophies about life, disease and health.\n"
               "Q: Ayurveda takes an integrated view of the physical, mental, spiritual and social aspects of human beings.\n"
               "R: The Charaka Samhita and Sushruta Samhita, which developed around 2500 BCE, are the main treatises of Ayurveda.\n"
               "S: According to Ayurveda, health is considered a prerequisite for achieving the goals of life, i.e., Dharma, Artha, Kama and Moksha.\n"
               "S6: It is about the interrelationships between these aspects.",
               ["PRSQ", "SPQR", "QRSP", "QSPR"], 0, "Para Jumbles", "P (Vedic hymns) → R (treatises) → S (goals of life) → Q (integrated view of aspects → S6 'these aspects').", directions=oos_dir),
        make_q(PID, 35, "Ordering of Sentences",
               "S1: The National Education Policy, 2020 is an important policy on education.\n"
               "P: To fulfil its objectives, it seeks to bring access, equity, quality, affordability and accountability in education for sustainable development.\n"
               "Q: It has come after 34 years, replacing the National Policy on Education, 1986.\n"
               "R: The policy also lays emphasis on bringing out the unique capabilities of each student, promoting ethical values, encouraging critical thinking, fostering a culture of research and encouraging rootedness and pride in India.\n"
               "S: It aims to transform India into a vibrant knowledge society and global knowledge superpower by making both school and college education more holistic and flexible.\n"
               "S6: The policy was formulated through consultation process at every stage—from preformulation to formulation and implementation.",
               ["PRSQ", "QSPR", "RQSP", "SQRP"], 1, "Para Jumbles", "Q (replacing 1986 policy) → S (aims to transform) → P (to fulfil its objectives) → R (also lays emphasis).", directions=oos_dir),
        make_q(PID, 36, "Ordering of Sentences",
               "S1: Cotton is one of the most important cash crops in India, and it makes India an important global player in cotton production.\n"
               "P: Cotton sustains the livelihood of an estimated 508 million cotton farmers and 40–50 million people engaged in related activities such as cotton processing and trade.\n"
               "Q: India's contribution to cotton production comes from around 126 lakh hectares under cotton cultivation which is around 38 per cent of the world area.\n"
               "R: The country accounts for around 25 per cent of the total global fibre production.\n"
               "S: In the raw material consumption basket of the Indian textile industry, the proportion of cotton is around 60 per cent.\n"
               "S6: To support the cotton industry, the Government of India regularly announces Minimum Support Price (MSP) for two basic staple groups, viz., medium staple and long staple cotton.",
               ["PQRS", "SRPQ", "QSRP", "RQSP"], 3, "Para Jumbles", "R (25% global fibre) → Q (38% world area) → S (60% textile basket) → P (sustains livelihood → S6 MSP).", directions=oos_dir),
        make_q(PID, 37, "Ordering of Sentences",
               "S1: One of the features of humanist culture in Italy was a slackening of the control of religion over human life.\n"
               "P: Though they were not irreligious, Italians were strongly attracted to material wealth, power and glory.\n"
               "Q: He wrote a pamphlet defending acquisition of wealth as a virtue.\n"
               "R: In On Pleasure, Lorenzo Valla, another humanist, criticised the Christian injunction against pleasure.\n"
               "S: Francesco Barbaro was a humanist from Venice.\n"
               "S6: There was also a concern at this time with good manners.",
               ["QRSP", "QPSR", "PSQR", "RSPQ"], 2, "Para Jumbles", "P (attracted to wealth) → S (Francesco Barbaro) → Q (he wrote a pamphlet defending wealth) → R (Lorenzo Valla, another humanist).", directions=oos_dir),
        make_q(PID, 38, "Ordering of Sentences",
               "S1: Rural Postal Life Insurance was started in 1995.\n"
               "P: It also aims to spread insurance awareness among the rural population.\n"
               "Q: However, PLI and RPLI continue to offer life insurance cover at lower premium rate and higher bonus.\n"
               "R: The prime objective of the scheme is to provide insurance cover to the rural public in general and to benefit weaker sections and women workers of rural areas in particular.\n"
               "S: With liberalisation of the insurance sector, Postal Life Insurance and Rural Postal Life Insurance are operating in a very competitive market.\n"
               "S6: Therefore, various schemes of PLI and RPLI are very popular amongst eligible clients.",
               ["QRSP", "QPSR", "RPSQ", "RSPQ"], 2, "Para Jumbles", "R (prime objective) → P (also aims) → S (competitive market) → Q (however, lower premium → S6).", directions=oos_dir),
        make_q(PID, 39, "Ordering of Sentences",
               "S1: Digital Locker is a key initiative under Digital India, aimed at transforming India into a digitally empowered society and knowledge economy.\n"
               "P: Targeted at the idea of paperless governance, Digital Locker is a platform for issuance and verification of documents and certificates in a digital way.\n"
               "Q: Organisations that are registered with Digital Locker can push electronic copies of documents and certificates directly into citizens' lockers.\n"
               "R: Citizens can also upload scanned copies of their legacy documents in their accounts.\n"
               "S: Indian residents, who sign up for a DigiLocker account, get a dedicated cloud storage space.\n"
               "S6: These legacy documents can be electronically signed using the eSign facility.",
               ["PSQR", "QSRP", "RSPQ", "SPRQ"], 0, "Para Jumbles", "P (platform) → S (cloud storage space) → Q (organisations push docs) → R (citizens upload legacy docs → S6 'These legacy documents').", directions=oos_dir),
        make_q(PID, 40, "Ordering of Sentences",
               "S1: Nano Mission Programme was initiated in 2007.\n"
               "P: The Nano Mission is likely to pave the path for India's domination in cutting-edge science.\n"
               "Q: Its goal is to foster, promote and develop all aspects of nanoscience and nanotechnology.\n"
               "R: This is an umbrella programme which promotes basic research and focuses on nanotechnology adaptation and transfer to industry for use by masses.\n"
               "S: The support under this extends to create skilled human resources, projects related to nanoscience and nanotechnology and building infrastructure of nano S&T labs at several institutes spread across the country.\n"
               "S6: The efforts of this mission are evident through India's global ranking based on the publications in SCI journals.",
               ["PSRQ", "QRPS", "RPQS", "SPRQ"], 1, "Para Jumbles", "Q (its goal) → R (this umbrella programme) → P (likely to pave path) → S (support extends to...).", directions=oos_dir),
    ]

    # 6. Word Classes (Q41-50)
    pos_dir = "Identify the word class of the word in «guillemets»."
    pos = [
        make_q(PID, 41, "Word Classes", "She sings much «better» than I do.", ["Adjective", "Adverb", "Verb", "Conjunction"], 1, "Parts of Speech", "Modifies the verb 'sings' — comparative adverb.", directions=pos_dir),
        make_q(PID, 42, "Word Classes", "The story was in all the «dailies».", ["Noun", "Adjective", "Adverb", "Determiner"], 0, "Parts of Speech", "'Dailies' = daily newspapers — plural noun.", directions=pos_dir),
        make_q(PID, 43, "Word Classes", "«Smoking» is injurious to health.", ["Participle", "Infinitive", "Gerund", "Verb"], 2, "Parts of Speech", "'Smoking' acts as subject noun — gerund.", directions=pos_dir),
        make_q(PID, 44, "Word Classes", "What made you choose the «one» rather than the other?", ["Pronoun", "Verb", "Number", "Adverb"], 0, "Parts of Speech", "Stands in place of a previously implied noun — pronoun.", directions=pos_dir),
        make_q(PID, 45, "Word Classes", "There is still «some» water in the bottle.", ["Adverb", "Conjunction", "Determiner", "Verb"], 2, "Parts of Speech", "Quantifying determiner before uncountable noun 'water'.", directions=pos_dir),
        make_q(PID, 46, "Word Classes", "«Hurray!» We have won the match.", ["Interjection", "Conjunction", "Adjective", "Interrogative"], 0, "Parts of Speech", "Exclamation of joy — interjection.", directions=pos_dir),
        make_q(PID, 47, "Word Classes", "«Having finished» her work, Sharmila left home at 8:00 PM.", ["Participle", "Auxiliary verb", "Adverb", "Conjunction"], 0, "Parts of Speech", "Perfect participle phrase.", directions=pos_dir),
        make_q(PID, 48, "Word Classes", "My teacher always moves «around» in her class while teaching.", ["Verb", "Adverb", "Conjunction", "Noun"], 1, "Parts of Speech", "Modifies 'moves' with no noun object — adverb.", directions=pos_dir),
        make_q(PID, 49, "Word Classes", "The «cantankerous» men of the town roar around the marketplace.", ["Verb", "Adverb", "Determiner", "Adjective"], 3, "Parts of Speech", "Describes 'men' — adjective.", directions=pos_dir),
        make_q(PID, 50, "Word Classes", "India is revered as the «fountainhead» of democracy in the world today.", ["Noun", "Adjective", "Adverb", "Interjection"], 0, "Parts of Speech", "Preceded by 'the' — noun.", directions=pos_dir),
    ]

    # 7. Reading Comprehension (Q51-60)
    p1 = (
        "Our tragedy today is a general and universal physical fear so long sustained by now that we can even bear it. "
        "There are no longer problems of the spirit. There is only the question : When will I be blown up? Because of "
        "this, the young man or woman writing today has forgotten the problems of the human heart in conflict with itself "
        "which alone can make good writing because only that is worth writing about, worth the agony and the sweat. He "
        "must learn them again. He must teach himself that the basest of all things is to be afraid; and, teaching "
        "himself that, forget it forever, leaving no room in his workshop for anything but the old verities and truths "
        "of the heart, the old universal truths lacking which any story is ephemeral and doomed—love and honour and pity "
        "and pride and compassion and sacrifice. Until he does so, he labours under a curse. He writes not of love but "
        "of lust, of defeats in which nobody loses anything of value, of victories without hope and, worst of all, "
        "without pity or compassion. His griefs grieve on no universal bones, leaving no scars. He writes not of the "
        "heart but of the glands. Until he relearns these things, he will write as though he stood among and watched "
        "the end of man. I decline to accept the end of man. It is easy enough to say that man is immortal simply because "
        "he will endure : that when the last dingdong of doom has clanged and faded from the last worthless rock hanging "
        "tideless in the last red and dying evening, that even then there will still be one more sound : that of his puny "
        "inexhaustible voice, still talking. I refuse to accept this. I believe man will not merely endure : he will "
        "prevail. He is immortal, not because he alone among creatures has an inexhaustible voice, but because he has a "
        "soul, a spirit capable of compassion and sacrifice."
    )
    p2 = (
        "People do not understand the nature or ramifications of most educational changes. They become involved in "
        "change voluntarily or involuntarily and in either case experience ambivalence about its meanings, form, and "
        "consequences. I have implied that there are a number of things at stake—changes in goals, skills, philosophy "
        "or beliefs, behaviour, etc. Subjectively these different aspects are experienced in a diffuse, incoherent "
        "manner. Change often is not conceived of as being multidimensional. Objectively, it is possible to clarify the "
        "meaning of an educational change by identifying and describing its separate dimensions. Ignorance of these "
        "dimensions explains a number of interesting phenomena in the field of educational changes : for example, why "
        "some people accept an innovation they do not understand; why some aspects of a change are implemented and "
        "others not; why strategies for change neglect certain essential components. The concept of objective reality "
        "is tricky. Reality is always defined by individuals and groups. But individuals and groups interact to produce "
        "social phenomena (constitutions, laws, policies, educational change programmes), which exist outside any given "
        "individual. There is also the danger that the objective reality is only the reflection of the producers of "
        "change and thus simply a glorified version of their subjective conceptions. We can reduce this problem by "
        "following the practice of posing double questions : \"What is the existing conception of reality on a given "
        "issue?\" Followed quickly by \"says who?\""
    )
    rc = [
        make_q(PID, 51, "Reading Comprehension", "The tragedy of our times is",
               ["we are unable to bear pain", "we have forgotten the problems of the human heart", "we have learnt to bear general and universal physical fear", "the fear of the spirit"], 1, "Reading Comprehension",
               "Physical fear has made modern writers forget 'the problems of the human heart in conflict with itself'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 52, "Reading Comprehension", "What must writers learn again?",
               ["The lessons of life", "The problems of a heart in conflict with itself", "To be afraid", "To be fearless"], 1, "Reading Comprehension",
               "Directly stated: 'He must learn them again' referring to the problems of the human heart in conflict with itself.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 53, "Reading Comprehension", "A writer's workshop should be filled with",
               ["stories of love and lust", "stories of victories", "universal truths", "ephemeral facts"], 2, "Reading Comprehension",
               "'leaving no room in his workshop for anything but the old verities and truths of the heart, the old universal truths'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 54, "Reading Comprehension", "According to the author, the end of man is untenable because",
               ["of his inexhaustible voice", "of his endurance", "of his mortal life", "of his spirit, born of his soul"], 3, "Reading Comprehension",
               "'because he has a soul, a spirit capable of compassion and sacrifice'.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 55, "Reading Comprehension", "The word 'puny' means", ["brave", "daring", "tiny", "doomed"], 2, "Reading Comprehension", "'Puny' = small, weak, tiny.", passage=p1, passage_title="Passage I (Q51–55)"),
        make_q(PID, 56, "Reading Comprehension", "People do not understand the nature or ramifications of educational change because",
               ["they do not understand the multidimensional character of change", "they see the certainty in the change", "they are ambiguous in their decision", "it takes time and hard work"], 0, "Reading Comprehension",
               "'Change often is not conceived of as being multidimensional.'", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 57, "Reading Comprehension", "People would accept an innovation with understanding, if",
               ["they find meaning of the innovation in their use", "there is clarity regarding its aspects", "they themselves learn to innovate in their contexts", "they work with their immediate and distant colleagues"], 1, "Reading Comprehension",
               "'Objectively, it is possible to clarify the meaning of an educational change by identifying and describing its separate dimensions.'", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 58, "Reading Comprehension", "What is the caution the author sounds with regard to 'objective reality'?",
               ["Objective reality is a collective reality which may have many problems", "Objective reality may be influenced by subjective thinking and considerations", "Objective reality is the collective influence of all people", "Objective considerations are part of the subjective reality and thus they are interrelated"], 1, "Reading Comprehension",
               "Warns objective reality may just be 'a glorified version of their subjective conceptions'.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 59, "Reading Comprehension", "Which two words in the passage mean the opposite of the word 'whole'?",
               ["Version and ramifications", "Phenomena and programmes", "Components and dimensions", "Conceptions and programmes"], 2, "Reading Comprehension",
               "'Components' and 'dimensions' denote parts/aspects rather than the whole.", passage=p2, passage_title="Passage II (Q56–60)"),
        make_q(PID, 60, "Reading Comprehension", "Which of the following sums up the idea of the author?",
               ["Change is subjective and warrants objectivity from conceptualisation to implementation", "Subjectivity cannot be ruled out by describing the main dimensions of change", "It is difficult to conceptualise the change which satisfies all sections with understanding", "Change has to be conceptualised collectively in its many dimensions, and dealt with objectively"], 3, "Reading Comprehension",
               "Captures both multidimensional collective framing and critical objectivity.", passage=p2, passage_title="Passage II (Q56–60)"),
    ]

    # 8. Prepositions and Determiners (Q61-70)
    prep_dir = "Select the most appropriate preposition or determiner."
    preps = [
        make_q(PID, 61, "Prepositions and Determiners", "I don't like working ____ night.", ["in", "at", "on", "into"], 1, "Prepositions", "Idiomatic expression: 'at night'.", directions=prep_dir),
        make_q(PID, 62, "Prepositions and Determiners", "I'll see you ____ the morning.", ["at", "on", "along", "in"], 3, "Prepositions", "Idiomatic expression: 'in the morning'.", directions=prep_dir),
        make_q(PID, 63, "Prepositions and Determiners", "There is a mark ____ the wall.", ["on", "by", "into", "from"], 0, "Prepositions", "Surface contact takes 'on' ('on the wall').", directions=prep_dir),
        make_q(PID, 64, "Prepositions and Determiners", "Shalini usually goes to work ____ bus.", ["on", "by", "at", "with"], 1, "Prepositions", "Transport without determiner uses 'by bus'.", directions=prep_dir),
        make_q(PID, 65, "Prepositions and Determiners", "She has always been very polite ____ me.", ["about", "by", "to", "of"], 2, "Prepositions", "Fixed preposition: 'polite to'.", directions=prep_dir),
        make_q(PID, 66, "Prepositions and Determiners", "I'm fed up ____ you.", ["by", "at", "until", "with"], 3, "Prepositions", "Idiom: 'fed up with'.", directions=prep_dir),
        make_q(PID, 67, "Prepositions and Determiners", "We had a discussion ____ the project.", ["beneath", "with", "about", "in"], 2, "Prepositions", "'Discussion about' a topic.", directions=prep_dir),
        make_q(PID, 68, "Prepositions and Determiners", "She is capable ____ winning the race.", ["on", "at", "of", "until"], 2, "Prepositions", "Fixed preposition: 'capable of + V-ing'.", directions=prep_dir),
        make_q(PID, 69, "Prepositions and Determiners", "His first novel has been translated ____ many languages.", ["into", "with", "on", "along"], 0, "Prepositions", "'Translated into' denotes conversion to another language.", directions=prep_dir),
        make_q(PID, 70, "Prepositions and Determiners", "We met a very nice family ____ our holiday.", ["while", "into", "during", "by"], 2, "Prepositions", "Preposition 'during' takes a noun phrase ('our holiday').", directions=prep_dir),
    ]

    # 9. Spotting Errors (Q71-80)
    err_dir = "Identify the part (a), (b), or (c) with an error; choose (d) for No error."
    errors = [
        make_q(PID, 71, "Spotting Errors", "During recession (a) / many companies were compelled (b) / to decrease their workforce. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 0, "Error Spotting", "Singular countable noun 'recession' needs 'a' or 'the': 'During a/the recession' (note: some keys mark 'reduce' in c).", directions=err_dir),
        make_q(PID, 72, "Spotting Errors", "The politicians (a) / parted ways (b) / due towards ideological differences. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Fixed phrase is 'due to' (not 'due towards').", directions=err_dir),
        make_q(PID, 73, "Spotting Errors", "The murder was (a) / too abominable (b) / to described. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Passive infinitive required: 'to be described' (not 'to described').", directions=err_dir),
        make_q(PID, 74, "Spotting Errors", "Each new word (a) / in this book (b) / have a different meaning. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Singular 'Each new word' takes 'has' (not 'have').", directions=err_dir),
        make_q(PID, 75, "Spotting Errors", "The news regarding (a) / the earthquake survivors (b) / are very disturbing. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Uncountable singular noun 'news' takes 'is' (not 'are').", directions=err_dir),
        make_q(PID, 76, "Spotting Errors", "These equipments (a) / must have (b) / cost a fortune. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 0, "Error Spotting", "'Equipment' is uncountable — never 'equipments' ('This equipment').", directions=err_dir),
        make_q(PID, 77, "Spotting Errors", "Prateek doesn't (a) / look well today, (b) / doesn't he? (c) / No error (d)", ["a", "b", "c", "d (No error)"], 2, "Error Spotting", "Negative statement takes positive question tag: 'does he?'", directions=err_dir),
        make_q(PID, 78, "Spotting Errors", "It was one of (a) / most eloquent speeches (b) / delivered by Swami Vivekananda. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 1, "Error Spotting", "Superlative requires definite article: 'one of the most eloquent speeches'.", directions=err_dir),
        make_q(PID, 79, "Spotting Errors", "He suffered (a) / from fever when he was interviewed (b) / for the job. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 0, "Error Spotting", "Ongoing state at past point requires continuous: 'He was suffering from fever'.", directions=err_dir),
        make_q(PID, 80, "Spotting Errors", "She forced (a) / herself (b) / to eat. (c) / No error (d)", ["a", "b", "c", "d (No error)"], 3, "Error Spotting", "Grammatically correct.", directions=err_dir),
    ]

    # 10. Synonyms (Q81-85)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 81, "Synonyms", "Winning the World Cup was the most «exhilarating» moment for the Indian cricket team.", ["peaceful", "prominent", "thrilling", "eager"], 2, "Synonyms", "'Exhilarating' = thrilling/exciting.", directions=syn_dir),
        make_q(PID, 82, "Synonyms", "Justice prevailed and the murderer was «decapitated».", ["beheaded", "dismissed", "kidnapped", "discharged"], 0, "Synonyms", "'Decapitated' = beheaded.", directions=syn_dir),
        make_q(PID, 83, "Synonyms", "The hotel room had «dingy» walls.", ["hazy", "dark and dirty", "pale", "cloudy"], 1, "Synonyms", "'Dingy' = gloomy, dark, and shabby/dirty.", directions=syn_dir),
        make_q(PID, 84, "Synonyms", "Keshav planned the event with «fastidious» care.", ["inattentive", "boring", "meticulous", "uninteresting"], 2, "Synonyms", "'Fastidious' = very attentive to detail / meticulous.", directions=syn_dir),
        make_q(PID, 85, "Synonyms", "Her left leg was paralysed due to a «debilitating» disease.", ["crippling", "sad", "strange", "critical"], 0, "Synonyms", "'Debilitating' = seriously weakening/crippling.", directions=syn_dir),
    ]

    # 11. Correlating Sentences (Q86-90)
    cr_dir = "Select the co-relationship of S2 to S1."
    cr = [
        make_q(PID, 86, "Correlating Sentences", "S1: Civics classes focus on citizenship and governance.\nS2: The subject develops concepts that enable the reader to apply knowledge about government and the state to the idea of participative citizenship.", ["expands the first", "contrasts with the first", "proposes a solution", "states an effect"], 0, "Sentence Co-relationship", "S2 elaborates/expands on S1.", directions=cr_dir),
        make_q(PID, 87, "Correlating Sentences", "S1: China has made rapid economic strides but at the cost of democracy.\nS2: India has followed a path towards rapid economic growth, but by abiding by the norms of a democratic polity.", ["negates the first", "explains what is stated in the first", "offers a contrast to the first", "confirms the first"], 2, "Sentence Co-relationship", "Contrasts China's non-democratic growth with India's democratic growth.", directions=cr_dir),
        make_q(PID, 88, "Correlating Sentences", "S1: The concept of right or wrong needs to be determined on the basis of principles.\nS2: When it comes to matters related to the field of human rights, positions should be based solely on principles.", ["establishes the first", "develops an axiom based on the first", "contradicts the first", "delegitimises the premise of the first"], 1, "Sentence Co-relationship", "Extends the general rule in S1 into a specific principle/axiom for human rights.", directions=cr_dir),
        make_q(PID, 89, "Correlating Sentences", "S1: The concept of Ahimsa was adopted by Gandhiji after he was introduced to it by Tolstoy. The latter first read about it in German translation of Thirukkural, the great moral treatise in Tamil.\nS2: Much in the same way that Gandhi was influenced by Tolstoy, in the United States of America, Martin Luther King Jr. shaped his Civil Rights Movement based on Gandhian principles.", ["counters the first", "defends the premise of the first", "provides an analogy for the first", "explains the first"], 2, "Sentence Co-relationship", "'Much in the same way' explicitly signals an analogy.", directions=cr_dir),
        make_q(PID, 90, "Correlating Sentences", "S1: The best ever cricket captain India has ever had is XYZ.\nS2: As captain, XYZ has won considerably more matches for India than any other captain.", ["rebuts the first", "is the premise for the first", "contrasts with the first", "dilutes the first"], 1, "Sentence Co-relationship", "Match-win record provides the supporting premise for the claim in S1.", directions=cr_dir),
    ]

    # 12. Paired Words (Q91-100)
    pw_dir = "Select the option that describes the meaning of both words correctly."
    pw = [
        make_q(PID, 91, "Usage of Paired Words", "'Compliment' and 'Complement'",
               ["Compliment means to synthesise and complement means to praise", "Compliment means to go well with and complement means to praise", "Compliment means to praise and complement means to blend well with", "Compliment means to blend well with and complement means to praise"], 2, "Paired Words", "Compliment = praise; Complement = complete/blend well with.", directions=pw_dir),
        make_q(PID, 92, "Usage of Paired Words", "'Deify' and 'Defy'",
               ["Deify means to confer upon one the status of god and defy means to oppose", "Deify means to oppose and defy means to confer upon one the status of god", "Deify means to define and defy means to oppose", "Deify means to deny and defy means to oppose"], 0, "Paired Words", "Deify = treat as god; Defy = oppose.", directions=pw_dir),
        make_q(PID, 93, "Usage of Paired Words", "'Stationery' and 'Stationary'",
               ["Stationery means standing still and stationary means immobile", "Stationery means writing and office material and stationary means in station", "Stationery means writing and office material and stationary means immobile", "Stationery means standing still and stationary means writing and office material"], 2, "Paired Words", "Stationery (-ery) = paper/pens; Stationary (-ary) = not moving.", directions=pw_dir),
        make_q(PID, 94, "Usage of Paired Words", "'Complaisant' and 'Complacent'",
               ["Complaisant means overconfident and complacent means eager to please", "Complaisant means confident and complacent means overconfident", "Complaisant means eager to please and complacent means to manifest universally", "Complaisant means eager to please and complacent means overconfident"], 3, "Paired Words", "Complaisant = eager to please; Complacent = smugly self-satisfied/overconfident.", directions=pw_dir),
        make_q(PID, 95, "Usage of Paired Words", "'Enquiry' and 'Inquiry'",
               ["Enquiry means to seek information and inquiry means to investigate", "Enquiry means to investigate and inquiry means to seek information", "Enquiry means to seek information and inquiry means act of investiture", "Enquiry means act of investiture and inquiry means to investigate"], 0, "Paired Words", "Enquiry = asking for info; Inquiry = formal investigation.", directions=pw_dir),
        make_q(PID, 96, "Usage of Paired Words", "'Masterful' and 'Masterly'",
               ["Masterful means imperious and masterly means autocratic", "Masterful means skilful and masterly means imperious", "Masterful means leader-like and masterly means skilful", "Masterful means imperious and masterly means highly skilful"], 3, "Paired Words", "Masterful = commanding/imperious; Masterly = showing great skill.", directions=pw_dir),
        make_q(PID, 97, "Usage of Paired Words", "'Boarder' and 'Border'",
               ["Boarder means a food-and-lodge resident and border means boundary", "Boarder means boundary and border means a food-and-lodge resident", "Boarder means one who fits planks on the surfaces and border means boundary", "Boarder means wider and border means one who fits planks on the surfaces"], 0, "Paired Words", "Boarder = paying lodger; Border = edge/boundary.", directions=pw_dir),
        make_q(PID, 98, "Usage of Paired Words", "'Concurrent' and 'Consecutive'",
               ["Concurrent means occurring at the same time and consecutive means occurring one after the other", "Concurrent means occurring non-simultaneously and consecutive means occurring one after the other", "Concurrent means occurring at the same time and consecutive means occurring thereafter", "Concurrent means occurring thereafter and consecutive means occurring at the same time"], 0, "Paired Words", "Concurrent = simultaneous; Consecutive = back-to-back/in sequence.", directions=pw_dir),
        make_q(PID, 99, "Usage of Paired Words", "'Epitaph' and 'Epithet'",
               ["Epitaph means a tombstone and epithet means a phrase expressing an attribute", "Epitaph means words written on a tombstone and epithet means a phrase expressing an attribute", "Epitaph means unspoken words and epithet means a phrase expressing an attribute", "Epitaph means words written on a tombstone and epithet means an epigram"], 1, "Paired Words", "Epitaph = tomb inscription; Epithet = descriptive phrase/nickname.", directions=pw_dir),
        make_q(PID, 100, "Usage of Paired Words", "'Discomfort' and 'Discomfit'",
               ["Discomfort means disturb and discomfit means unfit", "Discomfort means unease and discomfit means to embarrass", "Discomfort means to embarrass and discomfit means unfit", "Discomfort means unfit and discomfit means to make comfortable"], 1, "Paired Words", "Discomfort = unease; Discomfit = make uneasy/embarrass.", directions=pw_dir),
    ]

    # 13. Matching List (Loan Words) (Q101-105)
    mt_dir = "Match List-I (Loan word) with List-II (Meaning). Code order: A B C D."
    mt = [
        make_q(PID, 101, "Match Loan Words", "List-I: A. Attaché, B. Aperitif, C. Avant-garde, D. Alibi | List-II: 1. New and experimental, 2. Proven fact of being elsewhere, 3. Diplomatic support staff, 4. A drink just before a meal", ["3 1 4 2", "3 4 1 2", "2 4 1 3", "2 1 4 3"], 1, "Loan Words", "Attaché=3, Aperitif=4, Avant-garde=1, Alibi=2 → 3 4 1 2.", directions=mt_dir),
        make_q(PID, 102, "Match Loan Words", "List-I: A. Sui generis, B. Facta non verba, C. Mutatis mutandis, D. Non sequitur | List-II: 1. Remaining same despite changes, 2. Conclusion not drawn from stated logic, 3. Nothing else like it, 4. Deeds not words", ["3 4 1 2", "3 1 4 2", "2 4 1 3", "2 1 4 3"], 0, "Loan Words", "Sui generis=3, Facta non verba=4, Mutatis mutandis=1, Non sequitur=2 → 3 4 1 2.", directions=mt_dir),
        make_q(PID, 103, "Match Loan Words", "List-I: A. Connoisseur, B. Cul-de-sac, C. Dossier, D. Debris | List-II: 1. Scattered remains, 2. Collection of documents on someone or something, 3. Street with a closed end, 4. Expert in matters of taste", ["1 2 3 4", "1 3 2 4", "4 2 3 1", "4 3 2 1"], 3, "Loan Words", "Connoisseur=4, Cul-de-sac=3, Dossier=2, Debris=1 → 4 3 2 1.", directions=mt_dir),
        make_q(PID, 104, "Match Loan Words", "List-I: A. Déjà vu, B. Faux pas, C. En route, D. Laissez-faire | List-II: 1. Policy of minimal governmental interference, 2. Feeling of having experienced the present, 3. Tactless remark or act, 4. During the course of a journey", ["1 3 4 2", "2 4 3 1", "2 3 4 1", "1 4 3 2"], 2, "Loan Words", "Déjà vu=2, Faux pas=3, En route=4, Laissez-faire=1 → 2 3 4 1.", directions=mt_dir),
        make_q(PID, 105, "Match Loan Words", "List-I: A. Façade, B. Liaison, C. Maisonette, D. Beret | List-II: 1. Principal front of a building, 2. Round flattish cap, 3. Diplomatic support staff, 4. Rooms with a separate entrance in a building", ["2 4 3 1", "1 3 4 2", "1 4 3 2", "2 3 4 1"], 1, "Loan Words", "Façade=1, Liaison=3, Maisonette=4, Beret=2 → 1 3 4 2.", directions=mt_dir),
    ]

    # 14. Borrowed Words (Q106-110)
    bw_dir = "Select the most appropriate meaning of each borrowed word."
    bw = [
        make_q(PID, 106, "Borrowed Words", "Aplomb", ["Pride", "Self-confidence", "Determination", "Arrogance"], 1, "Loan Words", "'Aplomb' = poise / self-confidence.", directions=bw_dir),
        make_q(PID, 107, "Borrowed Words", "Condign", ["Ingredients in culinary activities", "Confined to one place", "Punishment appropriate to wrong-doing", "Formally arranged sit-down dinner"], 2, "Vocabulary", "'Condign' = fitting/appropriate (especially of punishment).", directions=bw_dir),
        make_q(PID, 108, "Borrowed Words", "Incommunicado", ["Not wanting to or able to communicate", "Breakdown and isolation", "Communication across semantic barriers", "Unbridged destinations"], 0, "Loan Words", "'Incommunicado' = cut off from communication.", directions=bw_dir),
        make_q(PID, 109, "Borrowed Words", "Gastronomy", ["Study of cosmic gases or cosmic dust", "Science of flatulence", "Study of the digestive system", "Art and science of fine food and eating"], 3, "Vocabulary", "'Gastronomy' = art and science of good food.", directions=bw_dir),
        make_q(PID, 110, "Borrowed Words", "Expatriate", ["To remove from a settled location", "Resident outside country of citizenship", "Out of court settlement", "To congregate outdoors"], 1, "Vocabulary", "'Expatriate' = a person living outside their native country.", directions=bw_dir),
    ]

    # 15. Phrasal Verbs (Q111-115)
    pv_dir = "Select the most appropriate phrasal verb for each blank."
    pv = [
        make_q(PID, 111, "Phrasal Verbs", "She was advised by her coach to ____ to form if she wanted to do well in the tournament.", ["get on", "get along", "get done", "get back"], 3, "Phrasal Verbs", "'Get back to form' = regain one's best performance level.", directions=pv_dir),
        make_q(PID, 112, "Phrasal Verbs", "She said goodbye and ____ along the road.", ["tripped out", "tripped over", "tripped off", "tripped in"], 2, "Phrasal Verbs", "'Tripped off' = walked lightly/briskly away.", directions=pv_dir),
        make_q(PID, 113, "Phrasal Verbs", "The team reported that they had ____ the contract with tooth and comb before forwarding its recommendation.", ["pored over", "plied over", "poured over", "run over"], 0, "Phrasal Verbs", "'Pore over' = examine carefully/closely (not 'pour over').", directions=pv_dir),
        make_q(PID, 114, "Phrasal Verbs", "The boisterous crowd ____ with its merry-making even amidst pouring rain.", ["played on", "flowed on", "carried on", "carried out"], 2, "Phrasal Verbs", "'Carry on with' = continue doing.", directions=pv_dir),
        make_q(PID, 115, "Phrasal Verbs", "The goons ____ the unsuspecting victims when the latter walked into the dark alley.", ["set upon", "set up", "set along", "set down"], 0, "Phrasal Verbs", "'Set upon' = attack violently.", directions=pv_dir),
    ]

    # 16. Commonly Used Words (Q116-120)
    cuw_dir = "Evaluate the correct use of the word(s) in «guillemets» in S1 and S2."
    cuw = [
        make_q(PID, 116, "Commonly Used Words", "S1: What is «especially» noticeable about the pair is that they always dress impeccably.\nS2: Lunch is served late in the office, «specially» on days when there is a board meeting.", ["S1 is right and S2 is wrong", "S1 is wrong and S2 is right", "Both S1 and S2 are wrong", "Both S1 and S2 are right"], 0, "Word Usage", "'Especially' (= particularly) is correct in S1; S2 also needs 'especially' (not 'specially').", directions=cuw_dir),
        make_q(PID, 117, "Commonly Used Words", "S1: The matter was resolved amicably «between» the group even though there were so many of them.\nS2: «Among» them the two never have problems sharing what they have.", ["S1 is right and S2 is wrong", "S1 is wrong and S2 is right", "Both S1 and S2 are wrong", "Both S1 and S2 are right"], 2, "Prepositions", "Reversed! S1 (large group) needs 'among'; S2 (two) needs 'between'.", directions=cuw_dir),
        make_q(PID, 118, "Commonly Used Words", "S1: We «shall» have to present ourselves before the Dean and explain our behaviour.\nS2: They «will» need to get their act together if they wish to win the contract.", ["S1 is right and S2 is wrong", "S1 is wrong and S2 is right", "Both S1 and S2 are wrong", "Both S1 and S2 are right"], 3, "Modals", "'We shall' and 'They will' are both formally correct.", directions=cuw_dir),
        make_q(PID, 119, "Commonly Used Words", "S1: I have not seen her «since» a long time.\nS2: It has been a while «since» I saw her.", ["S1 is right and S2 is wrong", "S1 is wrong and S2 is right", "Both S1 and S2 are wrong", "Both S1 and S2 are right"], 1, "Prepositions", "S1 needs 'for a long time' (duration); S2 correctly uses 'since' before a past event clause.", directions=cuw_dir),
        make_q(PID, 120, "Commonly Used Words", "S1: The teacher enquired whether there is «any» problem with the question paper.\nS2: He asked her whether she had «some» pets at home.", ["S1 is right and S2 is wrong", "S1 is wrong and S2 is right", "Both S1 and S2 are wrong", "Both S1 and S2 are right"], 0, "Determiners", "Indirect yes/no question uses 'any' (S1 right; S2 needs 'any pets').", directions=cuw_dir),
    ]

    write_paper(
        PID,
        "CDS (I) 2024 — English (120 Questions)",
        "CDS (I) 2024 English paper (Antonyms, Fillers, Idioms, Ordering, Word Classes, RC, Errors, Paired/Loan Words, Phrasal Verbs)",
        "22–24",
        [
            ("Antonyms", ants),
            ("Fill in the Blanks", fib),
            ("Idioms and Phrases", idioms),
            ("Ordering of Words", oow),
            ("Ordering of Sentences", oos),
            ("Word Classes", pos),
            ("Reading Comprehension", rc),
            ("Prepositions and Determiners", preps),
            ("Spotting Errors", errors),
            ("Synonyms", syns),
            ("Correlating Sentences", cr),
            ("Usage of Paired Words", pw),
            ("Match Loan Words", mt),
            ("Borrowed Words", bw),
            ("Phrasal Verbs", pv),
            ("Commonly Used Words", cuw),
        ],
    )


if __name__ == "__main__":
    build()
