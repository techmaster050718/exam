"""Paper 1 (Pages 1-3): CDS English Paper Set 1 — 120 Questions."""

from common import make_q, write_paper

PID = "latest-cds-english-set-01"

def build():
    # 1. Parts of Speech (Q1-10)
    pos_dir = "Identify the part of speech of the word shown in «guillemets» (underlined in the PDF)."
    pos = [
        make_q(PID, 1, "Parts of Speech", "The artist «pranced» around the stage singing enthusiastically.",
               ["Noun", "Adjective", "Adverb", "Verb"], 3, "Parts of Speech",
               "'Pranced' is an action verb describing how the artist moved.", directions=pos_dir),
        make_q(PID, 2, "Parts of Speech", "Put the fork and knife «in» the cutlery box.",
               ["Preposition", "Verb", "Conjunction", "Determiner"], 0, "Parts of Speech",
               "'In' shows the spatial relationship between 'fork and knife' and 'the cutlery box'.", directions=pos_dir),
        make_q(PID, 3, "Parts of Speech", "She came «slowly» up to the main door.",
               ["Adjective", "Adverb", "Verb", "Pronoun"], 1, "Parts of Speech",
               "'Slowly' modifies the verb 'came', making it an adverb of manner.", directions=pos_dir),
        make_q(PID, 4, "Parts of Speech", "«Oh no!» I am getting late for the function.",
               ["Preposition", "Article", "Noun", "Interjection"], 3, "Parts of Speech",
               "'Oh no!' expresses sudden alarm/regret — an interjection.", directions=pos_dir),
        make_q(PID, 5, "Parts of Speech", "«They» are all going to attend the function.",
               ["Noun", "Adverb", "Pronoun", "Conjunction"], 2, "Parts of Speech",
               "'They' is a third-person plural personal pronoun.", directions=pos_dir),
        make_q(PID, 6, "Parts of Speech", "The sun shone through the dull «grey» clouds.",
               ["Noun", "Adverb", "Verb", "Adjective"], 3, "Parts of Speech",
               "'Grey' describes the noun 'clouds', so it is an adjective.", directions=pos_dir),
        make_q(PID, 7, "Parts of Speech", "The Principal is presiding «over» the meeting.",
               ["Verb", "Noun", "Adjective", "Preposition"], 3, "Parts of Speech",
               "'Over' functions as a preposition in the phrasal construction 'presiding over the meeting'.", directions=pos_dir),
        make_q(PID, 8, "Parts of Speech", "Cash machines «permit» people to withdraw money at any time.",
               ["Verb", "Noun", "Pronoun", "Adverb"], 0, "Parts of Speech",
               "'Permit' expresses the action performed by cash machines — a verb.", directions=pos_dir),
        make_q(PID, 9, "Parts of Speech", "The «novel» is loosely based on his childhood in England.",
               ["Verb", "Adverb", "Noun", "Adjective"], 2, "Parts of Speech",
               "Preceded by 'The', 'novel' refers to a literary work — a noun.", directions=pos_dir),
        make_q(PID, 10, "Parts of Speech", "Since children have so much homework to do their «playtime» is very limited.",
               ["Verb", "Adjective", "Pronoun", "Noun"], 3, "Parts of Speech",
               "Preceded by the possessive determiner 'their', 'playtime' is a noun.", directions=pos_dir),
    ]

    # 2. Fill in the Blanks (Q11-20)
    fib_dir = "Fill in the blank with the most appropriate word."
    fib = [
        make_q(PID, 11, "Fill in the Blanks",
               "Another version of the play based on the text was re-enacted successfully after the prosecution and eventual _____ of enacting the play in public theatre by the Government.",
               ["prescription", "proscription", "proscribing", "screening"], 1, "Fill in the Blanks",
               "'Proscription' means official prohibition/banning (noun required after 'eventual'). Note PDF option (c) had a stray leading hyphen '-proscribing'.",
               directions=fib_dir),
        make_q(PID, 12, "Fill in the Blanks", "Ravi remembers the year when there was a _____ flood.",
               ["ravage", "devastating", "salubrious", "ameliorative"], 1, "Fill in the Blanks",
               "'Devastating' (adjective) appropriately describes a destructive flood.", directions=fib_dir),
        make_q(PID, 13, "Fill in the Blanks", "Davis is not sure whether he should _____ the forest guest house after dark.",
               ["stay", "leave", "left", "leaves"], 1, "Fill in the Blanks",
               "Modal 'should' takes bare infinitive; transitively 'leave the forest guest house' is grammatical (unlike 'stay', which needs 'at/in').", directions=fib_dir),
        make_q(PID, 14, "Fill in the Blanks", "They _____ as responsible people do during the difficult situation.",
               ["behaves", "behaved", "behaving", "belief"], 1, "Fill in the Blanks",
               "Plural subject 'They' takes the past-tense verb 'behaved' (not 'behaves').", directions=fib_dir),
        make_q(PID, 15, "Fill in the Blanks", "Criminal law has taken long _____ in facilitating access to justice for women by making various provisions.",
               ["stand", "strides", "aside", "walk"], 1, "Fill in the Blanks",
               "Idiom: 'take long strides' means make significant progress.", directions=fib_dir),
        make_q(PID, 16, "Fill in the Blanks", "Many laws have been made to deal with the problems of _____ against women.",
               ["offences", "terror", "criminals", "difficulties"], 0, "Fill in the Blanks",
               "Legal collocation: 'offences against women'.", directions=fib_dir),
        make_q(PID, 17, "Fill in the Blanks", "A person purchasing goods and services for commercial purposes will also not come under the _____ of this act.",
               ["review", "view", "limits", "purview"], 3, "Fill in the Blanks",
               "'Under the purview of' means within the scope/authority of a law or act.", directions=fib_dir),
        make_q(PID, 18, "Fill in the Blanks", "The emergence of a sovereign Indian nation was _____ on the notion of equality.",
               ["promised", "looked", "premised", "depend"], 2, "Fill in the Blanks",
               "'Premised on' means based upon a foundational idea or assumption.", directions=fib_dir),
        make_q(PID, 19, "Fill in the Blanks", "In Manipur, the most important piece of literary work that continues to _____ a sense of patriotism is 'Khongjom Parva'.",
               ["instil", "install", "installs", "installed"], 0, "Fill in the Blanks",
               "'Instil' (bare infinitive after 'to') means to gradually establish an idea or feeling.", directions=fib_dir),
        make_q(PID, 20, "Fill in the Blanks", "Women's autobiographies in the post-Independence period can be seen as _____ of their literary interest.",
               ["subsistence", "insistence", "evidence", "dependence"], 2, "Fill in the Blanks",
               "'Evidence of' fits the meaning of proof/indication of their literary interest.", directions=fib_dir),
    ]

    # 3. Ordering of Words in a Sentence (Q21-30)
    oow_dir = "Rearrange the parts P, Q, R, S to form a meaningful sentence."
    oow = [
        make_q(PID, 21, "Ordering of Words",
               "P: was gradually engulfing the society with its concomitant / Q: one could not overlook the diminishing religiosity which / R: while plays with mythological content continued to be in vogue / S: implication for the stage from the third decade of the twentieth century",
               ["PQRS", "RQPS", "QPSR", "QRPS"], 1, "Sentence Rearrangement",
               "R (while plays... continued in vogue) → Q (one could not overlook the diminishing religiosity which) → P (was gradually engulfing... concomitant) → S (implication for the stage...).", directions=oow_dir),
        make_q(PID, 22, "Ordering of Words",
               "P: defends private property, emphasizes the virtues of competition / Q: but also as an ideology in its own right, specifically one that / R: and suggests that general prosperity will result from the pursuit of self-interest / S: capitalism, for instance, is sometimes treated not merely as an economic system",
               ["PQRS", "SRQP", "SQPR", "QRSP"], 2, "Sentence Rearrangement",
               "S (not merely as an economic system) → Q (but also as an ideology... one that) → P (defends private property...) → R (and suggests that...).", directions=oow_dir),
        make_q(PID, 23, "Ordering of Words",
               "P: the equality provisions in the Constitution / Q: nor are they confined to individuals as bearers of rights / R: are not merely anti-discriminatory, based on the assumption of neutrality / S: of the state towards all citizens",
               ["PRSQ", "SQRP", "PRQS", "RQSP"], 0, "Sentence Rearrangement",
               "P → R (assumption of neutrality) → S (of the state towards all citizens) → Q (nor are they confined...).", directions=oow_dir),
        make_q(PID, 24, "Ordering of Words",
               "P: learning-teaching process continued seamlessly / Q: but it took it in its stride, pulling through enough / R: innovations to ensure that the / S: the pandemic year was a challenge for the university",
               ["PQRS", "QPRS", "SQRP", "SPQR"], 2, "Sentence Rearrangement",
               "S → Q (pulling through enough) → R (innovations to ensure that the) → P (learning-teaching process continued seamlessly).", directions=oow_dir),
        make_q(PID, 25, "Ordering of Words",
               "P: proscribed at the slightest hint of any seditious intent / Q: the Dramatic Performances Act effectively marked the end of direct / R: political activism what little had been demonstrated / S: in the Bengali public theatre although some plays continued to be",
               ["SPRQ", "SRQP", "QSPR", "QRSP"], 3, "Sentence Rearrangement",
               "Q (marked the end of direct) → R (political activism what little had been demonstrated) → S (in the Bengali public theatre although some plays continued to be) → P (proscribed at the slightest hint...).", directions=oow_dir),
        make_q(PID, 26, "Ordering of Words",
               "P: moderation and compromise may mean that multiparty / Q: a final problem is that the tendency towards / R: are unable to offer clear ideological alternatives / S: systems are so dominated by the political centre that they",
               ["PQRS", "QPSR", "SPQR", "SQRP"], 1, "Sentence Rearrangement",
               "Q (tendency towards) → P (moderation and compromise... multiparty) → S (systems are so dominated... that they) → R (are unable to offer...).", directions=oow_dir),
        make_q(PID, 27, "Ordering of Words",
               "P: even after an offence has been committed / Q: provisions for women still is dependent on the observations / R: of the rules of procedure and evidence by the implementing agencies / S: the criminal justice administration with all its favourable",
               ["PSQR", "PQSR", "PRSQ", "SQRP"], 0, "Sentence Rearrangement",
               "P → S (with all its favourable) → Q (provisions for women... observations) → R (of the rules of procedure...).", directions=oow_dir),
        make_q(PID, 28, "Ordering of Words",
               "P: similar contents to earn more revenues / Q: the theatre management appreciated / R: the popularity of such themes / S: and emphasised staging plays with",
               ["QRSP", "QRPS", "PQRS", "PSQR"], 0, "Sentence Rearrangement",
               "Q → R → S (staging plays with) → P (similar contents to earn more revenues).", directions=oow_dir),
        make_q(PID, 29, "Ordering of Words",
               "P: the supreme court in its majesty / Q: Article 21 which deals with the right to life / R: and magnanimity has expounded / S: profoundly the semantic sweep of",
               ["PSRQ", "SPQR", "SQRP", "PRSQ"], 3, "Sentence Rearrangement",
               "P (in its majesty) → R (and magnanimity has expounded) → S (profoundly the semantic sweep of) → Q (Article 21...).", directions=oow_dir),
        make_q(PID, 30, "Ordering of Words",
               "P: of unpopular policies or a discredited leader or government / Q: one of these is that in focussing on the legitimacy of a political / R: in which political authority is challenged as a result / S: regime or system of rule tells us little about the circumstances",
               ["PQRS", "SPQR", "QRPS", "QSRP"], 3, "Sentence Rearrangement",
               "Q (legitimacy of a political) → S (regime or system... circumstances) → R (in which political authority is challenged as a result) → P (of unpopular policies...).", directions=oow_dir),
    ]

    # 4. Idioms and Phrases (Q31-40)
    idiom_dir = "Choose the option that best expresses the meaning of the idiom/phrase in «guillemets»."
    idioms = [
        make_q(PID, 31, "Idioms and Phrases", "I always preferred to study Physics and Mathematics, now choosing Economics and Literature for further studies is «another kettle of fish».",
               ["Completely different matter", "Slightly different matter", "Completely difficult matter", "Doing things in a hurry"], 0, "Idioms & Phrases",
               "'Another kettle of fish' means a completely different person, thing, or matter.", directions=idiom_dir),
        make_q(PID, 32, "Idioms and Phrases", "He criticised the participants for «sitting on the fence» and not contributing in finalising the report.",
               ["Not following the rules", "Taking sides", "Not taking a decision", "Showing no respect to the Chair"], 2, "Idioms & Phrases",
               "'Sit on the fence' means to remain undecided or avoid taking a side.", directions=idiom_dir),
        make_q(PID, 33, "Idioms and Phrases", "He «strained every nerve» to understand the discourse on Philosophy.",
               ["Tried hard", "Criticized", "Tried half heartedly", "Raised questions"], 0, "Idioms & Phrases",
               "'Strain every nerve' means to make the utmost possible effort.", directions=idiom_dir),
        make_q(PID, 34, "Idioms and Phrases", "When it comes to using technology, she is completely «at sea».",
               ["Relaxed", "Confused", "Comfortable", "Prepared"], 1, "Idioms & Phrases",
               "'At sea' means completely confused or perplexed.", directions=idiom_dir),
        make_q(PID, 35, "Idioms and Phrases", "He is not a great scholar but he has the «gift of the gab».",
               ["Ability to write creatively", "Ability to read fluently", "Ability to convince", "Ability to speak confidently"], 3, "Idioms & Phrases",
               "'Gift of the gab' means the ability to speak fluently and confidently/eloquently.", directions=idiom_dir),
        make_q(PID, 36, "Idioms and Phrases", "This car belonged to Ravi, but recently it «changed hands».",
               ["Change of ownership", "Change of driver", "Change of mechanic", "Change of machinery"], 0, "Idioms & Phrases",
               "'Change hands' means to pass into someone else's ownership.", directions=idiom_dir),
        make_q(PID, 37, "Idioms and Phrases", "He turned down the new assignment; he felt that he already had too many «irons in the fire».",
               ["Having involvement in illegal activities", "Having problems in completing tasks", "Having financial hurdles", "Having multiple tasks to complete"], 3, "Idioms & Phrases",
               "'Have too many irons in the fire' means to be engaged in too many projects or tasks simultaneously.", directions=idiom_dir),
        make_q(PID, 38, "Idioms and Phrases", "Something should be done to stop the «brain drain» of Indian scientists to other countries.",
               ["Movement of professionals to another country for higher studies", "Movement of professionals to another country for better prospect", "Movement of professionals to another country for security", "Movement of professionals to another country for excursion"], 1, "Idioms & Phrases",
               "'Brain drain' refers to the emigration of highly trained professionals to another country for better pay or prospects.", directions=idiom_dir),
        make_q(PID, 39, "Idioms and Phrases", "I just need to take rest and then I'll be «as right as rain».",
               ["To be in good mental and physical state", "To be physically active", "To be able to recall the past events", "To be able to work for long-hours"], 0, "Idioms & Phrases",
               "'As right as rain' means feeling completely well and in good health.", directions=idiom_dir),
        make_q(PID, 40, "Idioms and Phrases", "It is «all Greek to me».",
               ["Something which I don't believe", "Something which I don't accept", "Something which I don't recognize", "Something which I don't understand"], 3, "Idioms & Phrases",
               "'All Greek to me' means completely unintelligible/incomprehensible.", directions=idiom_dir),
    ]

    # 5. Spotting Errors (Q41-50)
    err_dir = "Identify the part (a), (b), or (c) containing an error; select (d) if there is No error."
    errors = [
        make_q(PID, 41, "Spotting Errors", "You should (a) / read the newspaper regularly (b) / to be update with current affairs. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting",
               "It should be 'to be updated' (past participle after 'to be').", directions=err_dir),
        make_q(PID, 42, "Spotting Errors", "Our grandparents (a) / will be visited (b) / by us this weekend. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting",
               "Grammatically correct passive voice sentence.", directions=err_dir),
        make_q(PID, 43, "Spotting Errors", "However, the task is from done, (a) / particularly in ensuring equity in (b) / the distribution of quality education. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 0, "Error Spotting",
               "Missing word: 'far from done' (not 'from done').", directions=err_dir),
        make_q(PID, 44, "Spotting Errors", "Looking ahead, the university (a) / is expunging revenue generation (b) / opportunities to add more facilities for students and staff. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting",
               "Wrong word: 'expunging' means erasing/removing; the context calls for 'exploring' or 'expanding'.", directions=err_dir),
        make_q(PID, 45, "Spotting Errors", "If you are interested in (a) / applying for the job, your application (b) / must received by Friday. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting",
               "Passive voice requires 'be': 'must be received by Friday'.", directions=err_dir),
        make_q(PID, 46, "Spotting Errors", "Perhaps the biggest threat today (a) / is the impact of climate change on food (b) / systems and livelihoods of poor farmers. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 3, "Error Spotting",
               "No grammatical error in the sentence.", directions=err_dir),
        make_q(PID, 47, "Spotting Errors", "In such a volatile global environment, (a) / it is heartening that India (b) / demonstrated admirable resilence and achieved robust recovery. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 2, "Error Spotting",
               "Spelling error in part (c): 'resilence' should be 'resilience'.", directions=err_dir),
        make_q(PID, 48, "Spotting Errors", "Write an email to your friend (a) / expressing you regret for not being able (b) / to attend his birthday party. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 1, "Error Spotting",
               "Possessive determiner required: 'expressing your regret' (not 'you regret').", directions=err_dir),
        make_q(PID, 49, "Spotting Errors", "Migrating elephant herds appear like (a) / West Bengal so much that they spend more (b) / time here than in the neighbouring states from where they cross over. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 0, "Error Spotting",
               "Missing infinitive marker 'to': 'appear to like West Bengal'.", directions=err_dir),
        make_q(PID, 50, "Spotting Errors", "Trucked neatly under the pile of clothes (a) / in the cupboard are the letters written (b) / by my mother to my father thirty years ago. (c) / No error (d)",
               ["(a)", "(b)", "(c)", "(d) No error"], 0, "Error Spotting",
               "Wrong word: 'Trucked' should be 'Tucked' ('tucked neatly under the pile of clothes').", directions=err_dir),
    ]

    # 6. Synonyms (Q51-60)
    syn_dir = "Select the option nearest in meaning to the word shown in «guillemets»."
    synonyms = [
        make_q(PID, 51, "Synonyms", "His views on the matter are «utopian».",
               ["realistic", "ideal", "practicable", "materialistic"], 1, "Synonyms",
               "'Utopian' means impossibly ideal or visionary.", directions=syn_dir),
        make_q(PID, 52, "Synonyms", "The shortage of funds will render «nugatory» the implementation of reform policies.",
               ["explicit", "implicit", "ineffectual", "composite"], 2, "Synonyms",
               "'Nugatory' means of no value/force, useless, or ineffectual.", directions=syn_dir),
        make_q(PID, 53, "Synonyms", "He first «convulsed» and then collapsed on the floor.",
               ["shivered", "crouched", "shouted", "cried"], 0, "Synonyms",
               "'Convulsed' means shook violently/spasmodically; among the choices, 'shivered' is closest.", directions=syn_dir),
        make_q(PID, 54, "Synonyms", "We must not become «complacent» about the progress of the technology.",
               ["discontented", "contented", "ignorant", "unsure"], 1, "Synonyms",
               "'Complacent' means smugly self-satisfied / contented without concern for improvement.", directions=syn_dir),
        make_q(PID, 55, "Synonyms", "The employees rejected the «derisory» pay offer.",
               ["partial", "full", "derogatory", "inadequate"], 3, "Synonyms",
               "'Derisory' means ridiculously small or inadequate.", directions=syn_dir),
        make_q(PID, 56, "Synonyms", "They successfully «defused» the situation.",
               ["mitigated", "mediated", "activated", "narrated"], 0, "Synonyms",
               "'Defuse' means to reduce tension or danger; closest to 'mitigated'.", directions=syn_dir),
        make_q(PID, 57, "Synonyms", "The business «floundered» during the pandemic.",
               ["faced many problems", "glided through", "floated through", "succeeded"], 0, "Synonyms",
               "'Flounder' means to struggle clumsily or face serious difficulty.", directions=syn_dir),
        make_q(PID, 58, "Synonyms", "His speeches were models of «brevity».",
               ["lengthiness", "concision", "permanence", "exemplary"], 1, "Synonyms",
               "'Brevity' means concise and exact use of words ('concision').", directions=syn_dir),
        make_q(PID, 59, "Synonyms", "He was too «obtuse» to understand the merits of the case.",
               ["sensitive", "careful", "quick witted", "dull"], 3, "Synonyms",
               "'Obtuse' means annoyingly slow to understand, or dull.", directions=syn_dir),
        make_q(PID, 60, "Synonyms", "No one knew what «transpired» during the meeting.",
               ["emerged", "exchanged", "was spoken", "merged"], 0, "Synonyms",
               "'Transpire' means to come to be known/emerge, or occur/happen.", directions=syn_dir),
    ]

    # 7. Ordering of Sentences (Q61-70)
    oos_dir = "Arrange P, Q, R, S in the proper sequence between fixed sentences S1 and S6."
    oos = [
        make_q(PID, 61, "Ordering of Sentences",
               "S1: Mutations are random changes to the base sequence of genes.\n"
               "P: This is why mutations in them can result in uncontrolled cell division and therefore tumour formation.\n"
               "Q: The few genes that can become cancer-causing after mutating are known as oncogenes.\n"
               "R: Most genes do not cause cancer if they mutate.\n"
               "S: In a normal cell oncogenes are involved in the control of cell cycle and cell division.\n"
               "S6: Several mutations must occur in the same cell for it to become a tumour cell.",
               ["RQSP", "QRSP", "QSRP", "RPQS"], 0, "Para Jumbles",
               "R (most genes don't cause cancer) → Q (the few that do are oncogenes) → S (in a normal cell oncogenes control cell division) → P (this is why mutations in them...).", directions=oos_dir),
        make_q(PID, 62, "Ordering of Sentences",
               "S1: For most people, writing is an everyday occurrence.\n"
               "P: A word processing software provides a general set of tools for entering, editing and formatting text.\n"
               "Q: Many application programs have been developed to make writing easier and smooth operation.\n"
               "R: One such most popular program is Word Processor.\n"
               "S: When computers have affected our life styles and work patterns, this activity is also not left out.\n"
               "S6: Nearly all the document types that we use in our daily lives can be created in a word processor.",
               ["SRQP", "SPQR", "SQRP", "SPRQ"], 2, "Para Jumbles",
               "S (this activity is also not left out) → Q (many application programs...) → R (one such... Word Processor) → P (word processing software provides...).", directions=oos_dir),
        make_q(PID, 63, "Ordering of Sentences",
               "S1: Social networking is the grouping of individuals into specific groups, like small rural communities or a neighbourhood subdivision etc.\n"
               "P: Although social networking is possible in person, especially in universities, high schools or in the workplace, it is most popular online.\n"
               "Q: When it comes to online social networking, websites are commonly used.\n"
               "R: These websites are known as social sites.\n"
               "S: Social networking websites function like an online community of Internet users.\n"
               "S6: Depending on the social networking website, many of these online community members share a common interest such as hobbies, religion, or politics.",
               ["PQRS", "PRQS", "PRSQ", "SPQR"], 0, "Para Jumbles",
               "P (most popular online) → Q (websites are commonly used) → R (these websites are known as social sites) → S (function like an online community → links to S6).", directions=oos_dir),
        make_q(PID, 64, "Ordering of Sentences",
               "S1: The principles of enterprise capitalism have been extended far beyond the USA through the impact of economic globalisation.\n"
               "P: Strong downward pressure has also been exerted on public spending, and particularly welfare budgets.\n"
               "Q: Moreover the need to promote product and labour flexibility has often led to trade union activity.\n"
               "R: Globalisation has promoted marketisation in a variety of ways.\n"
               "S: Governments reduce tax levels in the hope of attracting 'inward' investment.\n"
               "S6: Such pressures have helped to shape what is sometimes called the 'new' political economy.",
               ["PQSR", "SPQR", "RPQS", "RSPQ"], 3, "Para Jumbles",
               "R (variety of ways) → S (reduce tax levels) → P (downward pressure also exerted on public spending) → Q (moreover... led to trade union activity → links to S6).", directions=oos_dir),
        make_q(PID, 65, "Ordering of Sentences",
               "S1: Traditional songs and music form the identity of the tribal culture.\n"
               "P: The tribal area of Chhattisgarh always resonated with the sound of traditional tribal songs and music.\n"
               "Q: They reflect tribals' natural spirit, unconditional love, and innate energy at every stage of their life.\n"
               "R: Initially, the tribal songs in their dialects, reverberated with the rebellion of their area, and then with the movement that was prevalent in the country.\n"
               "S: The forest areas and tribal settlements of Chhattisgarh, began the revolt against the British at the very beginning of the freedom struggle, much before the urban areas.\n"
               "S6: These tribal songs, on one hand, glorified their hero and on the other, inspired their fellow tribesman to participate in the freedom struggle.",
               ["QPSR", "QRSP", "SPRQ", "SPQR"], 0, "Para Jumbles",
               "Q (they reflect tribals' spirit) → P (tribal area of Chhattisgarh resonated) → S (began the revolt against the British) → R (initially tribal songs reverberated with rebellion → S6).", directions=oos_dir),
        make_q(PID, 66, "Ordering of Sentences",
               "S1: The social group wider than the family in the social structure of the Gond community is the clan.\n"
               "P: The members of the clan believed that they have been descended from a common ancestor.\n"
               "Q: The clan among the Gonds is a unilateral group consisted of family members of which bear the same clan-name.\n"
               "R: The clan being patrilineal – a man passes on his clan name to his children.\n"
               "S: The Gonds use the term 'Pari' to express their group.\n"
               "S6: It is only the male who automatically takes the patronymic on birth, preserves it till death and it is carried forward by his children.",
               ["RPQS", "SQPR", "SPQR", "RQSP"], 1, "Para Jumbles",
               "S (term 'Pari') → Q (unilateral group bearing same clan-name) → P (descended from a common ancestor) → R (patrilineal → links directly to S6).", directions=oos_dir),
        make_q(PID, 67, "Ordering of Sentences",
               "S1: The equatorial zone is generally an area of abundant precipitation (over 200 centimetres annually).\n"
               "P: The ascending air currents become intensified locally in the tropical storms that produce abundant precipitation in the Caribbean, the southwest Pacific Ocean, the Indian Ocean and the China Sea.\n"
               "Q: Over the land areas, most of the precipitation occurs from the thunderstorms that are very frequent and active in the equatorial regions.\n"
               "R: This high level of precipitation is due to the equatorial belt's high temperature, high humidity and highly unstable air.\n"
               "S: The trade winds from both the hemispheres converge and give rise to a general upward motion of air.\n"
               "S6: It is to be noted that a larger part of the precipitation in this region falls as heavy intermittent convective showers accompanied by thunder and lightning.",
               ["RQPS", "RSPQ", "SPQR", "PSRQ"], 1, "Para Jumbles",
               "R (due to high temp/humidity) → S (trade winds converge → upward motion) → P (ascending air currents intensify in storms) → Q (over land areas, thunderstorms → S6).", directions=oos_dir),
        make_q(PID, 68, "Ordering of Sentences",
               "S1: The period branded as the era of the Industrial Revolution was essentially a period of transformation.\n"
               "P: A definite polarisation of industrial society between two main classes – capitalists and workers – was visible.\n"
               "Q: It marked the beginning of the final phase of the broader transformation from feudalism to capitalism and capitalism made its presence felt all over the Europe.\n"
               "R: Actual production in the factories was done by the workers but the workers had very little and so for survival, they were required to continuously sell this labour power for wages.\n"
               "S: In the capitalist mode of production the factories and heavy machineries were owned and controlled by the capitalist class.\n"
               "S6: This wage was however, not enough to keep the worker properly clothed or fed and thus, the Industrial Revolution could not solve the problem of distribution.",
               ["QRSP", "PRSQ", "QSPR", "PSQR"], 2, "Para Jumbles",
               "Q (transformation from feudalism to capitalism) → S (capitalist mode of production) → P (polarisation between capitalists and workers) → R (sell labour power for wages → S6 'This wage').", directions=oos_dir),
        make_q(PID, 69, "Ordering of Sentences",
               "S1: There exists a close relationship between meteorology and climatology.\n"
               "P: In other words, it is concerned with the study of the characteristics and behaviour of the atmosphere.\n"
               "Q: The function of climatology is two-fold.\n"
               "R: Climatology, on the other hand, is concerned with the discussion of the component elements of climate as well as the factors which determine and control its distribution.\n"
               "S: Meteorology, the physics of the lower atmosphere, studies the individual phenomenon of the atmosphere.\n"
               "S6: First, the meteorological aspect of this discipline examines the process of gain and loss of heat energy by the air layer near the ground, keeping in view the fact that the basic principles apply at any place on the globe. Second, climatological aspect of the discipline examines the global pattern of thermal environment.",
               ["SPRQ", "SQPR", "RSQP", "RSPQ"], 0, "Para Jumbles",
               "S (defines meteorology) → P (in other words, it studies atmosphere) → R (climatology, on the other hand...) → Q (function of climatology is two-fold → S6 'First... Second...').", directions=oos_dir),
        make_q(PID, 70, "Ordering of Sentences",
               "S1: Europe was going through a political, social, economic, and cultural transformation in the eighteenth century.\n"
               "P: Thereafter, the European continent had been free from bloody conflicts for about three decades.\n"
               "Q: This century saw far reaching changes which were to leave behind an enduring legacy.\n"
               "R: However, the Treaty of Paris could not bring peace to Europe forever.\n"
               "S: The Treaty of Paris (1763) brought an end to the Seven Years War.\n"
               "S6: Great Britain emerged victorious in the contest for colonial supremacy in Europe and from that moment Britain concentrated more on her colonial possessions.",
               ["QRSP", "QSPR", "SPQR", "SQPR"], 1, "Para Jumbles",
               "Q (this century saw...) → S (Treaty of Paris ended Seven Years War) → P (thereafter free from conflict for 3 decades) → R (however, Treaty of Paris could not bring peace forever).", directions=oos_dir),
    ]

    # 8. Antonyms (Q71-80)
    ant_dir = "Select the option opposite in meaning to the word shown in «guillemets»."
    antonyms = [
        make_q(PID, 71, "Antonyms", "American Independence was a great blow to the «invincible» image of Great Britain.",
               ["vulnerable", "impregnable", "unbeatable", "insurmountable"], 0, "Antonyms",
               "'Invincible' = unbeatable; opposite is 'vulnerable'.", directions=ant_dir),
        make_q(PID, 72, "Antonyms", "The first step in precipitation is «condensation».",
               ["constriction", "abridgement", "recapitulation", "evaporation"], 3, "Antonyms",
               "'Condensation' (gas → liquid) is opposite to 'evaporation' (liquid → gas).", directions=ant_dir),
        make_q(PID, 73, "Antonyms", "This «ushered in» a large-scale social, economic, and political transformation.",
               ["led", "conducted", "obstructed", "directed"], 2, "Antonyms",
               "'Ushered in' = introduced/started; opposite is 'obstructed'.", directions=ant_dir),
        make_q(PID, 74, "Antonyms", "The writer «obfuscated» the real issue with small details.",
               ["mystified", "obscured", "illuminated", "muddled"], 2, "Antonyms",
               "'Obfuscated' = made unclear/confusing; opposite is 'illuminated' (clarified).", directions=ant_dir),
        make_q(PID, 75, "Antonyms", "The horror and «abomination» of the system of Sati in India was condemned thoroughly.",
               ["abhorrence", "termination", "adoration", "detestation"], 2, "Antonyms",
               "'Abomination' = intense disgust/hatred; opposite is 'adoration'.", directions=ant_dir),
        make_q(PID, 76, "Antonyms", "He was rebuked for his «infraction» of the discipline.",
               ["transgression", "observance", "breach", "acceptance"], 1, "Antonyms",
               "'Infraction' = violation of a rule; opposite is 'observance' (compliance).", directions=ant_dir),
        make_q(PID, 77, "Antonyms", "It is the general reaction of some people to «denounce» any new proposal by enthusiastic professionals.",
               ["criticise", "censure", "comment", "appreciate"], 3, "Antonyms",
               "'Denounce' = publicly condemn; opposite is 'appreciate'.", directions=ant_dir),
        make_q(PID, 78, "Antonyms", "The emperor as a centralised entity indisputably went beyond regional conflicts and «fostered» a certain mode of elite culture.",
               ["cultivated", "endorsed", "suppressed", "incubated"], 2, "Antonyms",
               "'Fostered' = encouraged/nurtured; opposite is 'suppressed'.", directions=ant_dir),
        make_q(PID, 79, "Antonyms", "For the aspiring East India Company that looked at every opportunity for expansion and «self-aggrandisement», the century had to be projected as one of instability.",
               ["humility", "exaggeration", "upliftment", "elevation"], 0, "Antonyms",
               "'Self-aggrandisement' = self-promotion/boasting to increase power; opposite is 'humility'.", directions=ant_dir),
        make_q(PID, 80, "Antonyms", "There was a combination of agrarian colonising tendencies with the «assertion» of local landlord power that was able to assimilate pioneer peasants.",
               ["insistence", "averment", "statement", "denial"], 3, "Antonyms",
               "'Assertion' = confident declaration/claim; opposite is 'denial'.", directions=ant_dir),
    ]

    # 9. Cloze Composition (Q81-90)
    cloze_p = (
        "Objectives, ideology, programmes, leadership, and organisation are important [81] of social movements. "
        "They are interdependent, [82] each other. The objectives of the movement change from [83] particular "
        "local issues to broad aims [84] social transformation. Sometimes a movement which begins with broad "
        "objectives may in the process get [85] with one or two particular issues. Ideology also [86] change. "
        "It provides direction for evolving strategies and programmes; and also keeps the participants together "
        "by developing feelings of 'we-ness'. Various strategies and programmes are evolved to [87] the people. "
        "They [88] the movement for a long period. Leadership [89] initiates or emerges in the course of the "
        "growth of the movement plays a crucial role in [90] ideology and objectives, evolving strategies and "
        "programmes and maintaining the spirit of the participant."
    )
    cloze_t = "Cloze Passage (Q81–90)"
    cloze = [
        make_q(PID, 81, "Cloze Composition", "Select the most appropriate word for blank [81]:",
               ["constituent", "components", "pieces", "ingredient"], 1, "Cloze Test",
               "Plural noun required after 'are important' — 'components'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 82, "Cloze Composition", "Select the most appropriate word for blank [82]:",
               ["opposing", "effecting", "familiarising", "influencing"], 3, "Cloze Test",
               "'Interdependent, influencing each other.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 83, "Cloze Composition", "Select the most appropriate word for blank [83]:",
               ["wide", "scanty", "narrow", "confine"], 2, "Cloze Test",
               "Contrast with 'broad aims' — 'narrow particular local issues'. (Note PDF printed 'articular' as a typo for 'particular'.)", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 84, "Cloze Composition", "Select the most appropriate word for blank [84]:",
               ["for", "by", "with", "and"], 0, "Cloze Test",
               "'Broad aims for social transformation.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 85, "Cloze Composition", "Select the most appropriate phrase for blank [85]:",
               ["turns into", "turn out", "bogged down", "bogged out"], 2, "Cloze Test",
               "'Get bogged down with' means become stuck or overly preoccupied with.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 86, "Cloze Composition", "Select the most appropriate word for blank [86]:",
               ["went", "proceeds", "precedes", "undergoes"], 3, "Cloze Test",
               "'Ideology also undergoes change.'", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 87, "Cloze Composition", "Select the most appropriate word for blank [87]:",
               ["mobilised", "mobilise", "make", "matured"], 1, "Cloze Test",
               "'To' takes bare infinitive: 'to mobilise the people'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 88, "Cloze Composition", "Select the most appropriate word for blank [88]:",
               ["threaten", "bluster", "blow", "sustain"], 3, "Cloze Test",
               "'Sustain the movement for a long period' means keep it going.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 89, "Cloze Composition", "Select the most appropriate word for blank [89]:",
               ["where", "which", "how", "more"], 1, "Cloze Test",
               "Relative pronoun 'which' refers to 'Leadership'.", passage=cloze_p, passage_title=cloze_t),
        make_q(PID, 90, "Cloze Composition", "Select the most appropriate word for blank [90]:",
               ["supersedes", "assumption", "articulating", "supposition"], 2, "Cloze Test",
               "Parallel with 'evolving... and maintaining': 'articulating ideology and objectives'.", passage=cloze_p, passage_title=cloze_t),
    ]

    # 10. Prepositions (Q91-100)
    prep_dir = "Choose the most appropriate preposition/phrase for the blank."
    preps = [
        make_q(PID, 91, "Prepositions", "He persevered _____ difficulties.",
               ["despite of", "because of", "although", "in spite of"], 3, "Prepositions",
               "'In spite of' = despite (never 'despite of').", directions=prep_dir),
        make_q(PID, 92, "Prepositions", "He walked slowly _____ his bandaged leg.",
               ["though", "because of", "although", "in spite of"], 1, "Prepositions",
               "'Because of' introduces a noun-phrase reason.", directions=prep_dir),
        make_q(PID, 93, "Prepositions", "He accepted the car _____ his claim for ₹50,000.",
               ["in spite of", "in lieu of", "despite of", "in front of"], 1, "Prepositions",
               "'In lieu of' means instead of / in place of.", directions=prep_dir),
        make_q(PID, 94, "Prepositions", "I'll phone you sometime _____ the afternoon.",
               ["on", "at", "in", "into"], 2, "Prepositions",
               "Correct time preposition: 'in the afternoon'.", directions=prep_dir),
        make_q(PID, 95, "Prepositions", "He raised several questions _____ the future of the organisation.",
               ["concern to", "concerned for", "concerning", "concerned with"], 2, "Prepositions",
               "'Concerning' functions as a preposition meaning 'regarding/about'.", directions=prep_dir),
        make_q(PID, 96, "Prepositions", "He is the gentleman whose name is written _____ the board.",
               ["that", "with", "in", "on"], 3, "Prepositions",
               "Names are written 'on' a board.", directions=prep_dir),
        make_q(PID, 97, "Prepositions", "_____ his negligence the company suffered a heavy loss.",
               ["In accordance with", "Instead of", "On account of", "In front of"], 2, "Prepositions",
               "'On account of' means because of / due to.", directions=prep_dir),
        make_q(PID, 98, "Prepositions", "_____ the resistance offered by the culprit, he was arrested by the police.",
               ["Regarding", "Respecting", "Notwithstanding", "Considering"], 2, "Prepositions",
               "'Notwithstanding' means in spite of / despite.", directions=prep_dir),
        make_q(PID, 99, "Prepositions", "_____ his illness, he could not finish the work on time.",
               ["Subsequent for", "As a consequence of", "In consequence to", "On account"], 1, "Prepositions",
               "'As a consequence of' is the only idiomatically correct causal phrase ('On account' lacks 'of').", directions=prep_dir),
        make_q(PID, 100, "Prepositions", "_____ rope ladders they scaled the wall.",
               ["By means of", "Throughout the", "For the sake of", "By way"], 0, "Prepositions",
               "'By means of' means using / with the help of.", directions=prep_dir),
    ]

    # 11. Completion of Sentence (Q101-110)
    comp_dir = "Choose the correct option to complete each sentence."
    comp = [
        make_q(PID, 101, "Completion of Sentence", "He is diligent; therefore _____.",
               ["he will not succeed", "he can't succeed", "he will succeed", "he succeed"], 2, "Sentence Completion",
               "Diligence logically leads to success; singular subject takes 'will succeed'.", directions=comp_dir),
        make_q(PID, 102, "Completion of Sentence", "A bomb went off in the city centre, but fortunately _____.",
               ["only few hurt", "somebody was hurt", "nobody was hurt", "everybody was hurt"], 2, "Sentence Completion",
               "'Fortunately' indicates the positive outcome: nobody was hurt.", directions=comp_dir),
        make_q(PID, 103, "Completion of Sentence", "Each of the scholars _____.",
               ["have done well", "has done well", "shall done well", "will done well"], 1, "Sentence Completion",
               "'Each of' always takes a singular verb: 'has done well'.", directions=comp_dir),
        make_q(PID, 104, "Completion of Sentence", "He asked whether either of the brothers _____.",
               ["were at home", "are at home", "was at home", "have come home"], 2, "Sentence Completion",
               "'Either of' takes a singular verb, and past reporting verb 'asked' takes 'was at home'.", directions=comp_dir),
        make_q(PID, 105, "Completion of Sentence", "One cannot be too careful of _____.",
               ["his good name", "their good name", "whether good name", "one's good name"], 3, "Sentence Completion",
               "Indefinite pronoun 'One' must be matched consistently with 'one's'.", directions=comp_dir),
        make_q(PID, 106, "Completion of Sentence", "The applicant is the native of this country, so he has the right _____.",
               ["to have vote", "to vote", "of vote", "at vote"], 1, "Sentence Completion",
               "Correct idiom: 'the right to vote'.", directions=comp_dir),
        make_q(PID, 107, "Completion of Sentence", "No sooner had he returned _____.",
               ["than he was off again", "but he was off again", "therefore went away", "thence went away"], 0, "Sentence Completion",
               "'No sooner' always pairs with 'than'.", directions=comp_dir),
        make_q(PID, 108, "Completion of Sentence", "Fortunately the news _____.",
               ["wasn't as bad as we expected", "weren't as bad as we expected", "couldn't as bad as we expected", "happened with as bad as we expected"], 0, "Sentence Completion",
               "'News' is an uncountable singular noun, so it takes 'wasn't'.", directions=comp_dir),
        make_q(PID, 109, "Completion of Sentence", "When I was on holiday, _____.",
               ["my whole luggage were stolen", "my part luggage was stolen", "all my luggage was stolen", "my some luggage was stolen"], 2, "Sentence Completion",
               "'Luggage' is uncountable and singular: 'all my luggage was stolen'.", directions=comp_dir),
        make_q(PID, 110, "Completion of Sentence", "I got up very early, _____.",
               ["but Jack got up much before", "but Jack got up even before", "but Jack got up earlier to me", "but Jack got up even earlier"], 3, "Sentence Completion",
               "Comparative adverb 'even earlier' properly contrasts with 'very early'.", directions=comp_dir),
    ]

    # 12. Comprehension (Q111-120)
    rc1_p = (
        "What is truth ? said jesting Pilate, and would not stay for an answer. Certainly there be, that delight in "
        "giddiness, and count it a bondage to fix a belief; affecting free-will in thinking, as well as in acting. And "
        "though the sects of philosophers of that kind be gone, yet there remain certain discoursing wits, which are of "
        "the same veins, though there be not so much blood in them, as was in those of the ancients. But it is not only "
        "the difficulty and labour, which men take in finding out of truth, nor again, that when it is found, it imposeth "
        "upon man's thoughts, that doth bring lies in favour; but a natural though corrupt love of the lie itself. One "
        "of the later school of the Grecians, examineth matter, and is at a stand to think what should be in it, that "
        "men should love lies; where neither they make for pleasure as with poets, nor for advantage, as with the "
        "merchants; but for the lie's sake. But I cannot tell; this same truth, is a naked, and open day-light, that doth "
        "not show the masks, and mummeries, and triumphs, of the world, half so stately and daintily as candle-lights. "
        "Truth may perhaps come to the price of a pearl, that showeth best by day; but it will not rise to the price of "
        "a diamond, or carbuncle, that showeth best in varied lights. A mixture of a lie doth ever add pleasure. Doth "
        "any man doubt, that if there were taken out of men's minds, vain opinions, flattering hopes, false valuations, "
        "imaginations as one would, and the like, but it would leave the minds, of a number of men, poor shrunken things, "
        "full of melancholy and indisposition, and unpleasing to themselves ?"
    )
    rc2_p = (
        "The 'law' is an enterprise that seeks to rule us all from cradle to the grave, whether as constitution "
        "confronting custom, or as custom confronting constitution, and often indeed as the diverse combinatory prowess "
        "of both. The very notion of enterprise suggests risk-taking i.e., risk as a site for both opportunity as well "
        "as failure for regulation or felicitation of approved social conduct. At the same time, this coupling of the "
        "constitutional and custom is at the outset designed to pluralise the notion of legal literacy, a message yet to "
        "be fully constructed and conveyed co-equally to those who govern us and those who would resist domination. As "
        "citizens, we are supposed to know the law made by the state, whether we intend to obey it or break it. As "
        "members of cultural and religious communities, we also need to know the norms that define our membership of "
        "these collectives. Often, our identity and obligations as members of a political society and of diverse "
        "memberships within cultural and religious communities constitute spheres of peaceful coexistence. Often, too "
        "these collide. To decide what obligations ought to have precedence, each one of us in collision situations has "
        "to know a great deal about the law of the state and that constituting community and identity other than the "
        "political. Literacy in state law is important but never enough for an understanding of multiple sources of "
        "obligations that constantly press upon us. This invites engagement with many difficult questions including what "
        "we may want to mean by literacy, law, domination, and resistance. Further, the question always is : how far do "
        "resources of legal literacy endow us with resources of justice for all and care of self and care for others ?"
    )
    rc = [
        make_q(PID, 111, "Reading Comprehension", "What is the writer's idea of 'truth' in the paragraph?",
               ["Truth and divinity go hand-in-hand", "Truth can be told and avoided conveniently", "Truth is a compulsion sometimes", "Truth may be a choice of ancient Grecians"], 2, "Reading Comprehension",
               "Bacon notes that finding truth takes labour and 'when it is found, it imposeth upon man's thoughts' — acting as a compulsion/constraint (and fixing a belief is counted a bondage).",
               passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 112, "Reading Comprehension", "Why do men love lies?",
               ["For advantage", "For the love of lying", "For the sake of lies", "A lie is imaginative"], 2, "Reading Comprehension",
               "The passage explicitly says: 'neither they make for pleasure as with poets, nor for advantage, as with the merchants; but for the lie's sake.'",
               passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 113, "Reading Comprehension", "Which metaphor is used in the passage to compare the value of truth and lies?",
               ["Pearls versus diamonds", "Beauty versus plain unadorned truth", "Ease versus difficulty", "Deception versus sincerity"], 0, "Reading Comprehension",
               "The passage compares truth to a 'pearl, that showeth best by day' versus 'a diamond, or carbuncle, that showeth best in varied lights'.",
               passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 114, "Reading Comprehension", "What literary device does the author use when he says, \"truth is naked\"?",
               ["symbolism", "personification", "allegory", "paradox"], 1, "Reading Comprehension",
               "Giving truth the human quality of being 'naked' is personification (also used metaphorically).",
               passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 115, "Reading Comprehension", "What would happen if truths were not mixed with lies?",
               ["There would not be any pleasure in the pursuit of truth", "Truth would be clear and undiluted", "Lies would no longer be necessary", "The beauty of truth would shine forth"], 0, "Reading Comprehension",
               "The passage states 'A mixture of a lie doth ever add pleasure' and removing illusions leaves minds 'poor shrunken things, full of melancholy'.",
               passage=rc1_p, passage_title="Passage I (Q111–115)"),
        make_q(PID, 116, "Reading Comprehension", "According to the author, legal literacy",
               ["needs to be interpreted and understood in consonance with elements of social custom and justice",
                "needs to be interpreted and understood in consonance with elements of economic and psychological factors and law",
                "needs to be interpreted and understood in consonance with terms of unjust existence of human being and justice",
                "needs to be interpreted and understood in consonance with elements of environmental conservation and law"], 0, "Reading Comprehension",
               "The passage stresses coupling constitutional/state law with custom and asking how legal literacy yields justice for all.",
               passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 117, "Reading Comprehension", "As a citizen one is supposed to",
               ["make a balance between the legal aspects and cultural existence",
                "give a priority to our cultural existence.",
                "give a priority to constitutional provisions.",
                "know that knowledge about constitutional regulation is an impediment to cultural existence."], 0, "Reading Comprehension",
               "The author says citizens must know both state law and community norms and decide precedence when they collide.",
               passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 118, "Reading Comprehension", "The above passage deals in",
               ["Law and Justice", "Legal Literacy", "Literacy and Education", "Constitutional Law"], 1, "Reading Comprehension",
               "The central theme throughout is pluralising and understanding 'legal literacy'.",
               passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 119, "Reading Comprehension", "According to the writer 'diverse combinatory prowess' means",
               ["A process of evolving a legal and constitutional system of cohesive elements.",
                "A provision of evolving a law of customary practices by avoiding constitutional provisions",
                "A provision of evolving constitutional laws by neglecting customary practices",
                "A process of combining contrasting elements into a competent legal mechanism"], 3, "Reading Comprehension",
               "It refers to combining contrasting forces (constitution and custom) into an effective legal framework.",
               passage=rc2_p, passage_title="Passage II (Q116–120)"),
        make_q(PID, 120, "Reading Comprehension", "Which among the following is closest in meaning to the word 'resistance'?",
               ["conforming", "promotion", "defiance", "liberating"], 2, "Reading Comprehension",
               "'Resistance' means opposition/refusal to comply — closest to 'defiance'.",
               passage=rc2_p, passage_title="Passage II (Q116–120)"),
    ]

    write_paper(
        PID,
        "CDS English Paper Set 1 — 120 Questions",
        "Full 120-question CDS English paper (Parts of Speech, Fillers, Ordering, Idioms, Errors, Vocab, Cloze, RC)",
        "1–3",
        [
            ("Parts of Speech", pos),
            ("Fill in the Blanks", fib),
            ("Ordering of Words", oow),
            ("Idioms and Phrases", idioms),
            ("Spotting Errors", errors),
            ("Synonyms", synonyms),
            ("Ordering of Sentences", oos),
            ("Antonyms", antonyms),
            ("Cloze Composition", cloze),
            ("Prepositions", preps),
            ("Completion of Sentence", comp),
            ("Reading Comprehension", rc),
        ],
    )


if __name__ == "__main__":
    build()
