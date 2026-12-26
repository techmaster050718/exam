"""Paper 4 (Pages 10-12): CDS (II) 2022 — English (Q1-Q120)."""

from common import make_q, write_paper

PID = "latest-cds-ii-2022-english"


def build():
    # 1. Comprehension (Q1-15)
    p1 = (
        "China's government announced on April 19 that it had signed a landmark security pact with the Solomon Islands, "
        "evoking concern from Australia and the US. The agreement is the first of its kind that China has agreed with "
        "any country, and underlines its ambitions to play a security role in the Pacific. The final version has not "
        "been made public. It will pave the way for China to deploy its security forces there. The Solomon Islands can "
        "request police and military personnel \"to assist in maintaining social order\", while China can make ship visits "
        "and use its ports for logistics. This will give China's vessels a strategic foothold in the Pacific, in a region "
        "close to Australia and Guam, where the US has a naval base. Both countries unsurprisingly expressed concern, "
        "with Washington, even dispatching a senior official to the Solomon Islands, who will take up the pact as well "
        "as plans to reopen the US Embassy there. The significance of the pact extends beyond the immediate regional "
        "security concerns in the Pacific. The Solomon Islands government said the agreement does not imply China will "
        "build a base there. The pact does, however, relate to a second key pillar of China's avowed \"peaceful rise\" "
        "doctrine, which was, as popularised by \"Panchsheel\" or the \"five principles of peaceful coexistence\" — "
        "the \"non-interference\" in the internal affairs of other countries. The deployment of security forces in a "
        "foreign country certainly does not square with that idea. China has already begun to do so elsewhere, albeit "
        "on a limited scale. China's past commitments on military bases and non-interference were intended to show the "
        "world Beijing would not seek to become a global \"hegemon\", its favoured term to describe the US."
    )
    p2 = (
        "Among the major objectives of the Glasgow Summit was to frame the foundation of an international carbon "
        "trading system listed in the Paris Agreement to achieve the target of net zero emissions by 2050. It would "
        "enable nations to transfer credits to each other and offset their emission targets. Critics of the trading "
        "system, and there are many, say it would give leeway to developed countries and companies that are highly "
        "polluting to stave off making deeper cuts in their low emissions by buying credits from poorer countries at "
        "exploitative prices. There are also major differences over whether the new trading system will recognize "
        "historical emissions permitted under earlier protocols. Others want rules that permit double credits for the "
        "nation funding a particular carbon reducing project, such as the regeneration of forests to act as a carbon "
        "sink, and for the country implementing it. A third issue is whether a share of the revenue from such a "
        "bilateral trading agreement will go toward the UN's Adaptation Fund. There have also been concerns about the "
        "integrity of the accounting system for such credits."
    )
    p3 = (
        "The RBI expects inflation at 6.7 percent in 2022–23. Recent government data also suggests that inflation has "
        "become more broad-based. Excluding the volatile components such as food and fuel, core retail inflation was "
        "around 7 percent in April with almost all subgroups in the index witnessing elevated inflation. And considering "
        "the inflation in the pipeline — the wholesale price index continues to be in double digits — price pressures "
        "are unlikely to dissipate in the immediate term. According to analysts, while manufacturing firms have been "
        "passing on the rise in input costs, it remains incomplete in the case of the services sector. However, as "
        "demand firms up, the pass through is likely to gather traction. This combination of factors suggests that "
        "inflation may not fall dramatically as and when commodity prices fall — prices may prove to be a tad sticky "
        "on the downside. The RBI's revised quarterly forecasts for inflation also seem to suggest so — inflation has "
        "now been projected at 7.5 percent in the first quarter, and 7.4 percent in the second quarter, trending "
        "downwards thereafter to 6.2 percent in the third quarter, and 5.8 percent in the fourth quarter. Implicit in "
        "these quarterly inflation forecasts is also the acknowledgment that inflation will likely exceed the upper "
        "threshold of the central bank's inflation targeting framework for three consecutive quarters. Considering the "
        "risks that the 'unanchoring' of inflation and inflation expectations pose to macroeconomic stability, and the "
        "country's growth prospects, the central bank must look beyond its quotidian responsibilities and continue to "
        "focus on maintaining price stability, attaching primacy to inflation management."
    )
    rc = [
        make_q(PID, 1, "Reading Comprehension", "China's objective of signing a security pact with Solomon Islands is",
               ["to contribute in ensuring security in the Pacific.", "to extend its territory.", "to develop Solomon Islands.", "to provide financial aid in enhancing security measures in the Pacific."], 0, "Reading Comprehension",
               "Passage states the pact 'underlines its ambitions to play a security role in the Pacific' (not extending territory or giving aid).", passage=p1, passage_title="Passage I (Q1–5)"),
        make_q(PID, 2, "Reading Comprehension", "The Pact symbolises China's doctrine of",
               ["advancing financial support to countries.", "deployment of security forces wherever needed.", "advancement of defence technology.", "principles of peaceful coexistence."], 1, "Reading Comprehension",
               "The pact lets China deploy security forces in a foreign country (which the passage notes does not square with non-interference).", passage=p1, passage_title="Passage I (Q1–5)"),
        make_q(PID, 3, "Reading Comprehension", "Which one of the following is implied by 'Beijing would not seek to become a global hegemon'?",
               ["Beijing would aspire to become a strong ruler.", "Beijing is ambitious of becoming a Superpower.", "Beijing is not aspiring to have control over the world.", "Beijing will play an important role in world politics."], 2, "Reading Comprehension",
               "A 'global hegemon' exercises supreme dominance/control over the world.", passage=p1, passage_title="Passage I (Q1–5)"),
        make_q(PID, 4, "Reading Comprehension", "What does 'square with that idea' imply in the passage?",
               ["Having multiple ideas", "Not in agreement with the idea", "Imposing personal views on others", "Agreeing with the multiple views"], 1, "Reading Comprehension",
               "The sentence says 'certainly does not square with that idea' — meaning not in agreement/consistent with non-interference.", passage=p1, passage_title="Passage I (Q1–5)"),
        make_q(PID, 5, "Reading Comprehension", "What does 'strategic foothold' imply in the passage?",
               ["Valid entry", "Planned access", "Legitimate passage", "Sanctioned routes"], 1, "Reading Comprehension",
               "A 'strategic foothold' means planned, advantageous access/presence in a key region.", passage=p1, passage_title="Passage I (Q1–5)"),
        make_q(PID, 6, "Reading Comprehension", "What is 'international carbon trading system' here?",
               ["Counting carbon emissions by poor countries", "A system of counting carbons every year", "The exchange of carbon credits between nations", "Counting how developed countries evade accountability"], 2, "Reading Comprehension",
               "Defined directly as enabling 'nations to transfer credits to each other and offset their emission targets'.", passage=p2, passage_title="Passage II (Q6–10)"),
        make_q(PID, 7, "Reading Comprehension", "What is the third issue being mentioned in the context of 'share of the revenue'?",
               ["The revenue may not be shared with UN's Adaptation Fund.", "Developed countries would take the revenue from bilateral trading agreements.", "Poor countries will have to shoulder the major responsibilities.", "Accounting system will be in the hands of developed countries."], 0, "Reading Comprehension",
               "Whether a share of revenue from bilateral trading goes toward the UN's Adaptation Fund.", passage=p2, passage_title="Passage II (Q6–10)"),
        make_q(PID, 8, "Reading Comprehension", "'… forests to act as a carbon sink' means",
               ["Forests reduce carbon emission.", "Depletion of forest cover adds to carbon emission.", "Forests cannot reduce carbon emission.", "Forests can improve the environment."], 0, "Reading Comprehension",
               "A carbon sink absorbs/reduces carbon in the atmosphere.", passage=p2, passage_title="Passage II (Q6–10)"),
        make_q(PID, 9, "Reading Comprehension", "What is the concern about the integrity of the accounting system?",
               ["Developed countries and companies would not be adhering to the credit system.", "Developed countries and companies would be adhering to the credit system.", "Poor countries would not be adhering to the credit system on carbon emission.", "Poor countries would be adhering to the credit system on carbon emission."], 0, "Reading Comprehension",
               "Critics worry developed countries/companies could exploit credits and evade genuine cuts.", passage=p2, passage_title="Passage II (Q6–10)"),
        make_q(PID, 10, "Reading Comprehension", "Which of the following words is nearer to the meaning of the word 'protocol' in the text?",
               ["final truth", "school of thought", "formal ways of doing something", "meeting the target of 100%"], 2, "Reading Comprehension",
               "'Protocol' means formal procedures/agreements.", passage=p2, passage_title="Passage II (Q6–10)"),
        make_q(PID, 11, "Reading Comprehension", "What are the volatile components of inflation?",
               ["All subgroups in the index", "Components such as food and fuel", "Wholesale price index", "Inflation in the pipeline"], 1, "Reading Comprehension",
               "Explicitly states: 'the volatile components such as food and fuel'.", passage=p3, passage_title="Passage III (Q11–15)"),
        make_q(PID, 12, "Reading Comprehension", "Why are prices unlikely to abate in the short term?",
               ["Because of inflation in the pipeline", "Because prices once up never come back down", "Because international price situation is volatile", "Because of pressure from subgroups"], 0, "Reading Comprehension",
               "Explicitly states: 'considering the inflation in the pipeline — the wholesale price index continues to be in double digits — price pressures are unlikely to dissipate in the immediate term.'", passage=p3, passage_title="Passage III (Q11–15)"),
        make_q(PID, 13, "Reading Comprehension", "In what context are the words 'pass through' used in the passage?",
               ["That services sector will increase prices as demand picks up", "That manufacturing sector is bearing the burden of input costs", "That the economy is passing through price pressures", "That inflation will pass through the services sector"], 0, "Reading Comprehension",
               "Refers to services firms passing rising input costs onto consumers as demand firms up.", passage=p3, passage_title="Passage III (Q11–15)"),
        make_q(PID, 14, "Reading Comprehension", "Explain the meaning of the word 'quotidian' as used in the passage.",
               ["Existing", "Primary", "Main", "Day-to-day"], 3, "Reading Comprehension",
               "'Quotidian' means daily / day-to-day.", passage=p3, passage_title="Passage III (Q11–15)"),
        make_q(PID, 15, "Reading Comprehension", "Choose the most appropriate option that describes the meaning of the term 'unanchoring' as used in the passage.",
               ["Stability of inflation that will be securely anchored", "The rising anchor will free inflation", "The disjoint between inflation and its expectations", "Runaway inflation that is out of control"], 2, "Reading Comprehension",
               "'Unanchoring of inflation and inflation expectations' means expectations breaking loose/disconnecting from target stability.", passage=p3, passage_title="Passage III (Q11–15)"),
    ]

    # 2. Synonyms (Q16-20)
    syn_dir = "Select the option nearest in meaning to the word in «guillemets»."
    syns = [
        make_q(PID, 16, "Synonyms", "He is considered the «harbinger».",
               ["regressive messenger", "advance messenger", "overlooking messenger", "ancestor"], 1, "Synonyms",
               "'Harbinger' = forerunner / advance messenger.", directions=syn_dir),
        make_q(PID, 17, "Synonyms", "The «vista» of the villages is beautiful.",
               ["landscape", "location", "feature", "vitality"], 0, "Synonyms",
               "'Vista' = pleasing view / landscape.", directions=syn_dir),
        make_q(PID, 18, "Synonyms", "Her act was considered as most «lamentable».",
               ["appreciable", "acceptable", "permissible", "deplorable"], 3, "Synonyms",
               "'Lamentable' = regrettable / deplorable.", directions=syn_dir),
        make_q(PID, 19, "Synonyms", "The leader's «endurance» paid and he won the elections.",
               ["patience", "success", "enigma", "captivity"], 0, "Synonyms",
               "'Endurance' = persistence/patience under hardship.", directions=syn_dir),
        make_q(PID, 20, "Synonyms", "We are planning a «jaunt» for a while during the winter.",
               ["deliberation", "intersection", "expedition", "association"], 2, "Synonyms",
               "'Jaunt' = short pleasure trip / excursion / expedition.", directions=syn_dir),
    ]

    # 3. Completion of Sentences (Q21-30)
    comp_dir = "Complete the sentence with the correct alternative."
    comp = [
        make_q(PID, 21, "Completion of Sentences", "It is not that I do not take a decision,",
               ["I decide not to take a decision.", "I do not decide a decision.", "I had not taken a decision.", "I decide I would not have taken a decision."], 0, "Sentence Completion",
               "Consistent present tense and meaningful parallel contrast.", directions=comp_dir),
        make_q(PID, 22, "Completion of Sentences", "If I were in your position,",
               ["I had been accepting this compensation.", "I would not accept this compensation.", "I would not have been accepting this compensation.", "should I not accept the compensation."], 1, "Conditionals",
               "Type 2 conditional: 'If I were..., I would not accept...'.", directions=comp_dir),
        make_q(PID, 23, "Completion of Sentences", "Having written many novels and short stories,",
               ["she cannot be feeling about life.", "she is to feel life too big to understand.", "she should not have being feeling for life.", "she feels life is too vast to understand."], 3, "Sentence Completion",
               "Only grammatically sound and natural clause.", directions=comp_dir),
        make_q(PID, 24, "Completion of Sentences", "There are many career options,",
               ["you can choose any of them.", "you can choose many of them.", "you should choose none of them.", "you would choose one of them."], 0, "Sentence Completion",
               "'Any of them' matches selecting from many career options.", directions=comp_dir),
        make_q(PID, 25, "Completion of Sentences", "If you had prepared well,",
               ["you would have been fared well.", "you will have fared well.", "you must have to fare well.", "you would have fared well."], 3, "Conditionals",
               "Type 3 conditional: 'If + past perfect → would have + V3'.", directions=comp_dir),
        make_q(PID, 26, "Completion of Sentences", "Where there is a will,",
               ["there should be way.", "there is a way.", "there would have been a way.", "there may have been a way."], 1, "Proverbs",
               "Standard proverb: 'Where there is a will, there is a way.'", directions=comp_dir),
        make_q(PID, 27, "Completion of Sentences", "\"It is getting dark,",
               ["must I turn on the lights?\"", "should I be turning the lights?\"", "may I be turning on the lights?\"", "can I turn on the lights?\""], 3, "Modals",
               "Natural polite/practical question: 'can I turn on the lights?'", directions=comp_dir),
        make_q(PID, 28, "Completion of Sentences", "Once I met a traveller",
               ["who said he had been to an ancient place.", "he said he had been to an ancient place.", "who can be said he had been to an ancient place.", "he said an ancient place had been to him."], 0, "Relative Clauses",
               "Relative pronoun 'who' properly links to 'a traveller'.", directions=comp_dir),
        make_q(PID, 29, "Completion of Sentences", "Man is the greatest truth of all,",
               ["nothing can be with him.", "there is nothing beyond him.", "there cannot be nothing to him.", "there is nothing truth about him."], 1, "Sentence Completion",
               "Matches the philosophical statement cleanly ('nothing beyond him').", directions=comp_dir),
        make_q(PID, 30, "Completion of Sentences", "If your life is circumscribed by habits alone,",
               ["you were merely an imitating machine.", "you are merely an imitative machine.", "you were merely an imitative machine.", "you can be living in an imitative world."], 1, "Conditionals",
               "Type 0/1 general truth uses simple present: 'you are merely an imitative machine.'", directions=comp_dir),
    ]

    # 4. Ordering of Words (Q31-40)
    oow_dir = "Rearrange P, Q, R, S to form a meaningful sentence."
    oow = [
        make_q(PID, 31, "Ordering of Words", "[P] in the filaments of / [Q] rubidium is used / [R] which convert light energy into electrical energy / [S] photoelectric cells",
               ["QPSR", "QSRP", "SRQP", "RSQP"], 0, "Sentence Rearrangement",
               "Q (rubidium is used) → P (in the filaments of) → S (photoelectric cells) → R (which convert light energy...).", directions=oow_dir),
        make_q(PID, 32, "Ordering of Words", "[P] he urged so many to get involved / [Q] who has left his mark / [R] this is the final word of an educational philosopher / [S] on a world in which",
               ["RSPQ", "SPQR", "QPRS", "RQSP"], 3, "Sentence Rearrangement",
               "R (educational philosopher) → Q (who has left his mark) → S (on a world in which) → P (he urged so many to get involved).", directions=oow_dir),
        make_q(PID, 33, "Ordering of Words", "[P] or the opposite / [Q] where you say one thing / [R] irony is a figure of speech / [S] while you mean another",
               ["RSQP", "QSPR", "RQSP", "PSQR"], 2, "Sentence Rearrangement",
               "R (irony is a figure of speech) → Q (where you say one thing) → S (while you mean another) → P (or the opposite).", directions=oow_dir),
        make_q(PID, 34, "Ordering of Words", "[P] across the world / [Q] in the Middle East has changed / [R] the discovery of petroleum / [S] the lifestyle of the people",
               ["RSPQ", "QPRS", "SRQP", "RQSP"], 3, "Sentence Rearrangement",
               "R (discovery of petroleum) → Q (in the Middle East has changed) → S (the lifestyle of the people) → P (across the world).", directions=oow_dir),
        make_q(PID, 35, "Ordering of Words", "[P] as a source of energy / [Q] the camel uses fat / [R] in the desert / [S] during its long journey",
               ["QPSR", "QRSP", "RSPQ", "SPRQ"], 0, "Sentence Rearrangement",
               "Q (camel uses fat) → P (as a source of energy) → S (during its long journey) → R (in the desert).", directions=oow_dir),
        make_q(PID, 36, "Ordering of Words", "[P] must support the main part / [Q] the beginning and the concluding lines / [R] described in the story / [S] or the events",
               ["QSRP", "QPSR", "RSQP", "SRQP"], 1, "Sentence Rearrangement",
               "Q → P (must support the main part) → S (or the events) → R (described in the story).", directions=oow_dir),
        make_q(PID, 37, "Ordering of Words", "[P] is being systematically damaged / [Q] our beautiful riverine ecosystem / [R] by industrial pollution / [S] channelled into rivers",
               ["RSPQ", "PQRS", "QPRS", "SRQP"], 2, "Sentence Rearrangement",
               "Q → P → R → S.", directions=oow_dir),
        make_q(PID, 38, "Ordering of Words", "[P] the film industry due to / [Q] nearness to the viewers / [R] its ready availability and / [S] the television screen is challenging",
               ["QRPS", "SPRQ", "SQRP", "RSPQ"], 1, "Sentence Rearrangement",
               "S (television screen is challenging) → P (the film industry due to) → R (its ready availability and) → Q (nearness to the viewers).", directions=oow_dir),
        make_q(PID, 39, "Ordering of Words", "[P] they built an Artificial Intelligence system / [Q] researchers say that / [R] makes ethical judgments / [S] that like humans",
               ["QPSR", "PSRQ", "QRSP", "PRSQ"], 0, "Sentence Rearrangement",
               "Q (researchers say that) → P (they built an AI system) → S (that like humans) → R (makes ethical judgments).", directions=oow_dir),
        make_q(PID, 40, "Ordering of Words", "[P] he is a fool, it is that / [Q] others think intelligently / [R] it is not that / [S] he does not think",
               ["PSQR", "RPSQ", "QRSP", "SRPQ"], 1, "Sentence Rearrangement",
               "R (it is not that) → P (he is a fool, it is that) → S (he does not think) → Q (others think intelligently).", directions=oow_dir),
    ]

    # 5. Cloze Composition (Q41-50)
    cloze_p = (
        "Banking is _____(41)_____ essential building block to reach greater prosperity and help build a better system "
        "_____(42)_____ financial services can create a path out of poverty. However, big traditional banks often exclude "
        "low-income populations _____(43)_____ requirements or by using historically discriminatory practices that keep "
        "_____(44)_____ low-income customers _____(45)_____ from formal finance. Modern lifestyles are predicated "
        "_____(46)_____ debt. If you have a stable and reliable income, have a bank account with access to a range "
        "_____(47)_____ modern financial products, you can manage your debts efficiently. This _____(48)_____ what the "
        "entire financial system is for. But debt _____(49)_____ a lifetime's trap if you don't have easy access to "
        "_____(50)_____ financial products."
    )
    cloze_t = "Cloze Passage (Q41–50)"
    cloze = [
        make_q(PID, 41, "Cloze Composition", "Blank (41):", ["an", "a", "the", "some"], 0, "Cloze Test", "'essential' starts with a vowel sound → 'an essential building block'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 42, "Cloze Composition", "Blank (42):", ["were", "where", "which", "whose"], 1, "Cloze Test", "'A better system where financial services can create a path...'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 43, "Cloze Composition", "Blank (43):", ["by", "to", "with", "for"], 0, "Cloze Test", "Parallel with 'or by using...': 'by requirements' (or 'with requirements' — standard CDS key favors 'with' or 'by'; flagged lightly).", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 44, "Cloze Composition", "Blank (44):", ["this", "these", "where", "which"], 1, "Cloze Test", "Plural noun 'low-income customers' takes 'these'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 45, "Cloze Composition", "Blank (45):", ["way", "for", "away", "near"], 2, "Cloze Test", "'Keep... away from formal finance.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 46, "Cloze Composition", "Blank (46):", ["on", "with", "for", "in"], 0, "Cloze Test", "Fixed preposition: 'predicated on'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 47, "Cloze Composition", "Blank (47):", ["to", "with", "for", "of"], 3, "Cloze Test", "'A range of modern financial products.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 48, "Cloze Composition", "Blank (48):", ["has", "was", "is", "means"], 2, "Cloze Test", "'This is what the entire financial system is for.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 49, "Cloze Composition", "Blank (49):", ["becomes", "become", "comes for", "goes"], 0, "Cloze Test", "Singular subject 'debt' takes 'becomes'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 50, "Cloze Composition", "Blank (50):", ["that", "this", "which", "these"], 3, "Cloze Test", "Plural noun 'financial products' takes 'these'.", passage=cloze_p, passage_title=cloze_t),
    ]

    # 6. Prepositions and Determiners (Q51-60)
    prep_dir = "Select the most appropriate preposition or determiner."
    preps = [
        make_q(PID, 51, "Prepositions and Determiners", "Rahul must have received the dues _______ now.", ["by", "till", "for", "to"], 0, "Prepositions", "'By now' = at or before the present moment.", directions=prep_dir),
        make_q(PID, 52, "Prepositions and Determiners", "How many students have come _______ you for the programme?", ["along with", "by", "for", "till"], 0, "Prepositions", "'Come along with you' = accompanied you.", directions=prep_dir),
        make_q(PID, 53, "Prepositions and Determiners", "You need to make others feel that you are second _______ none.", ["by", "to", "with", "for"], 1, "Prepositions", "Idiom: 'second to none'.", directions=prep_dir),
        make_q(PID, 54, "Prepositions and Determiners", "Scholars are often caught on the horns of _______ dilemma.", ["the", "some", "a", "few"], 2, "Idioms & Articles", "Idiom: 'on the horns of a dilemma'.", directions=prep_dir),
        make_q(PID, 55, "Prepositions and Determiners", "Amid _______ few incidents of violence, the voting went on well.", ["a", "some", "no article", "an"], 0, "Determiners", "'A few' = a small number of countable incidents.", directions=prep_dir),
        make_q(PID, 56, "Prepositions and Determiners", "_______ university is a place for thinking and learning.", ["An", "A", "The", "Some"], 1, "Articles", "'University' begins with consonant /juː/ sound → 'A university'.", directions=prep_dir),
        make_q(PID, 57, "Prepositions and Determiners", "Education is a manifestation of _______ perfection already in man.", ["a", "the", "some", "to"], 1, "Articles", "Definite article 'the' specifies the particular perfection already in man.", directions=prep_dir),
        make_q(PID, 58, "Prepositions and Determiners", "Entry _______ the building was restricted due to the COVID-19 pandemic.", ["into", "of", "for", "by"], 0, "Prepositions", "'Entry into' a building/place.", directions=prep_dir),
        make_q(PID, 59, "Prepositions and Determiners", "Ranjit has been elected as _______ leader of the group in the house.", ["the", "a", "an", "some"], 0, "Articles", "Unique official position: 'the leader of the group'.", directions=prep_dir),
        make_q(PID, 60, "Prepositions and Determiners", "System performance was demonstrated _______ the Drop Zone from an altitude of 5000 m.", ["by", "at", "in", "with"], 1, "Prepositions", "Specific location/point: 'at the Drop Zone'.", directions=prep_dir),
    ]

    # 7. Ordering of Sentences (Q61-70)
    oos_dir = "Select the proper sequence of P, Q, R, S between S1 and S6."
    oos = [
        make_q(PID, 61, "Ordering of Sentences",
               "S1: A licensee who wants to surrender his license shall apply in Form X to the licensing officer.\n"
               "P: This shall not entitle the licensee to any compensation by way of license fee in any form.\n"
               "Q: If the licensing officer is satisfied, he may accept the surrender.\n"
               "R: The license shall be deemed to have been terminated from the date of such acceptance.\n"
               "S: The application shall be accompanied by a declaration of stock in Form V.\n"
               "S6: The licensee who has surrendered his license shall be allowed to sell the antiquities declared to another licensee or a recognized museum in India.",
               ["PQRS", "SRQP", "SQRP", "SQPR"], 2, "Para Jumbles",
               "S (the application accompanied by Form V) → Q (officer may accept) → R (deemed terminated from such acceptance) → P (no compensation).", directions=oos_dir),
        make_q(PID, 62, "Ordering of Sentences",
               "S1: Haryana has achieved the 2nd rank among States in Logistics Ease Across Different States (LEADS) – 2021 report.\n"
               "P: This makes Haryana a top performer in the northern cluster of land-locked States.\n"
               "Q: The State has taken a leap from the 6th overall position in the previous evaluation (2019).\n"
               "R: The improvement in ranking reflects focused initiatives by the State in improving the infrastructure.\n"
               "S: The report aims to evaluate and rank States / UTs based on the efficiency of their logistics and initiatives taken.\n"
               "S6: LEADS 2021 framework evaluated States / UTs on 21 indicators, including 17 perceptions and four objectives-based indicators.",
               ["QRPS", "QSPR", "SRQP", "RQSP"], 0, "Para Jumbles",
               "Q (leap from 6th) → R (improvement reflects initiatives) → P (makes Haryana top performer) → S (the report aims to evaluate → S6).", directions=oos_dir),
        make_q(PID, 63, "Ordering of Sentences",
               "S1: Wind power is an inexhaustible source of clean energy.\n"
               "P: During the last decade, power production from the wind increased more than 25%.\n"
               "Q: Although the cost of electrical energy produced by the wind depends on favourable sites for the location of wind turbines, wind power is already cost competitive with power produced from fossil fuels.\n"
               "R: Much of the growth was in Europe, where most of the world's 17,000 megawatts of wind power is generated.\n"
               "S: One expert calls wind generation the fastest-growing electricity-producing technology in the world.\n"
               "S6: As examples, 13% of Denmark's power and more than 20% of power in the Netherlands, Spain and Germany is supplied by the wind.",
               ["PQRS", "SRPQ", "QSPR", "RPSQ"], 2, "Para Jumbles",
               "Q (cost competitive) → S (fastest-growing) → P (increased more than 25%) → R (much of the growth in Europe → S6 examples).", directions=oos_dir),
        make_q(PID, 64, "Ordering of Sentences",
               "S1: Education, it is believed, is inseparable from our societal aspirations.\n"
               "P: Education, as many would argue, was for realization of the Ultimate and the Absolute.\n"
               "Q: In ancient times, for example, there was a distinctive spiritual meaning associated with education.\n"
               "R: As these aspirations/world views undergo a process of transformation with the changing times, so does the meaning for education.\n"
               "S: It was to overcome the finiteness of existence: all earthly temptations and desires.\n"
               "S6: But, for a modern/technical mind, this preoccupation with supreme spiritual knowledge may not hold such fascination.",
               ["RPSQ", "SRQP", "QRPS", "RQPS"], 3, "Para Jumbles",
               "R (as these aspirations change) → Q (in ancient times, spiritual meaning) → P (realization of Ultimate) → S (overcome finiteness → S6).", directions=oos_dir),
        make_q(PID, 65, "Ordering of Sentences",
               "S1: He resisted colonial education not just because it came from the West.\n"
               "P: Essentially, he disliked its inherent elitism, its irrelevance as far as the needs of India's rural masses were concerned.\n"
               "Q: For example, it was difficult for him to accept English as the medium of instruction, because he felt that it has created a permanent bar between the highly educated few and the uneducated many.\n"
               "R: Moreover, with his profound pedagogic sensitivity he could see the damaging effect of colonial education.\n"
               "S: He also felt that English made one a stranger in one's own land.\n"
               "S6: Besides, with this kind of education, one could not appreciate the dignity of manual labour.",
               ["PRQS", "SQPR", "PQRS", "QRSP"], 0, "Para Jumbles",
               "P (essentially disliked elitism) → R (moreover, damaging effect) → Q (for example, English as medium) → S (also felt English made one a stranger → S6 'Besides').", directions=oos_dir),
        make_q(PID, 66, "Ordering of Sentences",
               "S1: A corpus is an abundant source of samples of English usage.\n"
               "P: If this is to be of the meaning that has been previously explained, they cannot just be picked out of the corpus at random.\n"
               "Q: If they are to function as examples, however, then we need to ask just what it is they are intended to be examples of.\n"
               "R: Samples of the language, isolated from their natural context of use, will not normally exemplify word meanings, but will simply show one instance of the word's actual occurrence.\n"
               "S: This is because the context will usually make it unnecessary to spell the meaning out.\n"
               "S6: It is not only the previously explained meaning of the word that we might want a sample to exemplify, however, but also its collocational tendencies.",
               ["QPSR", "RPSQ", "PQRS", "SPQR"], 1, "Para Jumbles",
               "R (samples isolated from context) → P (cannot be picked at random) → S (this is because context...) → Q (if they are to function as examples... → S6 'It is not only...'). Note options: QPSR/RPSQ/PQRS/SPQR; standard key is RPSQ or QPSR (flagged).",
               review_required=True, review_reason="Both RPSQ and QPSR are debated in unofficial keys; RPSQ directly echoes 'samples' from S1.", directions=oos_dir),
        make_q(PID, 67, "Ordering of Sentences",
               "S1: Historians have often explained religious and social reform in India in the nineteenth century as a result of the Western impact upon the minds of men.\n"
               "P: With that purpose, we seek to analyze the thoughts and activities of individuals who were both religious reformers and vernacular publicists.\n"
               "Q: The equation of westernization and modernization has given way to a search for the indigenous sources of social changes.\n"
               "R: Recognizing the modernity of tradition is one thing however, whereas understanding the intellectual processes that produced indigenously generated change is another.\n"
               "S: Others have recognized that this was entirely too simple an explanation for the intellectual and social changes that took place in India and other places that fell under the foreign colonial rule.\n"
               "S6: Each of these vernacular-using reformers derived his arguments from within his own tradition.",
               ["QRSP", "RQPS", "SQRP", "SPRQ"], 2, "Para Jumbles",
               "S (others recognized 'this' was too simple) → Q (equation gave way to indigenous sources) → R (recognizing vs understanding) → P (with that purpose, vernacular publicists → S6).", directions=oos_dir),
        make_q(PID, 68, "Ordering of Sentences",
               "S1: The country has experienced unprecedented economic development since the adoption of the New Economic Policy in the year 1999.\n"
               "P: The middle classes have been the greatest beneficiary of the policy, who today enjoy far greater levels of income than their previous generations.\n"
               "Q: In the immediate aftermath of the newly announced policy, there was apprehension in the minds of the people.\n"
               "R: Within a few years, however, the beneficial impact of the newly announced policy became manifest through higher GDP and a thriving economy.\n"
               "S: Faced with a critical foreign exchange crisis, the country adopted the policy in the Union Budget presented in the year 1999.\n"
               "S6: If the country dreams of a much larger economy today, much of the optimism is due to the policy changes that took place in the year 1999.",
               ["SQRP", "RQSP", "SPRQ", "QSPR"], 0, "Para Jumbles",
               "S (adopted the policy due to forex crisis; note PDF prints 1999 instead of 1991) → Q (immediate apprehension) → R (within a few years, however, higher GDP) → P (middle classes greatest beneficiary).", directions=oos_dir),
        make_q(PID, 69, "Ordering of Sentences",
               "S1: The Indian co-operative movement is probably one of the largest, strongest and the oldest in the world with widespread spatial coverage, diversified business activities and ample success stories.\n"
               "P: It has celebrated its Centenary very recently.\n"
               "Q: It is structured around the Rochdale Principles and Raiffeisen Model in wake of miseries of peasantry.\n"
               "R: It is termed as the \"economic miracle\" of the last century.\n"
               "S: Ever since the officially sponsored Act of 1904, the Movement has passed through a number of phases.\n"
               "S6: Co-operatives have been organized in areas like credit, marketing, distribution, dairy development, industry, sugar and so on.",
               ["QRPS", "RPQS", "PQRS", "SQRP"], 0, "Para Jumbles",
               "Q (how it is structured) → R (economic miracle) → P (celebrated Centenary) → S (since Act of 1904, passed through phases).", directions=oos_dir),
        make_q(PID, 70, "Ordering of Sentences",
               "S1: Degenerative and man-made diseases, or rather, non-communicable diseases mark epidemiological transition in the contemporary world.\n"
               "P: Scholars reiterate that epidemiological transition and structural change in the disease pattern are inevitable.\n"
               "Q: This transition is the result of rapid increments in urbanization and industrialization.\n"
               "R: He argued that the disease pattern is shifting from the predominance of infectious and parasitic diseases to chronic and man-made diseases.\n"
               "S: Omran's epidemiological transition theory, 1971 portrayed a clear picture of the changing pattern of diseases prevalent all over the world.\n"
               "S6: This transition has led to the rise of living standards in general, whereby people enjoy a sedentary lifestyle with good socio-economic profile.",
               ["SRQP", "PSRQ", "PQRS", "RQPS"], 1, "Para Jumbles",
               "P (scholars reiterate...) → S (Omran's 1971 theory) → R ('He' = Omran argued...) → Q (this transition is the result of urbanization → S6).", directions=oos_dir),
    ]

    # 8. Word Meaning — Select sentence using the word correctly (Q71-80)
    wm_dir = "Select the sentence using the given word correctly."
    wm = [
        make_q(PID, 71, "Word Meaning", "'Alibi'",
               ["The accused was acquitted because he provided an alibi.",
                "The accused was acquitted because his alibi was not accepted.",
                "The accused was acquitted because his alibi was false.",
                "The accused was convicted because he provided an alibi."], 0, "Word Usage",
               "A valid alibi proves one was elsewhere, leading to acquittal.", directions=wm_dir),
        make_q(PID, 72, "Word Meaning", "'Continuously'",
               ["The waves lapped upon the shores continuously.",
                "The fellows at the academy follow their exercise routine continuously.",
                "The giant piston at the oil rig hammered the ground continuously.",
                "The water was flowing from the leaking tap continuously."], 3, "Word Usage",
               "'Continuously' means without interruption (unlike 'continually' for repeated actions like waves/hammers/routines); flowing water is uninterrupted.", directions=wm_dir),
        make_q(PID, 73, "Word Meaning", "'Elicit'",
               ["The call centre's operations were found to be elicit.",
                "The elicit ties between them were discovered by chance.",
                "The demand for further information did not elicit an enthusiastic response.",
                "The elicit reasons stated were found to be insufficient."], 2, "Word Usage",
               "'Elicit' (verb) = draw out a response; (a)/(b)/(d) confuse it with 'illicit' (illegal).", directions=wm_dir),
        make_q(PID, 74, "Word Meaning", "'Climactic'",
               ["The climactic degradations shall lead to cataclysmic weather change.",
                "The climactic changes in the environment will impact the entire world.",
                "The climactic outcomes of restrained sustainability are positive.",
                "The climactic changes presaging environmental disaster are predicted to unfold soon."], 2, "Word Usage",
               "'Climactic' means culminating/peak (from 'climax'), whereas 'climatic' refers to weather/climate.", directions=wm_dir),
        make_q(PID, 75, "Word Meaning", "'Affect'",
               ["The new diet did not seem to have any affect on her health.",
                "For the new scheme to take affect, certain conditions have to be met.",
                "In affect, we are back to where we were before.",
                "The changed circumstances seemed to visibly affect her."], 3, "Word Usage",
               "'Affect' is the verb meaning to influence; (a)/(b)/(c) require the noun 'effect'.", directions=wm_dir),
        make_q(PID, 76, "Word Meaning", "'Discrete'",
               ["The manager was asked to make discrete enquiries about the new client.",
                "The discrete noise-cancelling headphones are very expensive.",
                "The discrete series had many intervening gaps.",
                "It is important to be discrete while dealing with sensitive material."], 2, "Word Usage",
               "'Discrete' = separate/distinct with gaps; (a)/(d) confuse it with 'discreet' (tactful/cautious).", directions=wm_dir),
        make_q(PID, 77, "Word Meaning", "'It's'",
               ["It's nature is susceptible to rapid change.",
                "What is it about it's performance that has impressed you?",
                "It's imperative that you study hard for success.",
                "What about it's value in the international market?"], 2, "Word Usage",
               "'It's' = 'it is'; (a)/(b)/(d) need the possessive determiner 'its'.", directions=wm_dir),
        make_q(PID, 78, "Word Meaning", "'Amidst'",
               ["Amidst them who do you think is better?",
                "There was a lot of confusion amidst his mind.",
                "Amidst all the confusion the thief managed to slink away unnoticed.",
                "Who amidst you shall be brave enough to pick up the gauntlet?"], 2, "Word Usage",
               "'Amidst' means in the middle of (circumstances/events like confusion).", directions=wm_dir),
        make_q(PID, 79, "Word Meaning", "'Less'",
               ["There are less than fourteen people attending the seminar.",
                "Less states are fulfilling the targets set by the union ministry.",
                "There is less sugar in the tea than what I asked for.",
                "There are very less days left before the examinations begin."], 2, "Word Usage",
               "'Less' is used with uncountable nouns ('sugar'); countable nouns take 'fewer'.", directions=wm_dir),
        make_q(PID, 80, "Word Meaning", "'Practise'",
               ["It is common practise to greet friends during festivals.",
                "It has been the practise of academics to recommend students for higher studies.",
                "What is the particular practise of your neighbours that you are objecting to?",
                "It is important to practise regularly to ensure good performance on match day."], 3, "Word Usage",
               "In British/Indian English, 'practise' is the verb ('to practise regularly'); 'practice' is the noun.", directions=wm_dir),
    ]

    # 9. Fill in the Blanks (Q81-90)
    fib_dir = "Choose the best word/phrase to fill in the blank."
    fib = [
        make_q(PID, 81, "Fill in the Blanks", "He _______ waiting for you since morning.", ["have been", "has been", "is", "had been"], 1, "Tenses", "'Since morning' with singular 'He' takes present perfect continuous 'has been'.", directions=fib_dir),
        make_q(PID, 82, "Fill in the Blanks", "If a Time Machine _______ you anywhere for one day, where would you go?", ["may take", "could take", "will take", "shall take"], 1, "Conditionals", "Hypothetical Type 2 conditional ('would you go') pairs with 'could take'.", directions=fib_dir),
        make_q(PID, 83, "Fill in the Blanks", "What you propose is _______ .", ["on question", "in question", "where the question", "out of the question"], 3, "Idioms & Phrases", "'Out of the question' = completely impossible/unacceptable.", directions=fib_dir),
        make_q(PID, 84, "Fill in the Blanks", "The campaign is in _______ .", ["full swing", "full of circles", "full length", "full mode"], 0, "Idioms & Phrases", "Idiom: 'in full swing'.", directions=fib_dir),
        make_q(PID, 85, "Fill in the Blanks", "Life has been thrown _______ due to the weather conditions in the city.", ["in the gear", "out of gear", "about", "in spirits"], 1, "Idioms & Phrases", "Idiom: 'thrown out of gear' = disrupted.", directions=fib_dir),
        make_q(PID, 86, "Fill in the Blanks", "Had he told me the news beforehand, I _______ careful and saved my money.", ["should have been", "had been", "will be", "would have been"], 3, "Conditionals", "Type 3 conditional: 'Had he told me... I would have been careful.'", directions=fib_dir),
        make_q(PID, 87, "Fill in the Blanks", "He feels that he has been _______ .", ["taken for granted", "taken as granted", "taken for ease", "taken in it"], 0, "Idioms & Phrases", "Idiom: 'taken for granted'.", directions=fib_dir),
        make_q(PID, 88, "Fill in the Blanks", "He has the _______ touch of a maestro.", ["grating", "strong", "silken", "heavy"], 2, "Collocations", "'Silken touch' describes effortless mastery.", directions=fib_dir),
        make_q(PID, 89, "Fill in the Blanks", "He is one of the _______ in the country.", ["well-known journalists", "well-known journalist", "well-renowned journalists", "journalist"], 0, "Subject-Verb / Nouns", "'One of the' takes a plural noun; 'well-renowned' is redundant, so 'well-known journalists' is best.", directions=fib_dir),
        make_q(PID, 90, "Fill in the Blanks", "The population of Mumbai and Delhi is greater than _______ city in India.", ["all other", "any other", "any", "other"], 1, "Comparatives", "Singular 'city' requires 'any other city in India'.", directions=fib_dir),
    ]

    # 10. Usage of Paired Words (Q91-100)
    pw_dir = "Choose the option describing the meaning of both words."
    pw = [
        make_q(PID, 91, "Usage of Paired Words", "'Perspicacity' and 'Perspicuity'",
               ["Perspicacity means ability to discern and Perspicuity means lucidity of expression",
                "Perspicacity means lucidity of expression and Perspicuity means ability to discern",
                "Perspicacity means tenacity and Perspicuity means lucidity of expression",
                "Perspicacity means ability to discern and Perspicuity means tenacity"], 0, "Paired Words",
               "Perspicacity = keen insight; Perspicuity = clarity of expression.", directions=pw_dir),
        make_q(PID, 92, "Usage of Paired Words", "'Complaisant' and 'Complacent'",
               ["Complaisant means overconfident and Complacent means in the same place",
                "Complaisant means eager to please and Complacent means overconfident",
                "Complaisant means eager to please and Complacent means in the same place",
                "Complaisant means overconfident and Complacent means eager to please"], 1, "Paired Words",
               "Complaisant = willing to please; Complacent = smugly self-satisfied.", directions=pw_dir),
        make_q(PID, 93, "Usage of Paired Words", "'Compliment' and 'Complement'",
               ["Compliment means to enhance and Complement means to praise",
                "Compliment means to go well with and Complement means to praise",
                "Compliment means to praise and Complement means to go well with",
                "Compliment means to enhance and Complement means to go well with"], 2, "Paired Words",
               "Compliment = praise; Complement = complete/go well with.", directions=pw_dir),
        make_q(PID, 94, "Usage of Paired Words", "'Deify' and 'Defy'",
               ["To deify means to confer upon one the status of God and to defy means to oppose",
                "To deify means to confer upon one the status of God and to defy means to deny",
                "To deify means to oppose and to defy means to confer upon one the status of God",
                "To deify means to oppose and to defy means to deny"], 0, "Paired Words",
               "Deify = worship as a god; Defy = openly resist/oppose.", directions=pw_dir),
        make_q(PID, 95, "Usage of Paired Words", "'Evoke' and 'Invoke'",
               ["Evoke means to elicit a response and Invoke means to provoke",
                "Evoke means to call upon through an appeal and Invoke means to elicit a response",
                "Evoke means to provoke and Invoke means to call upon through an appeal",
                "Evoke means to elicit a response and Invoke means to call upon through an appeal"], 3, "Paired Words",
               "Evoke = bring to mind/elicit; Invoke = call upon/cite in appeal.", directions=pw_dir),
        make_q(PID, 96, "Usage of Paired Words", "'Sympathy' and 'Empathy'",
               ["Sympathy means sharing another's feelings and Empathy means understanding another's feelings",
                "Sympathy means expressing another's feelings and Empathy means sharing another's feelings",
                "Sympathy means pitying another's feelings and Empathy means emphasising another's feelings",
                "Sympathy means emphasising another's feelings and Empathy means pitying another's feelings"], 0, "Paired Words",
               "Sympathy = feeling pity/sharing sorrow; Empathy = deeply understanding another's feelings.", directions=pw_dir),
        make_q(PID, 97, "Usage of Paired Words", "'Accept' and 'Except'",
               ["Accept means to exclude and Except means to agree",
                "Accept means to agree and Except means to extend",
                "Accept means to agree and Except means to exclude",
                "Accept means to extend and Except means to agree"], 2, "Paired Words",
               "Accept = receive/agree; Except = exclude.", directions=pw_dir),
        make_q(PID, 98, "Usage of Paired Words", "'Reward' and 'Award'",
               ["Reward is compensation for effort and Award is prize for recognition",
                "Reward is prize for recognition and Award is compensation for effort",
                "Reward is prize for recognition and Award is gift from someone",
                "Reward is gift from someone and Award is compensation for effort"], 0, "Paired Words",
               "Reward = return for effort/service; Award = formal prize/honour for achievement.", directions=pw_dir),
        make_q(PID, 99, "Usage of Paired Words", "'Emigrate' and 'Immigrate'",
               ["Emigrate means to illegally go to another country and Immigrate means to arrive at another country",
                "Emigrate means to arrive at another country and Immigrate means to leave for another country",
                "Emigrate means to leave for another country and Immigrate means to illegally enter a country",
                "Emigrate means to leave for another country and Immigrate means to arrive at another country"], 3, "Paired Words",
               "Emigrate = exit/leave one's country; Immigrate = enter/arrive in another.", directions=pw_dir),
        make_q(PID, 100, "Usage of Paired Words", "'Immolate' and 'Emulate'",
               ["Immolate means to sacrifice and Emulate means to follow someone out of admiration",
                "Immolate means to burn and Emulate means to wear ornaments",
                "Immolate means to burn and Emulate means to simulate",
                "Immolate means to destroy and Emulate means to imitate"], 0, "Paired Words",
               "Immolate = kill/offer as sacrifice (especially by fire); Emulate = imitate to match/surpass someone admired.", directions=pw_dir),
    ]

    # 11. Spotting Errors (Q101-110)
    err_dir = "Identify the error part (a), (b), or (c); select (d) for No error."
    errors = [
        make_q(PID, 101, "Spotting Errors", "(a) It would be nice to have (b) a good evening stroll (c) after five hours of office. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "'After five hours at the office' / 'in the office' is idiomatic (not 'of office').", directions=err_dir),
        make_q(PID, 102, "Spotting Errors", "(a) Arun likes (b) Geography more than (c) he likes History. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting", "Grammatically correct.", directions=err_dir),
        make_q(PID, 103, "Spotting Errors", "(a) While the solar energy has grabbed the spotlight, (b) wind power too has been made steady progress (c) across the world and in India. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "Active voice required: 'has been making' or 'has made' (not passive 'has been made').", directions=err_dir),
        make_q(PID, 104, "Spotting Errors", "(a) Pride brings a (b) great dealing of vanity, (c) an egotistic inflation. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "Quantifier idiom is 'a great deal of vanity' (not 'dealing').", directions=err_dir),
        make_q(PID, 105, "Spotting Errors", "(a) Persuasion happens only (b) when someone takes a stand (c) from which he has unwilling to move. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Linking verb required: 'he is unwilling to move' (not 'has unwilling').", directions=err_dir),
        make_q(PID, 106, "Spotting Errors", "(a) The food consumed (b) is converted on (c) the body into glucose. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting", "Wrong preposition: 'converted in the body' (or 'by the body'), not 'on'.", directions=err_dir),
        make_q(PID, 107, "Spotting Errors", "(a) This testing method requires (b) one to fast overnight after which (c) the fasting blood sugar level is measured. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting", "Grammatically correct.", directions=err_dir),
        make_q(PID, 108, "Spotting Errors", "(a) Multiple research studies (b) have laid emphasis on the importance (c) of walking to improved glucose control. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Should be 'for improved glucose control' or 'to improve glucose control'.", directions=err_dir),
        make_q(PID, 109, "Spotting Errors", "(a) This also allows (b) individual writers (c) to play his strengths. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Plural 'individual writers' requires 'their strengths' (and idiom 'play to their strengths').", directions=err_dir),
        make_q(PID, 110, "Spotting Errors", "(a) As a screen writer, (b) there are, broadly speaking, (c) two kind of jobs in the film world. (d) No error",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting", "Plural quantifier 'two' requires 'two kinds of jobs' (not 'kind').", directions=err_dir),
    ]

    # 12. Parts of Speech (Q111-120)
    pos_dir = "Identify the part of speech of the word shown in «guillemets»."
    pos = [
        make_q(PID, 111, "Parts of Speech", "He headed the Indian freedom struggle «which» paved the way for non-violent struggle for other countries in the 20th century.",
               ["Relative pronoun", "Adjective", "Interrogative", "Assertive"], 0, "Parts of Speech", "'Which' introduces a relative clause referring to 'struggle'.", directions=pos_dir),
        make_q(PID, 112, "Parts of Speech", "«Where» there is peace for some time, there will be prosperity.",
               ["Interrogative", "Adverb", "Adjective", "Relative pronoun"], 1, "Parts of Speech", "Relative/subordinating adverb of place.", directions=pos_dir),
        make_q(PID, 113, "Parts of Speech", "«Alas!» We have been defeated.",
               ["Adjective", "Connector", "Interjection", "Interrogative"], 2, "Parts of Speech", "'Alas!' expresses grief — an interjection.", directions=pos_dir),
        make_q(PID, 114, "Parts of Speech", "A «zero» is a zero always.",
               ["Noun", "Compound noun", "Pronoun", "Adjective"], 0, "Parts of Speech", "Preceded by article 'A', 'zero' is a noun.", directions=pos_dir),
        make_q(PID, 115, "Parts of Speech", "May you be «blessed» with all good things of life.",
               ["Verb", "Adverb", "Noun", "Pronoun"], 0, "Parts of Speech", "'Blessed' is the past participle of the verb 'bless' in the passive optative structure.", directions=pos_dir),
        make_q(PID, 116, "Parts of Speech", "The lake is one of the more «beautiful» ones in the country.",
               ["Adjective", "Adverb", "Quantifier", "Noun"], 0, "Parts of Speech", "Describes 'ones' (lakes) — adjective.", directions=pos_dir),
        make_q(PID, 117, "Parts of Speech", "«Honesty» is the best policy.",
               ["Countable noun", "Pronoun", "Common noun", "Uncountable noun"], 3, "Parts of Speech", "'Honesty' is an abstract, uncountable noun.", directions=pos_dir),
        make_q(PID, 118, "Parts of Speech", "There is many a slip «between» the cup and the lip.",
               ["Preposition", "Adverb", "Connector", "Conjunction"], 0, "Parts of Speech", "'Between' is a preposition taking 'the cup and the lip'.", directions=pos_dir),
        make_q(PID, 119, "Parts of Speech", "Ravi and Megha reached first, «but» Guha and Saavi finished third.",
               ["Interjection", "Conjunction", "Connector", "Pronoun"], 1, "Parts of Speech", "'But' is a coordinating conjunction.", directions=pos_dir),
        make_q(PID, 120, "Parts of Speech", "He is the «most» sought after teacher in the school.",
               ["Determiner", "Adverb", "Adjective", "Interjection"], 1, "Parts of Speech", "'Most' modifies the compound adjective 'sought after' — adverb of degree.", directions=pos_dir),
    ]

    write_paper(
        PID,
        "CDS (II) 2022 — English (120 Questions)",
        "CDS (II) 2022 English paper (RC, Synonyms, Completion, Ordering, Cloze, Preps, Usage, Paired Words, Errors, POS)",
        "10–12",
        [
            ("Reading Comprehension", rc),
            ("Synonyms", syns),
            ("Completion of Sentences", comp),
            ("Ordering of Words", oow),
            ("Cloze Composition", cloze),
            ("Prepositions and Determiners", preps),
            ("Ordering of Sentences", oos),
            ("Word Meaning", wm),
            ("Fill in the Blanks", fib),
            ("Usage of Paired Words", pw),
            ("Spotting Errors", errors),
            ("Parts of Speech", pos),
        ],
    )


if __name__ == "__main__":
    build()
