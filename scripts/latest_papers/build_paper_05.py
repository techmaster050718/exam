"""Paper 5 (Pages 13-15): CDS English Paper Set 5 — 120 Questions."""

from common import make_q, write_paper

PID = "latest-cds-english-set-05"


def build():
    # 1. Replace the Underlined Word (Q1-10)
    rep_dir = "Replace the word shown in «guillemets» with the most appropriate option."
    rep = [
        make_q(PID, 1, "Word Replacement", "The officer under suspension felt «intimated» by the committee members during his interrogation regarding the allegations against him.",
               ["inculcated", "intimidated", "asphyxiated", "annulled"], 1, "Word Replacement", "'Intimidated' = frightened/threatened (confused with 'intimated' = informed).", directions=rep_dir),
        make_q(PID, 2, "Word Replacement", "Amongst them all, she was the only one with the «perquisite» to understand the complexity of the situation.",
               ["perspicacity", "perniciousness", "peremptoriness", "presumptuousness"], 0, "Word Replacement", "'Perspicacity' = keen insight/understanding.", directions=rep_dir),
        make_q(PID, 3, "Word Replacement", "At the official function organised for the attending dignitaries, guests arrived in «scrumptious» attire for the banquet.",
               ["synergistic", "stentorian", "sumptuous", "scrimpy"], 2, "Word Replacement", "'Sumptuous' = splendid and expensive-looking (attire), not 'scrumptious' (delicious food).", directions=rep_dir),
        make_q(PID, 4, "Word Replacement", "The lake atop the mountain has always been the «lyre» for intrepid hikers.",
               ["link", "line", "life", "lure"], 3, "Word Replacement", "'Lure' = attraction/appeal.", directions=rep_dir),
        make_q(PID, 5, "Word Replacement", "The candidates went through an intensive «instruction» process before their absorption into the service.",
               ["immersion", "intimation", "induction", "unction"], 2, "Word Replacement", "'Induction process' = formal introduction into a job/service.", directions=rep_dir),
        make_q(PID, 6, "Word Replacement", "The office memorandum directed personnel to «minimise» their consumption of office stationery by up to twenty percent.",
               ["supervise", "surmise", "lower", "reduce"], 3, "Word Replacement", "'Reduce consumption by up to twenty percent' (exact target, not 'minimise').", directions=rep_dir),
        make_q(PID, 7, "Word Replacement", "The announcement of an unexpected bonus led to great «tumult» among the staff.",
               ["merriment", "trepidation", "upheaval", "uproar"], 0, "Word Replacement", "An unexpected bonus brings 'merriment' (joy/cheerfulness), not disorder ('tumult').", directions=rep_dir),
        make_q(PID, 8, "Word Replacement", "The «scurrilous» remarks in the article were met with great joy by the leadership of the company.",
               ["laudatory", "reviling", "scathing", "upbraiding"], 0, "Word Replacement", "Remarks met with 'great joy' must be 'laudatory' (praising), not 'scurrilous' (abusive).", directions=rep_dir),
        make_q(PID, 9, "Word Replacement", "His inappropriate behaviour earned «plaudits» from his colleagues.",
               ["sanctimoniousness", "triumph", "opprobrium", "banter"], 2, "Word Replacement", "Inappropriate behaviour earns 'opprobrium' (harsh criticism/disgrace), not 'plaudits' (praise).", directions=rep_dir),
        make_q(PID, 10, "Word Replacement", "The «enormity» of the mountain range stunned the visitors to the hill station.",
               ["eternity", "enormousness", "extremity", "simulacrum"], 1, "Word Replacement", "'Enormousness' = vastness/huge size; 'enormity' strictly denotes grave evil/seriousness.", directions=rep_dir),
    ]

    # 2. Spotting Errors (Q11-20)
    err_dir = "Identify the part (a), (b), or (c) containing an error, or (d) for No error."
    errors = [
        make_q(PID, 11, "Spotting Errors", "The accusation of abatement to the crime (a) / that had been levelled at him (b) / was eventually not proven in court. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 0, "Error Spotting", "Wrong word: 'abetment' (encouraging a crime), not 'abatement' (reduction).", directions=err_dir),
        make_q(PID, 12, "Spotting Errors", "The unintentional mistakes (a) / made by the clerical staff (b) / was overlooked by the officer. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Plural subject 'mistakes' requires 'were overlooked' (not 'was').", directions=err_dir),
        make_q(PID, 13, "Spotting Errors", "The opening batsman was famous (a) / for the imperial stokes (b) / he played on the cricket field. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 1, "Error Spotting", "Spelling/word error: 'imperious strokes' (or 'strokes', not 'stokes').", directions=err_dir),
        make_q(PID, 14, "Spotting Errors", "Each student was meant to receive (a) / an equal share of the scholarship but the eventual distribution (b) / was found to be iniquitous. (c) / No error. (d)",
               ["Part (a)", "(b)", "(c)", "No error"], 3, "Error Spotting", "Grammatically correct ('iniquitous' = unfair/unjust).", directions=err_dir),
        make_q(PID, 15, "Spotting Errors", "No one turned up (a) / to claim the stowed away piece of baggage (b) / which was discovered on the luggage compartment of the bus. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Wrong preposition: 'in the luggage compartment' (not 'on').", directions=err_dir),
        make_q(PID, 16, "Spotting Errors", "Certain animals have a tendency (a) / to communicate only with (b) / its own species and none other. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Plural 'Certain animals' requires 'their own species' (not 'its').", directions=err_dir),
        make_q(PID, 17, "Spotting Errors", "As soon as the clock (a) / chimed to announce the hour at midnight (b) / she sprung up from her bed. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Simple past of 'spring' is 'sprang' ('sprung' is the past participle).", directions=err_dir),
        make_q(PID, 18, "Spotting Errors", "There are people who are likely (a) / to fraternise with their (b) / own community yet none other. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Use 'and no other' / 'but no other' (not 'yet none other').", directions=err_dir),
        make_q(PID, 19, "Spotting Errors", "The mime show attracted (a) / a huge audience despite the high price of tickets (b) / which defied the purpose of the public event. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 2, "Error Spotting", "Wrong verb: 'defeated the purpose' (not 'defied the purpose').", directions=err_dir),
        make_q(PID, 20, "Spotting Errors", "He was unable to recall (a) / where he had hanged his shirt (b) / after returning home from office. (c) / No error. (d)",
               ["Part (a)", "Part (b)", "Part (c)", "No error"], 1, "Error Spotting", "Objects are 'hung' ('hanged' is only for execution by hanging).", directions=err_dir),
    ]
    # Standardize Q14 option labels cleanly:
    errors[3]["options"] = ["Part (a)", "Part (b)", "Part (c)", "No error"]

    # 3. Fill in the Blanks (Q21-25)
    fib_dir = "Fill in the blank with the most appropriate preposition, determiner or phrasal verb."
    fib = [
        make_q(PID, 21, "Fill in the Blanks", "There is no truth in ________ claims even though they have been cleverly stated.", ["thus", "there", "supposed", "these"], 3, "Determiners", "Plural 'claims' takes demonstrative 'these'.", directions=fib_dir),
        make_q(PID, 22, "Fill in the Blanks", "The bridge was intended to allow people to cross ________ to the other side of the river and get to work.", ["on", "over", "across", "down"], 1, "Prepositions", "'Cross over to the other side' is idiomatic (avoiding 'cross across' redundancy).", directions=fib_dir),
        make_q(PID, 23, "Fill in the Blanks", "I shall not rest ________ I have gone to the bottom of this matter and found the truth.", ["after", "while", "for", "until"], 3, "Conjunctions", "'Until' denotes the time point ending the negation.", directions=fib_dir),
        make_q(PID, 24, "Fill in the Blanks", "There are several reasons behind my choice of location ________ the family visit.", ["to", "in", "for", "from"], 2, "Prepositions", "'Location for the family visit'.", directions=fib_dir),
        make_q(PID, 25, "Fill in the Blanks", "All human beings ought to have a moral centre to fall back ________ in times of crisis.", ["on", "into", "over", "along"], 0, "Phrasal Verbs", "Phrasal verb: 'fall back on' = rely on in difficulty.", directions=fib_dir),
    ]

    # 4. Similar Sounding Words (Q26-30)
    ssw_dir = "Identify in which sentence(s) the similar-sounding words are used correctly."
    ssw = [
        make_q(PID, 26, "Similar Sounding Words",
               "Pare, Pair, Pear.\n1. It is important to «pare» the branches of a tree to prevent excessive growth.\n2. The «pair» of trees looked identical from a distance.\n3. The «pear» tree was revered by the children of the locality for the bounty it offered each year.",
               ["1 and 2 only", "2 and 3 only", "3 only", "1, 2 and 3"], 3, "Homophones / Usage", "All three usages — pare (trim), pair (two), pear (fruit) — are correct.", directions=ssw_dir),
        make_q(PID, 27, "Similar Sounding Words",
               "Séance, Sconce, Scone.\n1. Those who practise spiritualism are at times seen to participate in a «séance».\n2. They enjoyed eating the «sconce» that were served to them in the exclusive club.\n3. The «scone» reading on the graph indicated the correct value output of the experiment.",
               ["1 and 2 only", "2 only", "1 only", "1, 2 and 3"], 2, "Homophones / Usage", "Only 1 (séance = spiritualist meeting) is correct; 2 means 'scone' (baked cake), not 'sconce' (wall light).", directions=ssw_dir),
        make_q(PID, 28, "Similar Sounding Words",
               "Truism, Altruism.\n1. That one has to reap what one sows is a «truism».\n2. The «altruism» uttered by the seer covered the higher levels of spiritual knowledge.",
               ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 0, "Homophones / Usage", "Only 1 ('truism' = obvious truth) is correct; 'altruism' means selfless concern for others and cannot be 'uttered'.", directions=ssw_dir),
        make_q(PID, 29, "Similar Sounding Words",
               "Consequent, Consequence.\n1. «Consequent» to the decisions taken by the committee a new set of procedures was brought into force.\n2. The past is of little «consequence» when one is willing to bravely face the challenges of the future.",
               ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"], 2, "Homophones / Usage", "Both 'consequent to' (following) and 'of little consequence' (importance) are correct.", directions=ssw_dir),
        make_q(PID, 30, "Similar Sounding Words",
               "Seize, Cease, Crease.\n1. The customs department decided to «seize» the consignment of contraband goods.\n2. To improve relations the two parties decided that the hostilities between them should «cease».\n3. Military personnel are required to be attired in trousers with a knife-edge-like «crease».",
               ["1 and 2 only", "3 only", "2 and 3 only", "1, 2 and 3"], 3, "Homophones / Usage", "All three — seize (confiscate), cease (stop), crease (fold line) — are correct.", directions=ssw_dir),
    ]

    # 5. Idioms and Proverbs (Q31-40)
    idiom_dir = "Select the meaning of the given idiom or proverb."
    idioms = [
        make_q(PID, 31, "Idioms and Proverbs", "Listen with half an ear", ["Not pay full attention", "Being impartial", "Being imperious", "Listening with ironic distaste"], 0, "Idioms & Phrases", "Listen casually without full attention.", directions=idiom_dir),
        make_q(PID, 32, "Idioms and Proverbs", "Dyed in the wool", ["Changing notions because of a fluffy mind", "Assuming a different colour", "Adapting to conditions", "Unchanging and firm in belief and conviction"], 3, "Idioms & Phrases", "Firmly fixed in beliefs or habits.", directions=idiom_dir),
        make_q(PID, 33, "Idioms and Proverbs", "Let sleeping dogs lie", ["Let things remain as they are because of laziness", "Not interfere in situations where interference may exacerbate matters", "Not stoke a dangerous situation", "Lie about the past"], 1, "Idioms & Phrases", "Avoid stirring up past conflicts or causing trouble unnecessarily.", directions=idiom_dir),
        make_q(PID, 34, "Idioms and Proverbs", "A stitch in time saves nine", ["Tying up complex matters with clever manoeuvres", "Poking at something repeatedly to rescue a situation", "Making unlikely connections among disparate subjects", "Timely addressal of a problem prevents future exacerbation of the same"], 3, "Idioms & Phrases", "Fixing a small problem early prevents it from becoming much larger.", directions=idiom_dir),
        make_q(PID, 35, "Idioms and Proverbs", "Fight fire with fire", ["Use the same force or strategy of one's opponent to counter them", "Use incendiary tactics to destroy by fire", "Add fuel to further escalate a fiery situation", "Scorch one's opponent with a barrage of firing"], 0, "Idioms & Phrases", "Counter an opponent using the same tactics or weapons they use.", directions=idiom_dir),
        make_q(PID, 36, "Idioms and Proverbs", "Straight and narrow", ["Be excessively careful", "Honest and morally acceptable way of being", "Follow the straight path defined by society", "To not deviate from one's goal"], 1, "Idioms & Phrases", "A proper, honest, law-abiding way of living.", directions=idiom_dir),
        make_q(PID, 37, "Idioms and Proverbs", "Someone's ears are burning", ["The feeling when someone thinks others are talking about them", "Being excessively jealous of others", "Being angry due to unfair criticism", "Itching to enter into an argument"], 0, "Idioms & Phrases", "Idiom referring to the sensation that others are talking about you.", directions=idiom_dir),
        make_q(PID, 38, "Idioms and Proverbs", "Turn one's stomach", ["Being nauseated by something or someone", "Being plagued by a stomach upset", "Unable to cope with the changes", "Switch sides while asleep"], 0, "Idioms & Phrases", "Make someone feel sickened or disgusted.", directions=idiom_dir),
        make_q(PID, 39, "Idioms and Proverbs", "The world is your oyster", ["You have all the opportunity to obtain what you wish from life", "Life is a precious gift", "Life is a puzzle you cannot ever unravel", "The world will dazzle you if you are not careful"], 0, "Idioms & Phrases", "You are in a position to seize any opportunity you want.", directions=idiom_dir),
        make_q(PID, 40, "Idioms and Proverbs", "Cast one's bread upon the waters", ["To dilute one's intentions", "To do good without seeking reward", "To while away one's time in unfruitful activity", "To misdirect one's efforts in life"], 1, "Idioms & Phrases", "Do generous deeds without expecting an immediate return.", directions=idiom_dir),
    ]

    # 6. Sentence Co-relationship (Q41-50)
    cr_dir = "Select the co-relationship of the second statement (S2) to the first (S1)."
    cr = [
        make_q(PID, 41, "Sentence Co-relationship", "S1. The snowy albatross is among the largest birds that fly in the world.\nS2. It has the widest wingspan among all birds, with lengths reaching up to 12 feet.\nThe second statement:",
               ["contradicts the first", "contrasts with the first", "confirms the first", "reinforces the first"], 3, "Sentence Co-relationship", "Specific wingspan detail strengthens/reinforces S1.", directions=cr_dir),
        make_q(PID, 42, "Sentence Co-relationship", "S1. A scientific theory is first proposed as a hypothesis.\nS2. After it is subjected to inquiry and is proven, it becomes a thesis.\nThe second statement:",
               ["proves the first", "hypothesises the first", "challenges the burden of proof", "extends the first"], 3, "Sentence Co-relationship", "Describes the next stage of the process — extends S1.", directions=cr_dir),
        make_q(PID, 43, "Sentence Co-relationship", "S1. The manhunt for the perpetrator of the crime spread across the entire state.\nS2. There was deep public anger triggered by the enormity of the crime.\nThe second statement:",
               ["is a precursor to the first", "follows the first", "contradicts the first", "alters the premise of the first"], 0, "Sentence Co-relationship", "Public anger preceded and drove the widespread manhunt (precursor).", directions=cr_dir),
        make_q(PID, 44, "Sentence Co-relationship", "S1. Awareness about one's own personality type is very important.\nS2. Self-awareness is a difficult goal for most people.\nThe second statement:",
               ["contradicts the first", "is contrapuntal vis-a-vis the first", "confirms the first", "contrasts the first"], 3, "Sentence Co-relationship", "Important vs difficult contrasts the two facts (some keys note 'contrapuntal' as equivalent nuance).", directions=cr_dir),
        make_q(PID, 45, "Sentence Co-relationship", "S1. Liberalisation changed the contours of India's economy.\nS2. India is today poised to become one of the top economies of the world.\nThe second statement:",
               ["contradicts the first", "contrasts with the first", "correlates to the first", "coincides with the first"], 2, "Sentence Co-relationship", "S2 is logically connected / correlated to economic liberalisation in S1.", directions=cr_dir),
        make_q(PID, 46, "Sentence Co-relationship", "S1. The final outcome can never be predicted incontrovertibly.\nS2. All outcomes are based on variables that cannot always be fully understood.\nThe second statement:",
               ["fully reinforces the first", "reinforces the first to an extent", "definitely follows the first", "definitely does not follow the first"], 0, "Sentence Co-relationship", "S2 supplies the exact logical basis that fully reinforces S1.", directions=cr_dir),
        make_q(PID, 47, "Sentence Co-relationship", "S1. Mastery over any art form requires years of dedication and perseverance.\nS2. It takes 10,000 hours of practice to become an expert in a field.\nThe second statement:",
               ["is not consistent with the first", "is fully consistent with the first", "is marginally consistent with the first", "is the only possible explanation for the first"], 1, "Sentence Co-relationship", "The 10,000-hour claim aligns fully with S1.", directions=cr_dir),
        make_q(PID, 48, "Sentence Co-relationship", "S1. The beauty of India's democracy rests in the greatness of its Constitution.\nS2. The Constitution of India upholds the collective values of the country's civilizational ethos.\nThe second statement:",
               ["connects with the mention of Indian democracy in the first", "provides a reason for the assertion regarding the Constitution in the first", "contradicts the assertion about democracy in the first", "has no connection with the first"], 1, "Sentence Co-relationship", "Explains why the Constitution is great.", directions=cr_dir),
        make_q(PID, 49, "Sentence Co-relationship", "S1. Roseate is an adjective for the rose flower.\nS2. The rose is a powerful poetic symbol in many languages.\nThe second statement:",
               ["expands the first", "explicates the first", "contrasts the first", "coincides with the first"], 0, "Sentence Co-relationship", "Adds related information about the rose — expands S1.", directions=cr_dir),
        make_q(PID, 50, "Sentence Co-relationship", "S1. The early bird gets the worm.\nS2. To go about one's tasks expeditiously is to achieve one's goals.\nThe second statement:",
               ["makes assertions about the first", "provides a metaphorical reassertion of the first", "reinforces the assumption of the first", "contrasts with the first"], 2, "Sentence Co-relationship", "S2 literally reinforces the core principle/assumption behind the proverb in S1.", directions=cr_dir),
    ]

    # 7. Ordering of Words (Q51-60)
    oow_dir = "Rearrange P, Q, R, S into a meaningful sentence."
    oow = [
        make_q(PID, 51, "Ordering of Words", "(P) considered to be paradigmatic | (Q) sociological study of peasant movements in India | (R) the Telangana peasant revolt against the Nizam of Hyderabad in the 1940s is often | (S) and the only instance worthy of attention in a comparative",
               ["R Q S P", "R Q P S", "R P S Q", "R S P Q"], 2, "Sentence Rearrangement", "R → P → S → Q.", directions=oow_dir),
        make_q(PID, 52, "Ordering of Words", "(P) social movements, nonetheless | (Q) their political institutions, process and parties | (R) one of the major attributes of and with | (S) is their coexistence with national states and",
               ["R Q S P", "R P S Q", "R S P Q", "Q S R P"], 1, "Sentence Rearrangement", "R → P → S → Q (though 'and with' is slightly awkward phrasing from the source booklet).", directions=oow_dir),
        make_q(PID, 53, "Ordering of Words", "(P) most of the minerals are nationalised | (Q) is possible only after the | (R) government grants permission as | (S) extraction of minerals in India",
               ["S Q R P", "S Q P R", "P Q R S", "R Q P S"], 0, "Sentence Rearrangement", "S (extraction of minerals) → Q (possible only after the) → R (government grants permission as) → P (most of the minerals are nationalised).", directions=oow_dir),
        make_q(PID, 54, "Ordering of Words", "(P) radical or limited change and whether they focus on | (Q) along two axes, whether they seek | (R) the entire society or on specific individuals | (S) sociological theories distinguish social movements",
               ["P R S Q", "Q S R P", "R P S Q", "S Q P R"], 3, "Sentence Rearrangement", "S → Q → P → R.", directions=oow_dir),
        make_q(PID, 55, "Ordering of Words", "(P) are more defensive than offensive and | (Q) although most social movements | (R) tend to be temporary, they | (S) are important agents of social transformation",
               ["P Q S R", "Q P R S", "S P Q R", "R S P Q"], 1, "Sentence Rearrangement", "Q → P → R → S.", directions=oow_dir),
        make_q(PID, 56, "Ordering of Words", "(P) in India, the automobile industry | (Q) one of the largest industries | (R) growth during the last two decades | (S) has witnessed impressive",
               ["Q P S R", "S P R Q", "R Q S P", "P Q S R"], 0, "Sentence Rearrangement", "Q → P → S → R (Wait: 'one of the largest industries in India, the automobile industry has witnessed impressive growth...' = QPSR).", directions=oow_dir),
        make_q(PID, 57, "Ordering of Words", "(P) was formed in 1870 to give voice to the demands | (Q) in western India, the Sarvajanik Sabha | (R) and all classes of people were its members | (S) and needs of the people",
               ["Q P R S", "P Q S R", "Q P S R", "R P S Q"], 2, "Sentence Rearrangement", "Q → P (demands) → S (and needs of the people) → R (and all classes...).", directions=oow_dir),
        make_q(PID, 58, "Ordering of Words", "(P) the opportunities to the greater triumphs | (Q) today are but a step towards | (R) the achievements we celebrate | (S) and achievements that await us",
               ["Q R P S", "S P R Q", "P S Q R", "R Q P S"], 3, "Sentence Rearrangement", "R (achievements we celebrate) → Q (today are but a step towards) → P (opportunities to the greater triumphs) → S (and achievements that await us).", directions=oow_dir),
        make_q(PID, 59, "Ordering of Words", "(P) and the vision to carry out a full-scale revolution | (Q) part in revolts against taxes and food | (R) scarcity but they lacked the means, programmes | (S) during British rule peasants often took",
               ["S Q R P", "Q P S R", "R P Q S", "P Q S R"], 0, "Sentence Rearrangement", "S → Q (food) → R (scarcity... programmes) → P (and the vision...).", directions=oow_dir),
        make_q(PID, 60, "Ordering of Words", "(P) its policy and announced reforms | (Q) that the mounting tension was heading | (R) the colonial Government, now seeing | (S) towards a crisis, wisely decided to change",
               ["P Q R S", "R Q S P", "S P R Q", "S Q R P"], 1, "Sentence Rearrangement", "R (now seeing) → Q (mounting tension was heading) → S (towards a crisis, wisely decided to change) → P (its policy and announced reforms).", directions=oow_dir),
    ]

    # 8. Ordering of Sentences (Q61-70)
    oos_dir = "Arrange P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 61, "Ordering of Sentences",
               "S1: The minimum thermometer has a large bore and its fluid is colourless alcohol.\n"
               "P: When the meniscus moves up the bore it leaves the index behind to register the lowest temperature.\n"
               "Q: Resetting the dumbbell of the minimum thermometer is accompanied by the action of inverting the stem until the index slides down to the meniscus.\n"
               "R: A tiny, dark index in the shape of a long dumbbell is placed in the bore below the top of the alcohol column.\n"
               "S: It is mounted horizontally and as the alcohol contracts with the decreasing temperature the meniscus of the alcohol pulls the index down.\n"
               "S6: The daily temperature is recorded since a permanent, continuous record of temperature is desired.",
               ["Q S R P", "Q P R S", "S Q R P", "S R Q P"], 0, "Para Jumbles",
               "Among the printed options QSRP best preserves the flow (note ideal physics order is RSPQ, not printed).", review_required=True, review_reason="Ideal physical order (R-S-P-Q) is not among the 4 printed options; Q-S-R-P is selected.", directions=oos_dir),
        make_q(PID, 62, "Ordering of Sentences",
               "S1: The Cretaceous Period extends from about 146 million years ago to 65 million years ago.\n"
               "P: Apart from deposits this period is marked by the transgression of the sea and outpouring of huge quantity of lava so as to form the Deccan trap and intrusion of plutonic rocks such as gabbro and granite.\n"
               "Q: Towards the end of the Cretaceous Period the peninsula was affected by intense volcanic activity.\n"
               "R: This outpouring has been very widely distributed in the country with divergent facies of deposits being found in different parts of India.\n"
               "S: In contrast to the relatively newer Himalayas, these facies that are found in different parts of India are much older in origin.\n"
               "S6: During this period, enormous quantity of basaltic lava was poured out to the surface assuming a great thickness of over three thousand meters.",
               ["Q S R P", "Q P R S", "P R S Q", "P Q S R"], 2, "Para Jumbles",
               "P (outpouring of lava) → R (this outpouring... divergent facies) → S (these facies...) → Q (intense volcanic activity → S6).", directions=oos_dir),
        make_q(PID, 63, "Ordering of Sentences",
               "S1: The Central Indian Highlands known as the Vindhyan Mountains occupy a large basin extending from Chittorgarh in the west to Sasaram and Dehri-on-Sone in the east.\n"
               "P: One branch of the basin extends from Sasaram to Hoshangabad\n"
               "Q: In some of the exposures of the Vindhyan Systems are found diamond-bearing conglomerates.\n"
               "R: This branch of this basin occupies a large continuous area stretching over one lakh square kilometre from the Chambal to the Sone.\n"
               "S: Several isolated exposures of sedimentary rocks occur in the Bastar area of Chhattisgarh.\n"
               "S6: The Panna District of Madhya Pradesh and the Kurnool District of Andhra Pradesh are well-known for diamond production.",
               ["P R S Q", "Q P R S", "S P Q R", "P Q S R"], 0, "Para Jumbles",
               "P (one branch) → R (this branch) → S (isolated exposures) → Q (diamond-bearing conglomerates → S6 diamond production).", directions=oos_dir),
        make_q(PID, 64, "Ordering of Sentences",
               "S1: Drought is a continuous and lengthy period during which no significant rainfall is recorded during the rainy season.\n"
               "P: This definition however, does not apply to Mawsynram and Cherrapunji, where even one week recording less than 0.25 mm of rainfall may be considered as a drought period.\n"
               "Q: In general, the areas recording less than 60 cm of rainfall annually and in which the variability of rainfall is more than 20 per cent are the drought prone areas in India.\n"
               "R: In India, the Meteorological Department has defined drought as a period of at least 22 consecutive days on none of which is there more than 0.25 mm of rainfall.\n"
               "S: Areas where the variability of rainfall varies between 20 to 60 per cent are the chronic drought prone areas.\n"
               "S6: In India, droughts are more frequent in the areas where the average annual rainfall is less than 60 cm and the variability of rainfall is over 20 per cent.",
               ["Q R P S", "S P Q R", "P Q S R", "R P Q S"], 3, "Para Jumbles",
               "R (defines drought) → P (this definition does not apply to Mawsynram) → Q (in general <60 cm) → S (chronic drought prone areas).", directions=oos_dir),
        make_q(PID, 65, "Ordering of Sentences",
               "S1: The definition of large farmers differs from state to state in India.\n"
               "P: In the initial phase of the Green Revolution, the large farmers were able to adopt the High Yielding Varieties easily.\n"
               "Q: The new varieties increased their savings, both to buy machinery that can displace labour and to purchase more land.\n"
               "R: For example, a farmer having 10 acres in Kerala is a large farmer, while in Rajasthan, Punjab and Haryana he falls under the category of a small or medium farmer.\n"
               "S: All the studies conducted in areas where Green Revolution is a success show that the large farmers have been the main gainers of the package programme.\n"
               "S6: This trend increased the income base of those who were already relatively well-off and better placed in society.",
               ["Q P R S", "R S P Q", "P Q S R", "S Q R P"], 1, "Para Jumbles",
               "R (for example, 10 acres in Kerala) → S (studies show large farmers main gainers) → P (adopted HYVs easily) → Q (new varieties increased savings → S6).", directions=oos_dir),
        make_q(PID, 66, "Ordering of Sentences",
               "S1: The Great Depression was a period of unemployment, low profits, low prices of goods, high poverty and a stand-still trade market that affected the entire world.\n"
               "P: It began around 1929 and lasted till the mid-1930s.\n"
               "Q: Though the stock market crash of 1929 did not cause the Depression, it certainly increased the difficulty of recovery.\n"
               "R: The worst hit sectors were heavy industry, agriculture, mining and logging.\n"
               "S: The Depression ended in 1935 and led to major political initiatives.\n"
               "S6: Most notably among these was the New Deal, which involved large scale federal relief programmes, aid to agriculture, support for labour unions, etc.",
               ["Q P R S", "S Q P R", "P R Q S", "S Q R P"], 2, "Para Jumbles",
               "P (began 1929) → R (worst hit sectors) → Q (1929 crash) → S (ended 1935, political initiatives → S6 New Deal).", directions=oos_dir),
        make_q(PID, 67, "Ordering of Sentences",
               "S1: Resources are essential for sustenance as well as for development.\n"
               "P: Over-exploitation and unplanned consumption of resources for development, however, are leading to their depletion.\n"
               "Q: These consequences can be tackled by adopting resource conservation as a means to manage and save resources for a better future.\n"
               "R: Such depletion has socio-economic and environmental consequences.\n"
               "S: Conservation of resources means efficiently using resources that are needed now, without harming future prospects.\n"
               "S6: Conservation does not prohibit the use of resources but emphasises judicious and planned use of natural resources.",
               ["Q P R S", "S Q P R", "P R Q S", "S Q R P"], 2, "Para Jumbles",
               "P (depletion) → R (such depletion has consequences) → Q (these consequences tackled by conservation) → S (defines conservation → S6).", directions=oos_dir),
        make_q(PID, 68, "Ordering of Sentences",
               "S1: Land is a very important resource.\n"
               "P: It is therefore an important asset that needs to be used with care and concern because it is finite in nature.\n"
               "Q: All over the world, land supports natural vegetation, wildlife, human life, economic activities, and communication and transport systems.\n"
               "R: Hence, land is of great significance for all nations.\n"
               "S: In consequence to all of these, careful planning of land use assumes the utmost significance.\n"
               "S6: India has a vast landmass but it is important to ensure careful planning in the utilization of its land resources.",
               ["Q R P S", "S Q P R", "Q P S R", "S Q R P"], 0, "Para Jumbles",
               "Q (supports vegetation, life...) → R (hence great significance) → P (therefore finite asset) → S (careful planning → S6).", directions=oos_dir),
        make_q(PID, 69, "Ordering of Sentences",
               "S1: The National Forest Policy (1952) has outlined that the desired forest area of a country must be at least 33 per cent of the geographical area.\n"
               "P: However the present forest cover is only 23 per cent, much lower than the desired percentage.\n"
               "Q: This was felt to be necessary for maintaining the ecological balance.\n"
               "R: Some land is termed as wasteland; this includes rocky, arid and desert areas.\n"
               "S: This creates difficulties for millions of people who live in the fringe areas of forests and depend upon the forests for their livelihood.\n"
               "S6: Some land is termed as land put to other non-agricultural uses; this includes settlements, roads, railways, industries, etc.",
               ["P Q R S", "S Q P R", "Q S P R", "Q P S R"], 3, "Para Jumbles",
               "Q (33% necessary for ecological balance) → P (however present cover only 23%) → S (creates difficulties) → R (wasteland → S6 other non-agricultural uses).", directions=oos_dir),
        make_q(PID, 70, "Ordering of Sentences",
               "S1: Trade and transport have been very significant in the progress of human life.\n"
               "P: For a long time trade and transport moved within the restricted boundaries of space and time.\n"
               "Q: This has been made possible by the development of a fast and efficient transport and communication system.\n"
               "R: However, with the developments in the field of science and technology, trade and transport have spread all over the world.\n"
               "S: The world has, as a consequence, become one big village and distances have become immaterial or, to be more precise, distances seem to have shrunk.\n"
               "S6: Thus, trade transport and communication complement each other.",
               ["P S Q R", "P R S Q", "Q S P R", "S Q R P"], 1, "Para Jumbles",
               "P (restricted boundaries) → R (however, with S&T spread globally) → S (world became one big village) → Q (made possible by fast transport & communication → S6).", directions=oos_dir),
    ]

    # 9. Match List I with List II (Q71-80)
    mt_dir = "Match List I with List II (Code order: A B C D)."
    mt = [
        make_q(PID, 71, "Match the Following", "I: A. Vernacular, B. Rhetoric, C. Parlance, D. Jargon | II: 1. Language intended to influence people; 2. Language of ordinary people; 3. Language used for a specialized communication; 4. Language used by a particular group of people.",
               ["3 4 1 2", "2 1 4 3", "2 4 1 3", "3 1 4 2"], 1, "Matching List", "Vernacular=2, Rhetoric=1, Parlance=4, Jargon=3 → 2 1 4 3.", directions=mt_dir),
        make_q(PID, 72, "Match the Following", "I: A. Internecine, B. Revoke, C. Exonerate, D. Venerable | II: 1. Officially cancelling the power of an agreement; 2. To clear someone officially from an earlier accusation; 3. Things occurring between people of same community; 4. Valued and respected.",
               ["3 1 2 4", "3 2 1 4", "4 2 1 3", "4 1 2 3"], 0, "Matching List", "Internecine=3, Revoke=1, Exonerate=2, Venerable=4 → 3 1 2 4.", directions=mt_dir),
        make_q(PID, 73, "Match the Following", "I: A. Atonement, B. Sacrilege, C. Clawback, D. Bandwagon | II: 1. Retrieving money already paid; 2. Contaminating a holy place; 3. Involvement of a large number of people in something; 4. Making amends for mistakes.",
               ["3 1 2 4", "3 2 1 4", "4 2 1 3", "4 1 2 3"], 2, "Matching List", "Atonement=4, Sacrilege=2, Clawback=1, Bandwagon=3 → 4 2 1 3.", directions=mt_dir),
        make_q(PID, 74, "Match the Following", "I: A. Felony, B. Restitution, C. Chagrin, D. Diatribe | II: 1. A long written piece of criticism; 2. To return a lost or stolen article; 3. Serious crime; 4. Distressed on account of humiliation.",
               ["1 2 4 3", "1 4 2 3", "3 2 4 1", "3 4 2 1"], 2, "Matching List", "Felony=3, Restitution=2, Chagrin=4, Diatribe=1 → 3 2 4 1.", directions=mt_dir),
        make_q(PID, 75, "Match the Following", "I: A. Wrangle, B. Wacky, C. Codex, D. Postscript | II: 1. Additional piece of information added to the main text; 2. Amusing and strange; 3. Complicated and prolonged argument; 4. An ancient text.",
               ["1 4 2 3", "1 2 4 3", "3 4 2 1", "3 2 4 1"], 3, "Matching List", "Wrangle=3, Wacky=2, Codex=4, Postscript=1 → 3 2 4 1.", directions=mt_dir),
        make_q(PID, 76, "Match the Following", "I: A. Inveterate, B. Sangfroid, C. Oracy, D. Interment | II: 1. Something that always happens; 2. Ability to express well in speech; 3. Ability to stay calm in difficult situation; 4. Burying the dead.",
               ["1 2 3 4", "1 3 2 4", "4 2 3 1", "4 3 2 1"], 1, "Matching List", "Inveterate=1, Sangfroid=3, Oracy=2, Interment=4 → 1 3 2 4.", directions=mt_dir),
        make_q(PID, 77, "Match the Following", "I: A. Ex gratia, B. Suo moto, C. Arraignment, D. Locus standi | II: 1. The right or capacity to bring an action; 2. Something that is done for free; 3. On his own motion; 4. To state the charges in a court of law.",
               ["2 4 3 1", "2 3 4 1", "1 2 4 3", "1 4 2 3"], 1, "Matching List", "Ex gratia=2, Suo moto=3, Arraignment=4, Locus standi=1 → 2 3 4 1.", directions=mt_dir),
        make_q(PID, 78, "Match the Following", "I: A. Fait accompli, B. Hedonism, C. Hoplarchy, D. Ochlocracy | II: 1. Something already decided with no option to deny; 2. Government by the military; 3. Government by the mobs; 4. Pertaining to pleasure.",
               ["3 2 4 1", "3 4 2 1", "1 2 4 3", "1 4 2 3"], 3, "Matching List", "Fait accompli=1, Hedonism=4, Hoplarchy=2, Ochlocracy=3 → 1 4 2 3.", directions=mt_dir),
        make_q(PID, 79, "Match the Following", "I: A. Nadir, B. Rhapsody, C. Amble, D. Pittance | II: 1. Walking slowly; 2. Very small amount of money; 3. Lowest point of something; 4. Written or spoken expressions of praise.",
               ["3 4 1 2", "2 1 4 3", "2 4 1 3", "3 1 4 2"], 0, "Matching List", "Nadir=3, Rhapsody=4, Amble=1, Pittance=2 → 3 4 1 2.", directions=mt_dir),
        make_q(PID, 80, "Match the Following", "I: A. Damp squib, B. Excerpt, C. Rostrum, D. Scourge | II: 1. Small raised platform on a stage; 2. Something that causes a great deal of trouble; 3. Situations or events that are less impressive than expected; 4. Small part of a longer text, film or musical piece.",
               ["3 4 1 2", "2 1 4 3", "2 4 1 3", "3 1 4 2"], 0, "Matching List", "Damp squib=3, Excerpt=4, Rostrum=1, Scourge=2 → 3 4 1 2.", directions=mt_dir),
    ]

    # 10. Usage Count (Q81-85)
    uc_dir = "Determine in how many sentences (S1, S2, S3) the word in «guillemets» is used correctly."
    uc = [
        make_q(PID, 81, "Word Usage Count", "S1: The «cuneiform» pattern in the arch of the temples give them a grand appearance.\nS2: «Cuneiform» literally means wedge-shaped, and is an ancient form of writing on clay.\nS3: «Cuneiform»-shaped geographical features across the desert bear the mark of vigorous wind erosion.",
               ["1", "2", "3", "None"], 2, "Word Usage", "All three correctly use 'cuneiform' (wedge-shaped).", directions=uc_dir),
        make_q(PID, 82, "Word Usage Count", "S1: He displayed real «chutzpah» while facing the belligerent opposition all by himself.\nS2: The lawyer displayed rare «chutzpah» in presenting tectonic evidence in court that changed the track of the case entirely.\nS3: He ran with «chutzpah» to secure first prize at the award ceremony.",
               ["1", "2", "3", "None"], 1, "Word Usage", "'Chutzpah' (audacity/nerve) is appropriate in S1 and S2, but awkward for running speed in S3 → 2.", directions=uc_dir),
        make_q(PID, 83, "Word Usage Count", "S1: It was «quotidian» on account of the courtiers to take great pains to maintain the dignity of the ailing monarch.\nS2: The rules of conduct of the highest judiciary are «quotidian» principles on which rest the very foundations of justice and democracy.\nS3: His «quotidian» life is, contrary to what people think, rather unexciting.",
               ["1", "2", "3", "None"], 0, "Word Usage", "'Quotidian' means daily/everyday — only S3 uses it correctly.", directions=uc_dir),
        make_q(PID, 84, "Word Usage Count", "S1: The «moribund» state of the decaying colony depressed everyone.\nS2: The strength of the collective remained «moribund» despite attempts at scuttling unity.\nS3: Driven by a common purpose, the «moribund» group decided it would prevail notwithstanding of the adverseness of the situation.",
               ["1", "2", "3", "None"], 0, "Word Usage", "'Moribund' = dying/in terminal decline — only S1 uses it correctly.", directions=uc_dir),
        make_q(PID, 85, "Word Usage Count", "S1: The Gangetic plains are blessed with historically-significant «fecundity» on account of its rich soil.\nS2: The couple sought blessings at the temple that was believed to possess the power to transform childlessness into «fecundity».\nS3: The grass across the prairies made the landscape appear particularly «fecund», with cattle grazing by the thousands.",
               ["1", "2", "3", "None"], 2, "Word Usage", "All three sentences properly use 'fecundity/fecund' (fertility/fruitfulness).", directions=uc_dir),
    ]

    # 11. Discourse Marker (Q86-90)
    dm_dir = "Identify the most appropriate discourse marker/expression."
    dm = [
        make_q(PID, 86, "Discourse Markers", "________, the process by which the State took over from the Church the registration of births, death, and marriages was complete by 1792 in Europe.", ["Besides", "However", "Later", "Instead"], 1, "Discourse Markers", "'However' introduces a contrasting historical observation (standard CDS usage).", directions=dm_dir),
        make_q(PID, 87, "Discourse Markers", "________, the matter cannot be settled that easily.", ["Unevenly", "Unfortunately", "Unfortunate", "Whatever"], 1, "Discourse Markers", "Sentence adverb 'Unfortunately' fits the negative outcome.", directions=dm_dir),
        make_q(PID, 88, "Discourse Markers", "________, the leader's comments came a day after the party's performance in the region was not encouraging.", ["Despite", "Engagingly", "Moreover", "Endearingly"], 2, "Discourse Markers", "'Moreover' is the only valid discourse marker here (grammatically).", directions=dm_dir),
        make_q(PID, 89, "Discourse Markers", "________, the squad also has a couple of new faces who are equally well-qualified to play the forthcoming match.", ["While", "Because of", "Meanwhile", "Kind of"], 2, "Discourse Markers", "'Meanwhile' smoothly introduces a parallel point.", directions=dm_dir),
        make_q(PID, 90, "Discourse Markers", "The Principal was addressing the students on ways and means of conducting the sports meet of the college. ________, responding to the opinion of one of the athletes, she wanted to learn about how more sports could be included in the meet.", ["In spite of", "While", "Still", "Further"], 3, "Discourse Markers", "'Further' adds the next related point.", directions=dm_dir),
    ]

    # 12. Paired Words (Q91-95)
    pw_dir = "Select the option that most appropriately describes the meaning of both words."
    pw = [
        make_q(PID, 91, "Paired Words", "Elicit and Illicit",
               ["Elicit is a verb meaning forbidden by law. Illicit is an adjective meaning draw a reaction from someone.",
                "Elicit is an adverb meaning to draw a reaction from someone. Illicit is a determiner meaning forbidden by law.",
                "Elicit is a verb meaning to draw a reaction from someone. Illicit is an adjective meaning forbidden by law.",
                "Elicit is an adverb meaning forbidden by law. Illicit is an adjective meaning to draw a reaction from someone."], 2, "Paired Words", "Elicit (verb) = evoke/draw out; Illicit (adj) = unlawful.", directions=pw_dir),
        make_q(PID, 92, "Paired Words", "Ensure and Insure",
               ["Ensure is a transitive verb meaning to make something certain. Insure is a transitive verb meaning to make certain by taking necessary precaution.",
                "Ensure is a determiner meaning to make something certain. Insure is a determiner meaning to make certain by taking necessary precaution.",
                "Ensure is a determiner meaning to make certain by taking necessary precaution. Insure is a determiner to make something certain.",
                "Ensure is an adjective meaning to make certain by taking necessary precaution. Insure is a conjunction to make something certain."], 0, "Paired Words", "Both 'ensure' and 'insure' are transitive verbs.", directions=pw_dir),
        make_q(PID, 93, "Paired Words", "Imitated and Intimated",
               ["Imitate is a pronoun meaning take or follow as a model. Intimate is a noun meaning closely acquainted.",
                "Imitate is an adjective meaning closely acquainted. Intimate is a verb meaning take or follow as a model.",
                "Imitate is an interjection meaning take or follow as a model. Intimate is an adverb meaning closely acquainted.",
                "Imitate is a verb meaning take or follow as a model. Intimate is an adjective meaning closely acquainted."], 3, "Paired Words", "Imitate (verb) = copy/follow; Intimate (adj) = closely acquainted.", directions=pw_dir),
        make_q(PID, 94, "Paired Words", "Compare and Compere",
               ["Compare is an adjective and it means to estimate or measure something. Compere is a determiner and it refers to the person who introduces the performers.",
                "Compare is a verb and it means to estimate or measure something. Compere is a noun and it refers to the person who introduces the performers.",
                "Compare is a verb and it refers to the person who introduces the performers. Compere is a noun and it means to estimate or measure something.",
                "Compare is a conjunction and it means to estimate or measure something. Compere is an auxiliary verb and it refers to the person who introduces the performers."], 1, "Paired Words", "Compare (verb) = examine similarities/differences; Compere (noun) = host/presenter.", directions=pw_dir),
        make_q(PID, 95, "Paired Words", "Precept and Percept",
               ["Precept is a verb and it means a general rule intended to regulate behaviour. Percept is an adjective and it means an object of perception.",
                "Precept is a pronoun and it means a general rule intended to regulate behaviour. Percept is an adjective and it means an object of perception.",
                "Precept is a noun and it means a general rule intended to regulate behaviour. Percept is a noun and it means an object of perception.",
                "Precept is a noun and it means an object of perception. Percept is a noun and it means a general rule intended to regulate behaviour."], 2, "Paired Words", "Both are nouns: Precept = guiding rule; Percept = object of perception.", directions=pw_dir),
    ]

    # 13. Correct Word Usage (Q96-100)
    cwu_dir = "Select the only sentence in which the given word is used correctly."
    cwu = [
        make_q(PID, 96, "Correct Word Usage", "Practice",
               ["He would practice for his basketball match for hours every day.",
                "Our neighbour has been practicing acupuncture for a long time.",
                "As she practiced, the sound of music filled the halls.",
                "It is a not good practice to repeat old mistakes."], 3, "Word Usage",
               "In British/Indian English, 'practice' is the noun (verb is 'practise'). Note option (d) has minor print order 'a not good' instead of 'not a good', but it is the only noun usage.", directions=cwu_dir),
        make_q(PID, 97, "Correct Word Usage", "Immensely",
               ["Savita felt immensely happy when she got promoted as one of the Directors.",
                "Ravi's contribution was immensely to the successful completion of the project.",
                "Some countries produce oil immensely which impact the world economy.",
                "He boasts of eating breakfast immensely and falls sick often."], 0, "Word Usage", "'Immensely happy' properly uses the adverb to modify an adjective.", directions=cwu_dir),
        make_q(PID, 98, "Correct Word Usage", "Insuperable",
               ["The difficulties presented by the situation seemed to be insuperable.",
                "The group went insuperable for weeks during the agitation until the demands were met.",
                "The insuperable element in the whole engagement was the leader herself.",
                "The hostel administration remained insuperable for a month."], 0, "Word Usage", "'Insuperable difficulties' = impossible to overcome.", directions=cwu_dir),
        make_q(PID, 99, "Correct Word Usage", "Amoral",
               ["Murder can be categorized as an amoral act.",
                "We must send out a message that we are not an amoral society.",
                "It is amoral to cheat the one who loves you.",
                "The pursuit of victory at all costs allows for amoral conduct."], 3, "Word Usage", "'Amoral' = lacking a moral sense/unconcerned with right or wrong (not 'immoral', which means evil/wrong).", directions=cwu_dir),
        make_q(PID, 100, "Correct Word Usage", "Emigrate",
               ["Animals emigrate in search of food from place to place.",
                "The family decided to emigrate to a safe and secure country.",
                "Workers emigrate from province to province in search of seasonal jobs.",
                "New laws were being enacted to control emigration into the country."], 1, "Word Usage", "'Emigrate to' = leave one's country to settle permanently in another.", directions=cwu_dir),
    ]

    # 14. Match List I (Parts of Speech) with List II (Q101-110)
    mpos_dir = "Match List I (parts of speech) with List II (example) (Code order: A B C D)."
    mpos = [
        make_q(PID, 101, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Present participle of verb, D. Adjective | II: 1. Intentional, 2. Intention, 3. Intend, 4. Intending.", ["1 3 4 2", "2 4 3 1", "2 3 4 1", "1 4 3 2"], 2, "Parts of Speech", "Intention(2), Intend(3), Intending(4), Intentional(1) → 2 3 4 1.", directions=mpos_dir),
        make_q(PID, 102, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Infinite form of verb, D. Adjective | II: 1. Experimental, 2. Experiment, 3. Experimentation, 4. To experiment.", ["1 4 2 3", "1 2 4 3", "3 4 2 1", "3 2 4 1"], 3, "Parts of Speech", "Experimentation(3), Experiment(2), To experiment(4), Experimental(1) → 3 2 4 1.", directions=mpos_dir),
        make_q(PID, 103, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Gerund, D. Adjective | II: 1. Discriminatory, 2. Discrimination, 3. Discriminate, 4. Discriminating.", ["1 3 4 2", "2 4 3 1", "2 3 4 1", "1 4 3 2"], 2, "Parts of Speech", "Discrimination(2), Discriminate(3), Discriminating(4), Discriminatory(1) → 2 3 4 1.", directions=mpos_dir),
        make_q(PID, 104, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Suppose, 2. Supposed, 3. Supposition, 4. Supposedly.", ["3 4 1 2", "3 1 4 2", "2 1 4 3", "2 4 1 3"], 1, "Parts of Speech", "Supposition(3), Suppose(1), Supposedly(4), Supposed(2) → 3 1 4 2.", directions=mpos_dir),
        make_q(PID, 105, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Justify, 2. Juridical, 3. Justice, 4. Just.", ["2 4 1 3", "2 1 4 3", "3 4 1 2", "3 1 4 2"], 3, "Parts of Speech", "Justice(3), Justify(1), Just(4), Juridical(2) → 3 1 4 2.", directions=mpos_dir),
        make_q(PID, 106, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Straight, 2. Straightest, 3. Straighten, 4. Straightness.", ["2 3 1 4", "2 1 3 4", "4 3 1 2", "4 1 3 2"], 2, "Parts of Speech", "Straightness(4), Straighten(3), Straight(1), Straightest(2) → 4 3 1 2.", directions=mpos_dir),
        make_q(PID, 107, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Gerund, D. Adjective | II: 1. Neglect, 2. Neglectfulness, 3. Neglecting, 4. Negligent.", ["4 3 1 2", "2 1 3 4", "4 1 3 2", "2 3 1 4"], 1, "Parts of Speech", "Neglectfulness(2), Neglect(1), Neglecting(3), Negligent(4) → 2 1 3 4.", directions=mpos_dir),
        make_q(PID, 108, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Forbid, 2. Forbiddingly, 3. Forbiddance, 4. Forbidden.", ["3 1 2 4", "3 2 1 4", "4 2 1 3", "4 1 2 3"], 0, "Parts of Speech", "Forbiddance(3), Forbid(1), Forbiddingly(2), Forbidden(4) → 3 1 2 4.", directions=mpos_dir),
        make_q(PID, 109, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Hardy, 2. Hardness, 3. Harden, 4. Hard.", ["1 3 4 2", "2 3 4 1", "2 4 3 1", "1 4 3 2"], 1, "Parts of Speech", "Hardness(2), Harden(3), Hard(4), Hardy(1) → 2 3 4 1.", directions=mpos_dir),
        make_q(PID, 110, "Match Parts of Speech", "I: A. Noun, B. Verb, C. Adverb, D. Adjective | II: 1. Fastest, 2. Fasten, 3. Fastness, 4. Fast.", ["1 2 4 3", "3 4 2 1", "3 2 4 1", "1 4 2 3"], 2, "Parts of Speech", "Fastness(3), Fasten(2), Fast(4), Fastest(1) → 3 2 4 1.", directions=mpos_dir),
    ]

    # 15. Cloze Passage (Q111-120)
    cloze_p = (
        "[111] ________ by the charm of Nature around him, man has expressed his appreciation of it in works of art "
        "produced by him. This goes back to a time [112] ________ he was still a primitive being. Art [113] ________ "
        "a softening influence on him. The earliest paintings of the prehistoric age in the caves all over the world "
        "give us magnificent examples of the [114] ________ eye and the trained hand in man's savage state. The colours "
        "chosen, the movement [115] ________ and the expressions the pictures are [116] ________ with really make us "
        "marvel, even if all of them are not of the [117] ________ of the paintings at Altamira. The prehistoric cave "
        "paintings in India give us a picture of life in those [118] ________ days of the early man in India. It is a "
        "great and true experience that Kalidasa expresses, when he feels that [119] ________ the happiest man feels "
        "[120] ________ when he sees beautiful things or hears melodious notes."
    )
    cloze_t = "Cloze Passage (Q111–120)"
    cloze = [
        make_q(PID, 111, "Cloze Composition", "Blank [111]:", ["Moved", "Moving", "Having moved", "Moves"], 0, "Cloze Test", "Passive participle: 'Moved by the charm of Nature...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 112, "Cloze Composition", "Blank [112]:", ["then", "when", "till", "for"], 1, "Cloze Test", "Relative adverb 'when' referring to 'a time'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 113, "Cloze Composition", "Blank [113]:", ["has", "have", "has had", "had had"], 2, "Cloze Test", "Ongoing effect from past to present: 'Art has had a softening influence on him.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 114, "Cloze Composition", "Blank [114]:", ["observing", "observance", "observant", "observation"], 2, "Cloze Test", "Adjective 'observant' describes 'eye'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 115, "Cloze Composition", "Blank [115]:", ["portraying", "portray", "portrayed", "portrayal"], 2, "Cloze Test", "Past participle parallel to 'chosen': 'the movement portrayed'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 116, "Cloze Composition", "Blank [116]:", ["suffixed", "suffused", "suffusing", "surfaced"], 1, "Cloze Test", "'Suffused with' = filled/spread throughout with.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 117, "Cloze Composition", "Blank [117]:", ["standard", "standardised", "standards", "stand"], 0, "Cloze Test", "'Of the standard of the paintings at Altamira.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 118, "Cloze Composition", "Blank [118]:", ["far-off", "far", "far-out", "far-fetched"], 0, "Cloze Test", "'Far-off days' = distant past days.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 119, "Cloze Composition", "Blank [119]:", ["even", "for", "with", "still"], 0, "Cloze Test", "'Even the happiest man...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 120, "Cloze Composition", "Blank [120]:", ["elates", "elating", "elated", "excite"], 2, "Cloze Test", "Past-participle adjective: 'feels elated'.", passage=cloze_p, passage_title=cloze_t),
    ]

    write_paper(
        PID,
        "CDS English Paper Set 5 — 120 Questions",
        "Full 120-question CDS English paper (Word Replacement, Errors, Homophones, Idioms, Co-relationship, Match, Cloze)",
        "13–15",
        [
            ("Word Replacement", rep),
            ("Spotting Errors", errors),
            ("Fill in the Blanks", fib),
            ("Similar Sounding Words", ssw),
            ("Idioms and Proverbs", idioms),
            ("Sentence Co-relationship", cr),
            ("Ordering of Words", oow),
            ("Ordering of Sentences", oos),
            ("Match the Following", mt),
            ("Word Usage Count", uc),
            ("Discourse Markers", dm),
            ("Paired Words", pw),
            ("Correct Word Usage", cwu),
            ("Match Parts of Speech", mpos),
            ("Cloze Composition", cloze),
        ],
    )


if __name__ == "__main__":
    build()
