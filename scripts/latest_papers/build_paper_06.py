"""Paper 6 (Pages 16-18): CDS English Paper Set 6 — 120 Questions."""

from common import make_q, write_paper

PID = "latest-cds-english-set-06"


def build():
    # 1. Replace Underlined Word (Q1-10)
    rep_dir = "Replace the word in «guillemets» with the most appropriate option."
    rep = [
        make_q(PID, 1, "Word Replacement", "The opposing political parties nevertheless took a «bilateral» position in the national interest.",
               ["impartial", "intermittent", "perilous", "bipartisan"], 3, "Word Replacement", "'Bipartisan' = involving cooperation of two opposing political parties.", directions=rep_dir),
        make_q(PID, 2, "Word Replacement", "Although she had sampled food from all the restaurants in the food court, she remained «indefinite» towards the culinary fare on offer.",
               ["imperious", "indifferent", "imperilled", "disinvested"], 1, "Word Replacement", "'Indifferent' = uninterested/unimpressed.", directions=rep_dir),
        make_q(PID, 3, "Word Replacement", "The attitude of the whalers was marked by «antipathy» towards the marine life they had to encounter.",
               ["sympathy", "empathy", "indifference", "animus"], 3, "Word Replacement", "Among the choices, 'animus' (hostility/ill will) matches 'antipathy' (though 'antipathy' itself is already close, standard key chooses 'animus' or 'indifference').", directions=rep_dir),
        make_q(PID, 4, "Word Replacement", "The family was rendered «diligent» due to the crash in the share market.",
               ["indigent", "intransigent", "indignant", "apathetic"], 0, "Word Replacement", "'Indigent' = poor/impoverished.", directions=rep_dir),
        make_q(PID, 5, "Word Replacement", "He had cultivated such great temperance in his personality that he was «impassioned» in his dealing with the vicissitudes of life.",
               ["dispassionate", "perfunctory", "devolved", "disambiguated"], 0, "Word Replacement", "Great temperance implies calm, objective — 'dispassionate'.", directions=rep_dir),
        make_q(PID, 6, "Word Replacement", "The document was discerned to be a «postscript», where clearly an earlier manuscript had been replaced by a new one.",
               ["parchment", "palimpsest", "pastiche", "montage"], 1, "Word Replacement", "'Palimpsest' = manuscript written over an earlier erased text.", directions=rep_dir),
        make_q(PID, 7, "Word Replacement", "He was accused of «simulism» for having copied from someone else without due acknowledgement.",
               ["sensationalism", "institutionalism", "plagiarism", "spoonerism"], 2, "Word Replacement", "'Plagiarism' = copying another's work without attribution.", directions=rep_dir),
        make_q(PID, 8, "Word Replacement", "The domineering manager behaved in a «paternal» manner with his subordinates, not allowing them to decide for themselves.",
               ["prim", "petulant", "presumptuous", "paternalistic"], 3, "Word Replacement", "'Paternalistic' = controlling subordinates in a patronizing way.", directions=rep_dir),
        make_q(PID, 9, "Word Replacement", "Much to their disappointment, the team leader spared no more than a «reflective» glance at the draft plan drawn up by his team.",
               ["perfunctory", "precise", "engaging", "egregious"], 0, "Word Replacement", "'Perfunctory' = hasty, superficial, done without interest.", directions=rep_dir),
        make_q(PID, 10, "Word Replacement", "Her actions were considered «salutary» because they were done without good reason or cause.",
               ["ingratiated", "gratuitous", "grating", "gargantuan"], 1, "Word Replacement", "'Gratuitous' = uncalled for / done without good reason.", directions=rep_dir),
    ]

    # 2. Spotting Errors (Q11-20)
    err_dir = "Identify the part (a), (b), or (c) with an error; choose (d) for No error."
    errors = [
        make_q(PID, 11, "Spotting Errors", "In his well-recognised stentorian yet amused voice (a) / the principal demanded an unique excuse (b) / from the student hauled up for alleged minor misdemeanour. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "'Unique' begins with consonant /juː/ sound → 'a unique excuse' (not 'an').", directions=err_dir),
        make_q(PID, 12, "Spotting Errors", "The visiting school children (a) / went around the lake (b) / during trip to the famous lake city. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Missing determiner: 'during their trip' / 'during a trip'.", directions=err_dir),
        make_q(PID, 13, "Spotting Errors", "The unfair distribution (a) / of assets among the family members (b) / angered the more hardworking members of the familyowned firm. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Superlative/modifier error: 'family-owned' (hyphenated) and context often uses 'most hardworking'; part (c) is flagged.", directions=err_dir),
        make_q(PID, 14, "Spotting Errors", "Given the nature of the problem (a) / it was not unnatural for there to be (b) / bad blood among the two of them. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Two people require 'between the two of them' (not 'among').", directions=err_dir),
        make_q(PID, 15, "Spotting Errors", "He emphasised the need for (a) / strict discipline and compliance (b) / among the newly-appointed staff. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting", "Grammatically correct.", directions=err_dir),
        make_q(PID, 16, "Spotting Errors", "The officer marvelled (a) / at the low attendance (b) / remarking on the presence of less than twenty people at work. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Countable plural 'twenty people' requires 'fewer than twenty people' (not 'less').", directions=err_dir),
        make_q(PID, 17, "Spotting Errors", "The entire attention of the visiting (a) / dignitaries centred around (b) / the craftwork on display. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "Standard preposition is 'centred on' (not 'centred around').", directions=err_dir),
        make_q(PID, 18, "Spotting Errors", "A group of wayfaring tourists (a) / who had trudged for hundreds of kilometres (b) / has finally arrived at the destination. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting", "Singular collective subject 'A group' properly takes singular verb 'has finally arrived'.", directions=err_dir),
        make_q(PID, 19, "Spotting Errors", "The tumult among the gathered spectators (a) / rose to a crescendo (b) / upon the arrival of their most favourite superstar. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "'Favourite' is already superlative/absolute; 'most favourite' is redundant.", directions=err_dir),
        make_q(PID, 20, "Spotting Errors", "The listings on the menu that had been proffered by him (a) / were selected after meticulous care (b) / and discernment with regard to taste and preference. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "Wrong preposition: 'selected with meticulous care' (not 'after').", directions=err_dir),
    ]

    # 3. Fill in the Blanks (Q21-25)
    fib_dir = "Select the most appropriate preposition or determiner."
    fib = [
        make_q(PID, 21, "Fill in the Blanks", "Not ______ metal is necessarily solid in its natural state.", ["each", "every", "all", "any"], 1, "Determiners", "'Not every metal' (singular 'metal' + 'is') — mercury is liquid.", directions=fib_dir),
        make_q(PID, 22, "Fill in the Blanks", "The reminder has gone out on ______ occasions, requiring personnel to complete their personal files.", ["further", "several", "untold", "most"], 1, "Determiners", "'On several occasions' is natural and idiomatic.", directions=fib_dir),
        make_q(PID, 23, "Fill in the Blanks", "It is important for people to work ______ their co-workers in the office to ensure maximum productivity.", ["for", "into", "with", "over"], 2, "Prepositions", "'Work with co-workers'.", directions=fib_dir),
        make_q(PID, 24, "Fill in the Blanks", "You can choose ______ shirt you like from the collection available in the shop.", ["whatever", "whatsoever", "whichever", "which"], 2, "Determiners", "'Whichever' refers to choice from a finite collection.", directions=fib_dir),
        make_q(PID, 25, "Fill in the Blanks", "Depending on your preference, you can choose to complete either or ______ courses being offered by the university.", ["some", "many", "any", "both"], 3, "Determiners", "Fixed correlative pair: 'either or both'.", directions=fib_dir),
    ]

    # 4. Similar Sounding Words (Q26-30)
    ssw_dir = "Identify sentence(s) where the similar-sounding word is used correctly."
    ssw = [
        make_q(PID, 26, "Similar Sounding Words",
               "Dairy, Dreary, Diary\n1. She quietly stored all her sacred memories in her private «dairy».\n2. The proceedings of the meeting went on and on and were quite «dreary».\n3. They always bought their milk products from the local «diary».",
               ["1 and 3 only", "2 only", "2 and 3 only", "1, 2 and 3"], 1, "Homophones / Usage", "Only 2 ('dreary' = dull/boring) is correct; 1 needs 'diary' and 3 needs 'dairy'.", directions=ssw_dir),
        make_q(PID, 27, "Similar Sounding Words",
               "Braid, Beard, Brood\n1. The engineers were asked to «braid» the river by converting it into single body with the aid of an artificial dam.\n2. Wise men, they say, often sport a «beard».\n3. Among certain avian species the males are known to «brood» the eggs laid by females.",
               ["1 and 3 only", "2 only", "2 and 3 only", "1, 2 and 3"], 2, "Homophones / Usage", "2 (beard) and 3 (brood = sit on eggs) are correct; 'braid' means interweave/split, opposite of merging into one.", directions=ssw_dir),
        make_q(PID, 28, "Similar Sounding Words",
               "Lesion, Legion, Lesson\n1. The scan of the affected area indicated the presence of a life-threatening «lesion».\n2. He had a «legion» of followers who hung on to his every word.\n3. It is important to «lesson» the burden of others as we venture through life.",
               ["1 and 2 only", "1 only", "2 only", "1, 2 and 3"], 0, "Homophones / Usage", "1 (lesion = tissue damage) and 2 (legion = vast number) are correct; 3 needs 'lessen'.", directions=ssw_dir),
        make_q(PID, 29, "Similar Sounding Words",
               "Depose, Deplore, Deport\n1. The director asked the actor to «depose» himself and instead act naturally.\n2. The people are enthusiastically declaring that they «deplore» the salutary impact of the decisions taken by the administration.\n3. Under extreme circumstances, the government can «deport» someone from a country.",
               ["1 and 2 only", "2 and 3 only", "2 only", "3 only"], 3, "Homophones / Usage", "Only 3 ('deport') is correct; 'depose' = remove from office/testify, 'deplore' = condemn (doesn't fit 'enthusiastically... salutary').", directions=ssw_dir),
        make_q(PID, 30, "Similar Sounding Words",
               "Bate, Bait, Bade\n1. Those who had gathered for the unveiling were asked to «bate» their curiosity.\n2. They set the «bait» to capture the leopard for tagging.\n3. He reluctantly «bade» goodbye to his belongings.",
               ["1, 2 and 3", "2 and 3 only", "1 only", "2 only"], 0, "Homophones / Usage", "All three — bate (restrain/moderate), bait (lure), bade (past of bid) — are valid usages.", directions=ssw_dir),
    ]

    # 5. Idioms and Proverbs (Q31-40)
    idiom_dir = "Select the meaning of the idiom/proverb."
    idioms = [
        make_q(PID, 31, "Idioms and Proverbs", "Someone's ears are flapping", ["Someone in a state of intense agitation", "Someone in a state of heightened excitement", "Someone desperate to eavesdrop on a conversation", "Someone embarrassed at being caught in the act of lying"], 2, "Idioms & Phrases", "Eagerly trying to overhear a private conversation.", directions=idiom_dir),
        make_q(PID, 32, "Idioms and Proverbs", "Twist of the knife", ["Slicing through the difficulties that one faces in life", "To accept defeat in the face of an enemy", "The last thrust of a difficult operation", "To make someone who is already feeling bad, feel worse with one's words or actions"], 3, "Idioms & Phrases", "Deliberately worsening someone's pain or distress.", directions=idiom_dir),
        make_q(PID, 33, "Idioms and Proverbs", "Blow your own trumpet", ["Be very loud in company", "All sound and fury, signifying nothing", "Excessively boastful of one's own achievements", "Be scathing in one's criticism of others"], 2, "Idioms & Phrases", "Boast about one's own accomplishments.", directions=idiom_dir),
        make_q(PID, 34, "Idioms and Proverbs", "Get under someone's skin", ["To fall intensely in love with someone", "To cause intense liking in someone", "To understand someone completely", "To annoy or irritate someone intensely"], 3, "Idioms & Phrases", "To bother or irritate deeply.", directions=idiom_dir),
        make_q(PID, 35, "Idioms and Proverbs", "Many hands make light work", ["Many people working together can light a new path", "Many people helping can help accomplish a task quickly", "Many people working together can make work non-serious", "Workers light up the work they undertake"], 1, "Idioms & Phrases", "Teamwork makes a big job easy and quick.", directions=idiom_dir),
        make_q(PID, 36, "Idioms and Proverbs", "A bird in hand is worth two in the bush", ["What's hidden is always a matter of speculation", "What we have is always more valuable that what we have a chance of getting", "A gift is always better kept close to oneself", "What can happen is always better than what has happened"], 1, "Idioms & Phrases", "Certainty now is better than a larger uncertain possibility.", directions=idiom_dir),
        make_q(PID, 37, "Idioms and Proverbs", "Make heavy weather", ["Cloud seeding", "To pollute the air", "To complain about wet and rainy conditions", "Unnecessarily create difficulty in dealing with a task"], 3, "Idioms & Phrases", "Make a simple task seem harder than it is.", directions=idiom_dir),
        make_q(PID, 38, "Idioms and Proverbs", "Sweep under the carpet", ["Maintain secrecy under any circumstance", "Hide from general view", "Keep a problem under wraps in the hope that it will be forgotten", "Do a quick clean up job"], 2, "Idioms & Phrases", "Conceal an embarrassing problem hoping people forget it.", directions=idiom_dir),
        make_q(PID, 39, "Idioms and Proverbs", "A purple patch", ["A beautiful valley of flowers", "The final bloom of the season", "A great run of luck or success or form", "A bodily discolouration related to heredity"], 2, "Idioms & Phrases", "A prolonged period of good form, success, or fortune.", directions=idiom_dir),
        make_q(PID, 40, "Idioms and Proverbs", "Put out to pasture", ["To retire or render redundant", "To feed someone", "To diminish importance", "To incubate"], 0, "Idioms & Phrases", "Force someone into retirement as no longer useful.", directions=idiom_dir),
    ]

    # 6. Sentence Co-relationship (Q41-50)
    cr_dir = "Select the co-relationship of S2 to S1."
    cr = [
        make_q(PID, 41, "Sentence Co-relationship", "S1: Failure is the stepping stone to success.\nS2: Successive failures are not however successive stepping stones to success.\nThe second sentence:",
               ["contradicts the wisdom of the first", "contrasts the wisdom of the first", "confirms the wisdom of the first", "qualifies the wisdom of the first"], 3, "Sentence Co-relationship", "'However' limits/refines the general proverb — qualifies S1.", directions=cr_dir),
        make_q(PID, 42, "Sentence Co-relationship", "S1: All human beings are created equal in every respect.\nS2: Some people are more equal than others.\nThe second sentence:",
               ["contradicts the first", "corroborates the first", "correlates to the first", "coincides with the first"], 0, "Sentence Co-relationship", "Directly contradicts absolute equality in S1.", directions=cr_dir),
        make_q(PID, 43, "Sentence Co-relationship", "S1: The origin of the universe has been traced to the Big Bang.\nS2: There can be no knowledge of what existed before the Big Bang.\nThe second sentence:",
               ["contradicts the assertion made in the first", "explains the basis behind the first", "establishes limits on the assertion made in the first", "confirms the assertion made in the first"], 2, "Sentence Co-relationship", "Sets the epistemic boundary on S1.", directions=cr_dir),
        make_q(PID, 44, "Sentence Co-relationship", "S1: The highest clouds in the skies are the most fascinating.\nS2: We are most attracted to those things that are most out of our reach.\nThe second sentence:",
               ["reiterates the axiom stated in the first", "annuls the axiom stated in the first", "contradicts the axiom stated in the first", "contrasts the assertion made in the first"], 0, "Sentence Co-relationship", "Restates the same underlying idea in general terms.", directions=cr_dir),
        make_q(PID, 45, "Sentence Co-relationship", "S1: A four-stroke engine is more efficient than a two-stroke engine.\nS2: The two-stroke engine has been phased out to protect the environment.\nThe second sentence:",
               ["correlates to the first", "contradicts the first", "contrasts with the first", "confirms the first"], 0, "Sentence Co-relationship", "Efficiency and environmental phase-out are linked/correlated.", directions=cr_dir),
        make_q(PID, 46, "Sentence Co-relationship", "S1: Bottled water is safer than tap water.\nS2: In many countries tap water is fed to babies.\nThe second sentence:",
               ["asserts the first", "confirms the first", "contrasts with the first", "is an extension of the first"], 2, "Sentence Co-relationship", "Presents a contrasting reality against S1.", directions=cr_dir),
        make_q(PID, 47, "Sentence Co-relationship", "S1: The peacock is India's national bird.\nS2: The Great Indian Bustard is the state bird of Rajasthan.\nThe second sentence:",
               ["provides additional information to what is contained in the first", "provides contradictory information to what is contained in the first", "provides less information than what is contained in the first", "provides escalatory information to what is contained in the first"], 0, "Sentence Co-relationship", "Adds related factual detail.", directions=cr_dir),
        make_q(PID, 48, "Sentence Co-relationship", "S1: Field games are generally more popular than individual sports.\nS2: Across the world tennis is more popular than hockey.\nThe second sentence:",
               ["reiterates the first", "contradicts the first", "contrasts with the first", "reinforces the first"], 2, "Sentence Co-relationship", "Specific counter-example contrasts with the generalization ('generally').", directions=cr_dir),
        make_q(PID, 49, "Sentence Co-relationship", "S1: Forest cover is conducive to ecological recovery.\nS2: Unchecked urbanisation leads to environmental degradation.\nThe second sentence:",
               ["correlates to the first", "disputes the first", "contrasts with the first", "contradicts the first"], 2, "Sentence Co-relationship", "Positive ecological factor vs negative driver — contrast.", directions=cr_dir),
        make_q(PID, 50, "Sentence Co-relationship", "S1: Indians have been emigrating to countries across the world for centuries.\nS2: The Indian diaspora is a model of success across the world.\nThe second sentence:",
               ["corroborates the first", "disputes the first", "is a logical consequence of the first", "has no logical dependence on the first"], 3, "Sentence Co-relationship", "Diaspora success does not logically follow merely from having emigrated for centuries.", directions=cr_dir),
    ]

    # 7. Ordering of Words (Q51-60)
    oow_dir = "Unjumble parts P, Q, R, S into a sentence."
    oow = [
        make_q(PID, 51, "Ordering of Words", "P: and the outcome in cases selected in prior years' | Q: the suggestions received from the field | R: formations are reviewed by a cross functional | S: committee to refine the scenarios and parameters", ["QPRS", "PQRS", "SQPR", "RSQP"], 0, "Sentence Rearrangement", "Q → P → R → S.", directions=oow_dir),
        make_q(PID, 52, "Ordering of Words", "P: pollution control equipment broadly | Q: include wastewater treatment plants, | R: the various categories of water | S: drinking water treatment plants and effluent treatment plants", ["PQRS", "QSRP", "RPQS", "SRQP"], 2, "Sentence Rearrangement", "R → P → Q → S.", directions=oow_dir),
        make_q(PID, 53, "Ordering of Words", "P: facilitate the present and prospective entrepreneurs | Q: for manufacturing and service units | R: were notified in 2020, with guidelines to | S: some new composite criteria of classification", ["RPQS", "SQPR", "SQRP", "QSPR"], 2, "Sentence Rearrangement", "S → Q → R → P.", directions=oow_dir),
        make_q(PID, 54, "Ordering of Words", "P: outside the formal education system | Q: the policy seeks to educate and | R: equip potential entrepreneurs, both within and | S: in the entrepreneurship domain", ["PQRS", "SRPQ", "RSQP", "SQRP"], 3, "Sentence Rearrangement", "Wait: Q → R → P → S ('the policy seeks to educate and equip potential entrepreneurs, both within and outside the formal education system in the entrepreneurship domain') — note printed options PQRS/SRPQ/RSQP/SQRP omit QRPS! Closest flagged.", review_required=True, review_reason="Natural order is Q-R-P-S, which is absent from the printed options; SQRP is marked as fallback.", directions=oow_dir),
        make_q(PID, 55, "Ordering of Words", "P: organizing Rozgar Melas across the nation for | Q: providing suitable job opportunities in the private sector to the youth | R: National Skill Development Corporation under the aegis of MSDE has been | S: to give impetus to the employment initiatives in the country", ["SRQP", "PQSR", "RPQS", "QSPR"], 2, "Sentence Rearrangement", "R → P → Q → S.", directions=oow_dir),
        make_q(PID, 56, "Ordering of Words", "P: to women-led development and the dream of New India | Q: India is moving from women's development | R: and an equal partner in the country's overall development | S: is where women are empowered, strong", ["QPRS", "QPSR", "SQPR", "PSRQ"], 1, "Sentence Rearrangement", "Q → P → S → R.", directions=oow_dir),
        make_q(PID, 57, "Ordering of Words", "P: to provide additional one crore LPG | Q: Ujjwala 2.0 was launched in 2021 | R: households under the Pradhan Mantri Ujjwala Yojana | S: connections to adult women of poor", ["QSRP", "SRPQ", "PSQR", "QPSR"], 3, "Sentence Rearrangement", "Q → P → S → R.", directions=oow_dir),
        make_q(PID, 58, "Ordering of Words", "P: process from the initial stage of planning | Q: environmental impact assessment | R: is a planning tool to integrate environmental | S: concerns into the developmental", ["QSRP", "QRSP", "SPQR", "QPSR"], 1, "Sentence Rearrangement", "Q → R → S → P.", directions=oow_dir),
        make_q(PID, 59, "Ordering of Words", "P: that may push the viewers to | Q: hours of content are shown in a way | R: think that they are watching a | S: programme rather than an advertisement", ["QPRS", "SQPR", "SQRP", "RSQP"], 0, "Sentence Rearrangement", "Q → P → R → S.", directions=oow_dir),
        make_q(PID, 60, "Ordering of Words", "P: engaged in performing visual and literary arts | Q: in the field of intangible heritage | R: the Ministry extends financial support to individuals, | S: group of individuals and cultural organisations", ["RSPQ", "QPSR", "RQPS", "PSQR"], 0, "Sentence Rearrangement", "R → S → P → Q.", directions=oow_dir),
    ]

    # 8. Ordering of Sentences (Q61-70)
    oos_dir = "Sequence P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 61, "Ordering of Sentences",
               "S1: The Tungabhadra is the chief tributary of the Krishna formed by the union, near Kudali, of the two streams Tunga and Bhadra.\n"
               "P: The river is perennial in character and comes down in frequent heavy rushes during the rains.\n"
               "Q: The rain-bearing river was dammed by the rulers of Vijayanagara near Hampi for watering the palaces and gardens of that great city.\n"
               "R: The united stream strikes in a north-easterly direction through Mysore and skirts the adjacent districts.\n"
               "S: The bed of both the headstreams of the Tungabhadra is rocky.\n"
               "S6: The Tungabhadra has served as a historic natural frontier right through the centuries.",
               ["PQSR", "PRSQ", "RSPQ", "RQSP"], 1, "Para Jumbles", "P → R → S → Q (or S → R → P → Q; among choices, PRSQ matches best).", directions=oos_dir),
        make_q(PID, 62, "Ordering of Sentences",
               "S1: In July 1917, Prince Lvov was replaced by a socialist revolutionary Alexander Kerensky as the head of the provisional government.\n"
               "P: However, such a partial replacement failed to satisfy the Bolsheviks.\n"
               "Q: The revolutionaries did not want a parliamentary republic nor a bourgeois democracy but rather they wanted a soviet of workers, soldiers, and labourers.\n"
               "R: When the February Revolution broke out, the leader of the Bolsheviks, Lenin, was in Switzerland.\n"
               "S: He arrived in Russia in April 1917, and was followed by Trotsky.\n"
               "S6: In Russia the Soviets have been in existence since 1905, and the Soviet system played a especially important role under the Provisional Government.",
               ["PQSR", "PRSQ", "QPSR", "RQSP"], 1, "Para Jumbles", "P (failed to satisfy Bolsheviks) → R (Lenin in Switzerland) → S (arrived April 1917) → Q (wanted a soviet → S6).", directions=oos_dir),
        make_q(PID, 63, "Ordering of Sentences",
               "S1: The history of India's struggle for freedom is an enthralling one.\n"
               "P: It has all the drama and excitement of an epic tale.\n"
               "Q: And yet, in most history textbooks, what students encounter are facts, figures, names and numbers.\n"
               "R: As in epics, heroism was often accompanied by extreme sacrifice.\n"
               "S: Accounts of this period are loaded with tales of loyalty, allegiance, high ideals and peaceful protests.\n"
               "S6: A more vibrant retelling is perhaps required of this tumultuous period of our history.",
               ["PQSR", "SQRP", "QPSR", "PRSQ"], 3, "Para Jumbles", "P (epic tale) → R (as in epics...) → S (tales of loyalty...) → Q (and yet in textbooks... → S6).", directions=oos_dir),
        make_q(PID, 64, "Ordering of Sentences",
               "S1: Louis XVI of the Bourbon family of Kings married the Austrian princess Marie Antoinette in 1770.\n"
               "P: Furthermore, lenders, who gave the state credit, now began to charge 10 per cent interest on loans.\n"
               "Q: The ascension was preceded by a war that added more than a billion livre to a debt that had already risen to more than 2 billion livre.\n"
               "R: In 1774, Louis XVI ascended the throne of France at the age of 20.\n"
               "S: Long years of war had drained the financial resources of France.\n"
               "S6: Remarkably nevertheless, under Louis XVI, France helped the thirteen American colonies to gain their independence from Britain.",
               ["SRPQ", "SQRP", "RQSP", "RSQP"], 2, "Para Jumbles", "R (ascended 1774) → Q (the ascension was preceded by a war...) → S (long years of war drained resources) → P (furthermore, 10% interest).", directions=oos_dir),
        make_q(PID, 65, "Ordering of Sentences",
               "S1: Montesquieu was a great philosopher of his time.\n"
               "P: He wanted power to be shared between the king, the nobles, and the Third Estate.\n"
               "Q: In his book The Spirit of the Laws, he propagated the theory of separating powers into three branches of government — the Legislative, the Executive and the Judiciary.\n"
               "R: To prevent any one of the three classes from becoming too powerful, Montesquieu suggested the making of a new constitution based on checks and balances.\n"
               "S: If this was done, he argued, there would be no tyranny and the liberty of the individual could be safeguarded.\n"
               "S6: He supported constitutional monarchy in France like the English one.",
               ["PQSR", "SQRP", "QPRS", "RSQP"], 2, "Para Jumbles", "Q (Spirit of the Laws) → P (three classes) → R (prevent any one of the three classes) → S (if this was done...).", directions=oos_dir),
        make_q(PID, 66, "Ordering of Sentences",
               "S1: Glaciation has important effects on the landscape beyond the direct modifications created by ice erosion and deposition.\n"
               "P: One example is that glaciation frequently disrupts pre-existing drainage lines, initiating a new pattern persisting after the ice has disappeared.\n"
               "Q: The Midlands, what is now the Coventry/Warwick area, was formerly drained by the head waters of the River Soar, flowing into the Trent south of Nottingham.\n"
               "R: Two well-documented instances of such effects occur in England.\n"
               "S: During glaciation, the valleys of Soar and Trent were occupied by ice advancing from the north.\n"
               "S6: At the same time, ice advanced from the Welsh mountains into the Vale of Evesham and combined with northern ice to pond up a large proglacial lake covering much of the Midlands.",
               ["PQSR", "RPQS", "SRPQ", "RSQP"], 1, "Para Jumbles", "R (two instances in England) → P (one example: disrupts drainage) → Q (Midlands/Soar/Trent) → S (valleys of Soar and Trent → S6).", directions=oos_dir),
        make_q(PID, 67, "Ordering of Sentences",
               "S1: The primary evidence for climate change that occurred many million years ago is the rocks and deposits themselves.\n"
               "P: Sediments and fossil in the poles tell us a great deal about the environment in which they were laid down.\n"
               "Q: We must, of course, bear in mind when interpreting this information that, because of the movement of the continents, no one latitude of the Earth has necessarily gone through such marked climatic vicissitudes.\n"
               "R: Nevertheless, even allowing for this factor, one of the most remarkable discoveries about the climate change of the past is that the two poles of the Earth have been free of ice for at least 90 per cent of the known history of the planet.\n"
               "S: We may find in close proximity to one another, coal deposits indicating the humid conditions of the tropics, red sandstones laid down in deserts and morainic materials reflecting polar conditions.\n"
               "S6: In other words, despite the clear legacy in many parts of the world of recent glaciation, the vast majority of sedimentary rocks were laid down in warm climatic conditions.",
               ["PQSR", "QSPR", "SQRP", "RSQP"], 0, "Para Jumbles", "P → Q → S → R (standard order PQRS/PQSR; among choices PQSR puts P, Q first).", directions=oos_dir),
        make_q(PID, 68, "Ordering of Sentences",
               "S1: Every geological period has been dominated by one particular form of life; as conditions changed to those of a new period, different types of organisms emerged into dominance.\n"
               "P: Individual shifts rely on opportunity, ecological access, and the development of a new adaptation.\n"
               "Q: Characteristically these shifts are rapid and are followed by a bout of adaptive radiation into the new ecological zone — for example, with the emergence of life on land.\n"
               "R: Within each period, natural selection has created a vast array of adaptive experiments culminating in a breakthrough to a new biological system that may cross the ecological barrier to the next period.\n"
               "S: Every breakthrough of shift in dominance is dependent on ones that have occurred before so that the process of evolution is progressive.\n"
               "S6: The origin of completely new biological systems is comparatively rare, so consequently only a few major types have developed during the history of life.",
               ["PQSR", "QSPR", "RSPQ", "RQPS"], 2, "Para Jumbles", "R (breakthrough) → S (every breakthrough dependent on earlier) → P (individual shifts) → Q (these shifts are rapid).", directions=oos_dir),
        make_q(PID, 69, "Ordering of Sentences",
               "S1: The sun is the primary transmitter of energy for the processes of change on the Earth's surface and in the atmosphere.\n"
               "P: Its rays are transmitted in various wavelengths of the solar spectrum, mainly in the ultraviolet, visible, and infrared bands.\n"
               "Q: When components of the solar spectrum reach the earth, the insolation is partially absorbed and converted to thermal energy.\n"
               "R: The amount of energy the earth receives from other celestial bodies is negligible by comparison.\n"
               "S: Radiant energy from the sun that strikes the earth is called insolation.\n"
               "S6: Only a small part of insolation is absorbed and converted into thermal energy.",
               ["PSQR", "QSPR", "SQRP", "RSQP"], 0, "Para Jumbles", "P (solar spectrum) → S (defines insolation) → Q (components reach earth, insolation absorbed → S6) → R (other bodies negligible).", directions=oos_dir),
        make_q(PID, 70, "Ordering of Sentences",
               "S1: Temperature indicates the relative degree of molecular activity, or heat, of a substance.\n"
               "P: Temperature is an index of sensible heat, not a direct measure of the quantity of energy.\n"
               "Q: Zero on this scale is the 'triple point' temperature, at which the gaseous, liquid, and solid states of water are at equilibrium under standard atmospheric pressure.\n"
               "R: If heat flows from one body to another, the former has the higher temperature.\n"
               "S: To indicate the temperature of a body, an arbitrary scale of reference is employed.\n"
               "S6: The boiling point of water under standard conditions is at 100 degrees Centigrade.",
               ["QSRP", "QSPR", "SQRP", "PRSQ"], 3, "Para Jumbles", "P (index of sensible heat) → R (heat flow) → S (arbitrary scale of reference) → Q (zero on this scale → S6 100 degrees C).", directions=oos_dir),
    ]

    # 9. Match List I (Parts of Speech) with List II (Q71-80)
    mpos_dir = "Match List I (Parts of Speech) with List II (Word). Code: A-B-C-D."
    mpos = [
        make_q(PID, 71, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Qualification 2.Conditionally 3.Qualify 4.Qualifying", ["2-4-3-1", "1-2-3-4", "1-3-2-4", "2-3-4-1"], 2, "Parts of Speech", "Qualification(1), Qualify(3), Conditionally(2), Qualifying(4) → 1-3-2-4.", directions=mpos_dir),
        make_q(PID, 72, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Error 2.Erroneously 3.Err 4.Erroneous", ["4-3-2-1", "1-2-3-4", "1-3-2-4", "4-2-3-1"], 2, "Parts of Speech", "Error(1), Err(3), Erroneously(2), Erroneous(4) → 1-3-2-4.", directions=mpos_dir),
        make_q(PID, 73, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Think 2.Care 3.Carefully 4.Careful", ["1-4-3-2", "2-1-3-4", "1-3-4-2", "2-3-1-4"], 1, "Parts of Speech", "Care(2), Think(1), Carefully(3), Careful(4) → 2-1-3-4.", directions=mpos_dir),
        make_q(PID, 74, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Dually 2.Duplication 3.Duplicate 4.Duple", ["1-4-3-2", "1-3-4-2", "2-3-1-4", "2-1-3-4"], 2, "Parts of Speech", "Duplication(2), Duplicate(3), Dually(1), Duple(4) → 2-3-1-4.", directions=mpos_dir),
        make_q(PID, 75, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Emanant 2.Exodus 3.Outward 4.Exit", ["1-3-4-2", "2-4-3-1", "2-3-4-1", "1-4-3-2"], 1, "Parts of Speech", "Exodus(2), Exit(4), Outward(3), Emanant(1) → 2-4-3-1.", directions=mpos_dir),
        make_q(PID, 76, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Extremely 2.Spectatorial 3.Spectator 4.Spectate", ["2-1-4-3", "2-4-1-3", "3-1-4-2", "3-4-1-2"], 3, "Parts of Speech", "Spectator(3), Spectate(4), Extremely(1), Spectatorial(2) → 3-4-1-2.", directions=mpos_dir),
        make_q(PID, 77, "Match Parts of Speech", "I: A.Noun B.Verb C.Interjection D.Adjective | II: 1.Auditory 2.Hear 3.Hark 4.Hearing", ["4-2-3-1", "1-3-2-4", "1-2-3-4", "4-3-2-1"], 0, "Parts of Speech", "Hearing(4), Hear(2), Hark(3), Auditory(1) → 4-2-3-1.", directions=mpos_dir),
        make_q(PID, 78, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Knowing 2.Know 3.Knowingly 4.Knowledge", ["4-2-3-1", "1-3-2-4", "1-2-3-4", "4-3-2-1"], 0, "Parts of Speech", "Knowledge(4), Know(2), Knowingly(3), Knowing(1) → 4-2-3-1.", directions=mpos_dir),
        make_q(PID, 79, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Cogitation 2.Pensively 3.Cogitate 4.Cogitative", ["4-2-3-1", "1-2-3-4", "1-3-2-4", "4-3-2-1"], 2, "Parts of Speech", "Cogitation(1), Cogitate(3), Pensively(2), Cogitative(4) → 1-3-2-4.", directions=mpos_dir),
        make_q(PID, 80, "Match Parts of Speech", "I: A.Noun B.Verb C.Adverb D.Adjective | II: 1.Intuitive 2.Intuition 3.Intuitively 4.Intuit", ["2-3-4-1", "2-4-3-1", "1-4-3-2", "1-3-4-2"], 1, "Parts of Speech", "Intuition(2), Intuit(4), Intuitively(3), Intuitive(1) → 2-4-3-1.", directions=mpos_dir),
    ]

    # 10. Parts of Speech (Q81-85)
    pos_dir = "Identify the part of speech of the word in «guillemets»."
    pos = [
        make_q(PID, 81, "Parts of Speech", "His «happiness» was obvious, as he had won unprecedented appreciation for his hard work.", ["Collective noun", "Abstract noun", "Adjective", "Common noun"], 1, "Parts of Speech", "'Happiness' is an abstract noun.", directions=pos_dir),
        make_q(PID, 82, "Parts of Speech", "I wonder «if» at times it rains to give us some respite from the dull moments of life.", ["Adverb", "Conjunction", "Verb", "Participle"], 1, "Parts of Speech", "'If' functions as a subordinating conjunction (= whether).", directions=pos_dir),
        make_q(PID, 83, "Parts of Speech", "The manager expects «every» employee to do his duty.", ["Infinite numeral adjective", "Distributive numeral adjective", "Demonstrative adjective", "Definite numeral adjective"], 1, "Parts of Speech", "'Every' is a distributive numeral adjective/determiner.", directions=pos_dir),
        make_q(PID, 84, "Parts of Speech", "The «righteous» always emerge victorious.", ["Plural Noun", "Adverb", "Determiner", "Singular Noun"], 0, "Parts of Speech", "'The righteous' (= righteous people) functions as a plural noun phrase.", directions=pos_dir),
        make_q(PID, 85, "Parts of Speech", "It rained every day «during» the month of August.", ["Adverb", "Pronoun", "Conjunction", "Adjective"], 0, "Parts of Speech", "Strictly 'during' is a preposition (absent from the printed options; PDF lists Adverb/Pronoun/Conjunction/Adjective). Flagged for review.", review_required=True, review_reason="Grammatically 'during' is a preposition, which is not among the printed choices.", directions=pos_dir),
    ]

    # 11. Discourse Markers (Q86-90)
    dm_dir = "Select the most appropriate discourse marker."
    dm = [
        make_q(PID, 86, "Discourse Markers", "I must, ______, ask for tolerance from the board.", ["therefore", "thus", "for example", "likely"], 0, "Discourse Markers", "'I must, therefore, ask...' draws a logical conclusion.", directions=dm_dir),
        make_q(PID, 87, "Discourse Markers", "______, eloquent expression of this skepticism can be found in the high theory removed from the reality.", ["Unengagingly", "Somewhat", "Indeed", "Fortunate"], 2, "Discourse Markers", "'Indeed' emphasizes/supports a preceding claim.", directions=dm_dir),
        make_q(PID, 88, "Discourse Markers", "I shall consider, ______, the narrow lines of argument articulated by philosophers.", ["sui generis", "in particular", "matter of fact", "serendipitously"], 1, "Discourse Markers", "'In particular' specifies the exact focus.", directions=dm_dir),
        make_q(PID, 89, "Discourse Markers", "______, issues of religious plurality are embedded in the relationship between different followers of the party.", ["Somewhat", "Significantly", "Unexpectedly", "Overmuch"], 1, "Discourse Markers", "'Significantly' highlights importance.", directions=dm_dir),
        make_q(PID, 90, "Discourse Markers", "______, we can take recourse to, what I call, an argument from ordinary life.", ["Aggrievedly", "Finally", "Fatally", "Acceptably"], 1, "Discourse Markers", "'Finally' marks the concluding point.", directions=dm_dir),
    ]

    # 12. Paired Words (Q91-95)
    pw_dir = "Select the option describing meaning and grammar of both words."
    pw = [
        make_q(PID, 91, "Paired Words", "Lose and Loose",
               ["Lose is a verb meaning to misplace and loose is an adjective meaning slack or movable.",
                "Lose is an adjective meaning slack or movable and loose is a verb meaning to misplace.",
                "Lose is an adjective meaning to misplace and loose is a verb meaning slack or movable.",
                "Lose is a verb meaning slack or movable and loose is an adjective meaning to misplace."], 0, "Paired Words", "Lose (verb) = misplace; Loose (adj) = slack/not tight.", directions=pw_dir),
        make_q(PID, 92, "Paired Words", "Anyway and Any way",
               ["Anyway is an adverb meaning any manner or method. Any way is a phrase meaning regardless.",
                "Anyway is a phrase meaning any manner or method. Any way is an adverb meaning regardless.",
                "Anyway is an adverb meaning regardless. Any way is a phrase meaning any manner or method.",
                "Anyway is a phrase meaning regardless. Any way is an adverb meaning any manner or method."], 2, "Paired Words", "Anyway (adverb) = regardless; Any way (phrase) = by any method/manner.", directions=pw_dir),
        make_q(PID, 93, "Paired Words", "Allusion and Illusion",
               ["Allusion is a noun that is an implied reference to something. Illusion is a noun that refers to a false idea.",
                "Illusion is a noun that is an implied reference to something. Allusion is a noun that refers to a false idea.",
                "Allusion is a verb that refers to an implied reference to something. Illusion is a verb that refers to a false idea.",
                "Illusion is an adverb that refers to an implied reference to something. Allusion is an adjective that refers to a false idea."], 0, "Paired Words", "Allusion = indirect reference; Illusion = false belief/appearance.", directions=pw_dir),
        make_q(PID, 94, "Paired Words", "Appraise and Apprise",
               ["Appraise is a verb meaning to inform about something. Apprise is a verb meaning to examine and form an opinion about something.",
                "Appraise is a verb meaning to examine and form an opinion about something. Apprise is a verb meaning to inform about something.",
                "Appraise is a noun meaning to inform about something. Apprise is a noun meaning to examine and form an opinion about something.",
                "Appraise is an adverb meaning to examine and form an opinion about something. Apprise is a verb meaning to inform about something."], 1, "Paired Words", "Appraise = evaluate/assess; Apprise = inform.", directions=pw_dir),
        make_q(PID, 95, "Paired Words", "Climactic and Climatic",
               ["Climactic is an adverb meaning moment of heightened excitement. Climatic is an adverb meaning climate of a particular area.",
                "Climactic is an adjective meaning climate of a particular area. Climatic is an adjective meaning moment of heightened excitement.",
                "Climactic is a verb meaning moment of heightened excitement. Climatic is a verb meaning climate of a particular area.",
                "Climactic is an adjective meaning moment of heightened excitement. Climatic is an adjective meaning climate of a particular area."], 3, "Paired Words", "Both are adjectives: Climactic (climax) vs Climatic (climate).", directions=pw_dir),
    ]

    # 13. Correct Word Usage (Q96-100)
    cwu_dir = "Select the sentence that uses the given word correctly."
    cwu = [
        make_q(PID, 96, "Correct Word Usage", "Advice",
               ["He adviced his friend to take a break from his hectic schedule.",
                "The doctor's advice went unheeded by his patient.",
                "The teacher repeatedly adviced her students to take safety precautions on the road.",
                "Elders are often advicing their children on various aspects of their heritage."], 1, "Word Usage", "'Advice' is a noun ('advise' is the verb).", directions=cwu_dir),
        make_q(PID, 97, "Correct Word Usage", "Illicit",
               ["The police put out a notice to illicit more information from the public.",
                "Illicit trading in liquor became profitable during the prohibition.",
                "The offer for new residential areas illicited a lukewarm response.",
                "The news of the earthquake illicited a massive outpouring of help for the victims."], 1, "Word Usage", "'Illicit' = illegal/forbidden; (a)/(c)/(d) need 'elicit'.", directions=cwu_dir),
        make_q(PID, 98, "Correct Word Usage", "Effect",
               ["The weather conditions began to effect his health.",
                "Climate change will have long term effect on every aspect of planetary life.",
                "The people of the town were deeply effected by the new laws that were passed by the government.",
                "All creatures are effected by emotion."], 1, "Word Usage", "'Effect' is the noun ('long term effect'); (a)/(c)/(d) need 'affect'.", directions=cwu_dir),
        make_q(PID, 99, "Correct Word Usage", "Brake",
               ["Frequent disruptions caused the braking of the flow of the speaker.",
                "The rapid swirling water caused the dam walls to brake.",
                "The driver braked sharply to avoid a collision.",
                "The young officer did not know how to brake the unwelcome news to the family."], 2, "Word Usage", "'Braked' = applied vehicle brakes; (a)/(b)/(d) need 'break'.", directions=cwu_dir),
        make_q(PID, 100, "Correct Word Usage", "Incite",
               ["He has a deep incite into various aspects of social formations.",
                "The words of the speaker incited feelings of anger, sorrow and grief.",
                "His research gave the audience an incite into market trends.",
                "Since he was incite she decided to call out to him."], 1, "Word Usage", "'Incite' = provoke/stir up; (a)/(c) need 'insight', (d) needs 'in sight'.", directions=cwu_dir),
    ]

    # 14. Match List I (Word/Expression) with List II (Q101-110)
    mt_dir = "Match List I (Word/Expression) with List II (Meaning). Code: A-B-C-D."
    mt = [
        make_q(PID, 101, "Match the Following", "I: A.Ensue B.Morass C.Imbroglio D.Potpourri | II: 1.Muddy ground 2.Complex disputes 3.Collection of different things 4.To happen as a result", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 2, "Matching List", "Ensue=4, Morass=1, Imbroglio=2, Potpourri=3 → 4-1-2-3.", directions=mt_dir),
        make_q(PID, 102, "Match the Following", "I: A.Malversation B.Conundrum C.Incessant D.Mulct | II: 1.Continuing without a break 2.Confusing problem 3.Extracting money in the form of taxes 4.Corrupt behaviour of a public servant", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 0, "Matching List", "Malversation=4, Conundrum=2, Incessant=1, Mulct=3 → 4-2-1-3.", directions=mt_dir),
        make_q(PID, 103, "Match the Following", "I: A.Impugn B.Spew C.Harangue D.Gibberish | II: 1.Meaningless words 2.Expressing doubts about something 3.Flowing out of something in a forceful way 4.Aggressive lecturing", ["1-3-4-2", "1-4-3-2", "2-3-4-1", "2-4-3-1"], 2, "Matching List", "Impugn=2, Spew=3, Harangue=4, Gibberish=1 → 2-3-4-1.", directions=mt_dir),
        make_q(PID, 104, "Match the Following", "I: A.Caveat B.Amble C.Acolyte D.Archaic | II: 1.Old-fashioned 2.Warning 3.Walking at a slow pace 4.Ardent follower", ["1-3-4-2", "1-4-3-2", "2-3-4-1", "2-4-3-1"], 2, "Matching List", "Caveat=2, Amble=3, Acolyte=4, Archaic=1 → 2-3-4-1.", directions=mt_dir),
        make_q(PID, 105, "Match the Following", "I: A.Kernel B.Brook C.Jinx D.Solace | II: 1.Something that causes bad luck 2.Small stream 3.Something that gives feeling of comfort 4.Soft part inside a seed", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 0, "Matching List", "Kernel=4, Brook=2, Jinx=1, Solace=3 → 4-2-1-3.", directions=mt_dir),
        make_q(PID, 106, "Match the Following", "I: A.Feat B.Fate C.Fathom D.Faux pas | II: 1.The development of events outside a person's control 2.Used to measure depth of water 3.An embarrassing mistake 4.An achievement requiring great courage", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 2, "Matching List", "Feat=4, Fate=1, Fathom=2, Faux pas=3 → 4-1-2-3.", directions=mt_dir),
        make_q(PID, 107, "Match the Following", "I: A.Semitic B.Seminary C.Send off D.Semblance | II: 1.Similarity of appearance 2.Training college for priests 3.A family of languages that includes Hebrew 4.Wish good luck to person leaving", ["1-2-4-3", "3-4-2-1", "1-4-2-3", "3-2-4-1"], 3, "Matching List", "Semitic=3, Seminary=2, Send off=4, Semblance=1 → 3-2-4-1.", directions=mt_dir),
        make_q(PID, 108, "Match the Following", "I: A.Hatch B.Haughty C.Gruff D.Gruelling | II: 1.Rough and low in pitch 2.Arrogant behaviour 3.Tiring and demanding 4.A door in an aircraft", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 0, "Matching List", "Hatch=4, Haughty=2, Gruff=1, Gruelling=3 → 4-2-1-3.", directions=mt_dir),
        make_q(PID, 109, "Match the Following", "I: A.Extirpate B.Extol C.Extremity D.Expunge | II: 1.Praise enthusiastically 2.Farthest point 3.To remove completely 4.Destroy completely", ["4-2-1-3", "3-1-2-4", "4-1-2-3", "3-2-1-4"], 2, "Matching List", "Extirpate=4, Extol=1, Extremity=2, Expunge=3 → 4-1-2-3.", directions=mt_dir),
        make_q(PID, 110, "Match the Following", "I: A.Devious B.Devolution C.Detriment D.Detract | II: 1.Cause something to seem less valuable 2.Skilful in using underhand tactics 3.Transfer of power from higher to lower government 4.The state of being harmed or damaged", ["1-3-4-2", "2-3-4-1", "2-4-3-1", "1-4-3-2"], 1, "Matching List", "Devious=2, Devolution=3, Detriment=4, Detract=1 → 2-3-4-1.", directions=mt_dir),
    ]

    # 15. Cloze Passage (Q111-120)
    cloze_p = (
        "It is increasingly 111.____ that learning levels within many countries are highly unequal. This 112.____ be "
        "happening because of institutional features of school systems, such as early streaming, regional diversity "
        "113.____ expenditure or political engagement, 114.____ access to education, and non-equitable access to "
        "different types of providers. Among the developed countries, 115.____ with more equal learning outcomes "
        "116.____ have better average learning outcomes, 117.____ that appropriate interventions in the education "
        "sector may have positive effects on both equality and the quality of education. Economic inequality is "
        "associated with the distribution of 118.____ skills among adults, although the direction of causation is "
        "unclear. Arguably, 119.____ society will ever reach total equality in the learning outcomes of every "
        "individual. 120.____ in learning outcomes may depend on individual ability and motivation, as well as the "
        "type of background one comes from and the types of resources one has access to."
    )
    cloze_t = "Cloze Passage (Q111–120)"
    cloze = [
        make_q(PID, 111, "Cloze Composition", "Blank 111:", ["recognized", "recognize", "recognizing", "been recognized"], 0, "Cloze Test", "'It is increasingly recognized that...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 112, "Cloze Composition", "Blank 112:", ["ought to", "should", "must", "may"], 3, "Cloze Test", "Tentative possibility: 'This may be happening...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 113, "Cloze Composition", "Blank 113:", ["on", "in", "for", "with"], 1, "Cloze Test", "'Regional diversity in expenditure...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 114, "Cloze Composition", "Blank 114:", ["unequal", "inequal", "inequality", "equal"], 0, "Cloze Test", "Matches theme of unequal learning levels: 'unequal access to education'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 115, "Cloze Composition", "Blank 115:", ["these", "those", "that", "some"], 1, "Cloze Test", "'Those with more equal learning outcomes...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 116, "Cloze Composition", "Blank 116:", ["also", "with", "to", "for"], 0, "Cloze Test", "'Also have better average learning outcomes.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 117, "Cloze Composition", "Blank 117:", ["suggested", "suggesting", "have suggested", "suggest"], 1, "Cloze Test", "Participial clause summarizing result: 'suggesting that...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 118, "Cloze Composition", "Blank 118:", ["numeracy", "number", "proficiency", "calculation"], 0, "Cloze Test", "Standard OECD/education term: 'numeracy skills'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 119, "Cloze Composition", "Blank 119:", ["no", "any", "few", "some"], 0, "Cloze Test", "'Arguably, no society will ever reach total equality...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 120, "Cloze Composition", "Blank 120:", ["Difference", "Different", "Differentiated", "Differences"], 3, "Cloze Test", "Plural noun 'Differences in learning outcomes'.", passage=cloze_p, passage_title=cloze_t),
    ]

    write_paper(
        PID,
        "CDS English Paper Set 6 — 120 Questions",
        "Full 120-question CDS English paper (Word Replacement, Errors, Homophones, Idioms, Co-relationship, Match, Cloze)",
        "16–18",
        [
            ("Word Replacement", rep),
            ("Spotting Errors", errors),
            ("Fill in the Blanks", fib),
            ("Similar Sounding Words", ssw),
            ("Idioms and Proverbs", idioms),
            ("Sentence Co-relationship", cr),
            ("Ordering of Words", oow),
            ("Ordering of Sentences", oos),
            ("Match Parts of Speech", mpos),
            ("Parts of Speech", pos),
            ("Discourse Markers", dm),
            ("Paired Words", pw),
            ("Correct Word Usage", cwu),
            ("Match the Following", mt),
            ("Cloze Composition", cloze),
        ],
    )


if __name__ == "__main__":
    build()
