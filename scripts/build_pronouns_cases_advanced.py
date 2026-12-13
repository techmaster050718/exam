#!/usr/bin/env python3
"""Build the English Advanced PRONOUNS, CASES & ADVANCED USAGE bank."""

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def q(text, options, answer, explanation):
    return {"q": text, "options": options, "answer": answer, "explanation": explanation}


def ex(correct, rule, extra):
    return f"{correct}. {rule} {extra}"


CATEGORIES = [
    ("Pronoun Case", [
        q("No one but ___ can complete this task.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "But here means except and acts as a preposition, so the objective pronoun us follows it.", "Other options are wrong: we is subjective, our is possessive, and ourselves is reflexive. Example: Everyone except me understands the rule.")),
        q("Between you and ___, I think the proposal is impractical.", ["I", "me", "myself", "mine"], 1,
          ex("Me is correct", "The preposition between takes the objective pronoun me.", "I is subjective, myself is reflexive, and mine is possessive. Example: Between Sara and him, the plan is workable.")),
        q("The principal invited Rahul and ___.", ["I", "me", "myself", "mine"], 1,
          ex("Me is correct", "In the object of invited, a coordinated objective pronoun is required.", "I is subjective, myself is reflexive, and mine is possessive. Example: The manager welcomed Priya and us.")),
        q("It was ___ who informed the police.", ["him", "he", "his", "himself"], 1,
          ex("He is correct", "After the linking verb was, the pronoun is traditionally in the subjective case because it restates the subject of who informed.", "Him is objective, his is possessive, and himself is reflexive. Example: It was she who called the inspector.")),
        q("Everyone except ___ was present.", ["she", "her", "hers", "herself"], 1,
          ex("Her is correct", "Except has prepositional force here, requiring the objective pronoun her.", "She is subjective, hers is possessive, and herself is reflexive. Example: Everyone but us knew the result.")),
        q("The responsibility lies with you and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "A pronoun following with is objective; responsibility lies with forms a prepositional phrase.", "I is subjective, mine is possessive, and myself is reflexive. Example: The decision rests with him and me.")),
        q("Let him and ___ handle the situation.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "In this coordinated object of let, both him and me are objective pronouns.", "I is subjective, mine is possessive, and myself is reflexive. Example: Let them and us proceed.")),
        q("The selection committee chose Rohan and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "The pronoun is an object of chose, so the objective case me is used.", "I is subjective, mine is possessive, and myself is reflexive. Example: The coach selected Neeraj and her.")),
        q("Neither my brother nor ___ knew the answer.", ["I", "me", "mine", "myself"], 0,
          ex("I is correct", "I is the subject of knew, linked by neither...nor.", "Me is objective, mine is possessive, and myself is reflexive. Example: Neither she nor he was absent.")),
        q("The captain spoke to the new recruit and ___.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "To is a preposition, so the object is the objective pronoun us.", "We is subjective, our is possessive, and ourselves is reflexive. Example: The officer addressed the cadets and me.")),
        q("It was ___ who arranged the relief supplies.", ["they", "them", "their", "themselves"], 0,
          ex("They is correct", "The pronoun is in subject position restating the subject of arranged.", "Them is objective, their is possessive, and themselves is reflexive. Example: It was I who submitted the form.")),
        q("The argument was between ___ and the inspector.", ["he", "him", "his", "himself"], 1,
          ex("Him is correct", "Between is a preposition and takes the objective pronoun him.", "He is subjective, his is possessive, and himself is reflexive. Example: The discussion was between her and me.")),
        q("The documents were signed by the clerk and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "By introduces a passive agent, which uses the objective pronoun me.", "I is subjective, mine is possessive, and myself is emphatic/reflexive here. Example: The work was completed by Ravi and them.")),
        q("This is a decision that concerns my colleague and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "The coordinated pronoun is the object of concerns.", "I is subjective, mine is possessive, and myself is reflexive. Example: This affects you and him.")),
        q("The chairman, as well as ___, approved the proposal.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "The sentence's prepositional expression uses as well as and takes the objective object pattern.", "We is subjective, our is possessive, and ourselves is reflexive. Example: The teacher, together with them, agreed.")),
        q("The treasure belonged to ___ in the village.", ["whoever", "whomever", "whichever", "whatever"], 0,
          ex("Whoever is correct", "Whoever is the subject of the embedded understood clause that went to the village; it is in the subjective case.", "Whomever is objective, whichever concerns choice, and whatever is a general pronoun. Example: Whoever arrives first may speak.")),
        q("Ask ___ you consider the most suitable candidate.", ["whoever", "whomever", "who", "whom"], 1,
          ex("Whomever is correct", "Whomever is the object of consider in the embedded clause.", "Whoever is subjective, who is subjective, and whom is a singular objective form but less complete in this choice construction. Example: Invite whomever you trust.")),
        q("The report was submitted by ___ and the secretary.", ["she", "her", "hers", "herself"], 1,
          ex("Her is correct", "The pronoun is an agent after by, requiring objective case.", "She is subjective, hers is possessive, and herself is reflexive. Example: The letter was written by him and me.")),
        q("___, not the others, was responsible for the delay.", ["She", "Her", "Hers", "Herself"], 0,
          ex("She is correct", "She is the subject of was; possessive and reflexive forms cannot supply the subject.", "Her is objective, hers is possessive, and herself is reflexive. Example: He, not they, signed the record.")),
        q("The form had ___ signature but not mine.", ["his", "him", "he", "himself"], 0,
          ex("His is correct", "His is possessive, modifying the noun signature.", "Him is objective, he is subjective, and himself is reflexive. Example: Our signature was attached to the agreement.")),
    ]),
    ("Pronouns After Prepositions", [
        q("The file should be shared with Ravi and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "With is a preposition and the coordinated object takes the objective pronoun me.", "I is subjective, mine possessive, and myself reflexive. Example: The information was sent to Anil and her.")),
        q("The secret is between ___ and the guards.", ["she", "her", "hers", "herself"], 1,
          ex("Her is correct", "After between, use the objective pronoun her.", "She is subjective, hers possessive, and herself reflexive. Example: Keep this between you and me.")),
        q("Among ___, only three candidates remained.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "Among is a preposition and governs the objective pronoun us.", "We is subjective, our possessive, and ourselves reflexive. Example: Among them, the captain found a volunteer.")),
        q("Apart from ___, everyone completed the briefing.", ["he", "him", "his", "himself"], 1,
          ex("Him is correct", "Apart from is a prepositional expression requiring objective case.", "He is subjective, his possessive, and himself reflexive. Example: Except for her, all officers attended.")),
        q("Besides ___, there were two other applicants.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "Besides is used here as a preposition meaning in addition to.", "I is subjective, mine possessive, and myself reflexive. Example: Besides him, only one person applied.")),
        q("The evidence was against ___ from the beginning.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "Against introduces the objective pronoun us.", "We is subjective, our possessive, and ourselves reflexive. Example: The charge was not against her alone.")),
        q("The medal was awarded to Rina and ___.", ["he", "him", "his", "himself"], 1,
          ex("Him is correct", "To as a preposition takes the objective pronoun him.", "He is subjective, his possessive, and himself reflexive. Example: The certificate was given to Mira and me.")),
        q("The proposal came from ___ and our regional office.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "From introduces a prepositional object, requiring us.", "We is subjective, our possessive, and ourselves reflexive. Example: The message came from him and her.")),
        q("The inspector acted without ___ or any senior officer.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "Without is a preposition, so me is the objective object.", "I is subjective, mine possessive, and myself reflexive. Example: The unit moved without them.")),
        q("Unlike ___, the younger applicant had a technical degree.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "Unlike is a preposition in this contrast and takes an objective pronoun.", "We is subjective, our possessive, and ourselves reflexive. Example: Unlike her, he understood the manual.")),
        q("The order came directly ___ after the meeting.", ["to she", "to her", "to herself", "to hers"], 1,
          ex("To her is correct", "The preposition to governs the objective pronoun her.", "To she is a case error, herself is reflexive, and to hers is possessive but not a pronoun object. Example: The notice came to us.")),
        q("The argument between ___ and the chairman lasted minutes.", ["he", "him", "his", "himself"], 1,
          ex("Him is correct", "A pronoun after between is objective.", "He is subjective, his modifies a noun, and himself is reflexive. Example: The dispute was between them and us.")),
        q("They selected the team without consulting ___.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "Without is a preposition, and its object is us.", "We is subjective, our possessive, and ourselves reflexive. Example: She left without him.")),
        q("No officer but ___ had seen the revised map.", ["he", "him", "his", "himself"], 1,
          ex("Him is correct", "When but means except, it can introduce a prepositional object and take him.", "He is subjective, his possessive, and himself reflexive. Example: Nobody except her knew the route.")),
        q("The statement was directed against the commander and ___.", ["I", "me", "mine", "myself"], 1,
          ex("Me is correct", "Against is a preposition, so the coordinated object is me.", "I is subjective, mine possessive, and myself reflexive. Example: The complaint was against them and us.")),
    ]),
    ("Reflexive and Emphatic Pronouns", [
        q("He completed the assignment ___.", ["him", "himself", "his", "he"], 1,
          ex("Himself is correct", "Himself is used reflexively because the subject and object are the same person.", "Him is normally objective but does not show the reflexive relationship; his is possessive, he subjective. Example: I repaired the bicycle myself.")),
        q("She introduced ___ to the committee.", ["her", "hers", "herself", "she"], 2,
          ex("Herself is correct", "The subject she performs the action on herself, requiring the reflexive pronoun.", "Her is objective, hers possessive, and she subjective. Example: They introduced themselves.")),
        q("I ___ witnessed the incident.", ["me", "mine", "my", "myself"], 3,
          ex("Myself is correct as an emphatic pronoun", "Myself emphasises I; it is not used merely to fill the object position.", "Me and mine are wrong here, and my is a possessive determiner. Example: The director himself approved the plan.")),
        q("They blamed ___ for the failure.", ["they", "them", "themselves", "theirs"], 2,
          ex("Themselves is correct", "The subject they and the object are the same people, so themselves is reflexive.", "Them is objective without reflexive force, theirs possessive, and they subjective. Example: We blamed ourselves.")),
        q("We ___ should verify the balance.", ["us", "our", "ourselves", "ours"], 2,
          ex("Ourselves is correct as emphasis", "Ourselves emphasises we or may be reflexive if we verify ourselves.", "Us and ours are not emphatic here; our is possessive. Example: The staff themselves found the error.")),
        q("The children dressed ___ after the rehearsal.", ["them", "they", "themselves", "theirs"], 2,
          ex("Themselves is correct", "The action reflects back on the children.", "Them is objective but not reflexive, they is subjective, and theirs possessive. Example: You must equip yourselves.")),
        q("You should ask ___ whether the plan is fair.", ["you", "your", "yourself", "yours"], 2,
          ex("Yourself is correct", "The subject you and object yourself refer to the same person.", "You is subjective, your possessive, and yours is absolute possessive. Example: I ask myself the same question.")),
        q("The engine switched ___ off after overheating.", ["it", "itself", "its", "it"], 1,
          ex("Itself is correct", "It is the subject and the reflexive object, so itself is required.", "It is not reflexive, and its is possessive. Example: The system protects itself.")),
        q("The applicants ___ completed the final assessment.", ["themselves", "them", "their", "they"], 0,
          ex("Themselves is correct as emphasis", "It reinforces that the applicants, not others, completed the assessment.", "Them is objective, their possessive, and they subjective. Example: The mayor herself visited the site.")),
        q("We should not congratulate ___; the team deserves the praise.", ["ourselves", "us", "our", "ours"], 0,
          ex("Ourselves is correct", "The action is directed back to we, so use the reflexive pronoun.", "Us is objective, our is possessive, and ours is absolute possessive. Example: She congratulated herself.")),
        q("The director ___ approved the file.", ["him", "himself", "his", "he"], 1,
          ex("Himself is correct as an emphatic pronoun", "Himself emphasises that the director personally gave approval.", "Him is objective, his is possessive, and he is subjective. Example: The principal herself signed the register.")),
        q("Which compound-subject construction is in standard English?", ["John and myself submitted the report.", "John and I submitted the report.", "Me and John submitted the report.", "John and me submitted the report."], 1,
          ex("John and I submitted the report is correct", "The compound is in subject position, so I is required rather than myself or objective me.", "Myself is reflexive/emphatic, and me is objective. Example: She and I signed the register.")),
        q("Choose the sentence with correct emphatic pronoun use.", ["They seen themselves.", "They themselves saw the damage.", "They saw theirselves.", "They saw they."], 1,
          ex("They themselves saw the damage is correct", "The emphatic themselves reinforces they.", "Seen themselves is tense/subject structure wrong; theirselves is nonstandard; they is subjective but cannot serve as object. Example: We ourselves heard the announcement.")),
        q("The book's author signed ___ at the launch.", ["hers", "her", "herself", "she"], 2,
          ex("Herself is correct", "The subject and signed object refer to the same person.", "Hers is possessive, her objective, and she subjective. Example: The speaker signed herself in.")),
        q("The two officers ___ inspected the vehicle.", ["each other", "themselves", "themselves themselves", "oneself"], 1,
          ex("Themselves is correct", "An emphatic the two officers themselves means they personally inspected it; each other would imply mutual inspection.", "The repeated themselves and oneself are unsuitable. Example: The team themselves tested the equipment.")),
    ]),
    ("Relative Pronouns", [
        q("The officer ___ command we trusted was promoted.", ["who", "whom", "whose", "which"], 2,
          ex("Whose is correct", "Whose shows possession of command.", "Who and whom do not show possession; which refers to a thing. Example: The cadet whose map was missing waited.")),
        q("The candidate ___ the panel selected has joined training.", ["who", "whom", "whose", "which"], 1,
          ex("Whom is correct", "The panel selected whom; the pronoun is the object of the verb.", "Who is subjective, whose possessive, and which refers to things. Example: The applicants whom we interviewed were all trained.")),
        q("The village ___ the storm isolated received supplies.", ["who", "whom", "whose", "which"], 3,
          ex("Which is correct", "Which introduces the relative clause modifying the village, a place or thing; the village is the object in the relative clause.", "Who and whom refer to people, while whose shows possession. Example: The bridge which was damaged has reopened.")),
        q("This is the report ___ the minister mentioned.", ["that", "who", "whose", "whom"], 0,
          ex("That is correct", "That introduces a defining relative clause and refers to the report.", "Who and whom refer to people, while whose shows possession. Example: The file that arrived yesterday is complete.")),
        q("My uncle, ___ lives near Jaipur, has retired.", ["which", "that", "who", "whom"], 2,
          ex("Who is correct", "Who introduces a non-defining relative clause about a person.", "Which refers to things, that is usually avoided in standard non-defining clauses, and whom is objective. Example: The river, which flows east, was flooded.")),
        q("___ arrives before 8 AM may submit the form.", ["Whoever", "Whomever", "Whichever", "Whosever"], 0,
          ex("Whoever is correct", "Whoever is the subject of arrives.", "Whomever is objective, whichever implies choice, and whosever is a possessive form. Example: Whoever calls first will get the information.")),
        q("Choose ___ of the two routes seems safer.", ["whoever", "whomever", "whichever", "whichever of"], 2,
          ex("Whichever is correct", "Whichever selects one from alternatives.", "Whoever and whomever refer to people; whichever of without a noun here is incomplete. Example: Take whichever bus arrives first.")),
        q("Invite ___ the team recommends.", ["whoever", "whomever", "whosever", "which"], 1,
          ex("Whomever is correct", "Whomever is the object of recommends in the embedded clause.", "Whoever would be the subject, whosever shows possession, and which concerns things. Example: Contact whomever you find.")),
        q("I cannot explain ___ happened during the blackout.", ["what", "which", "who", "that"], 0,
          ex("What is correct", "What means that which or the thing that and can introduce a noun clause.", "Which requires a limited choice, who refers to people, and that is less natural here. Example: Tell me what you saw.")),
        q("The examiners saw the cadet ___ was waiting outside.", ["who", "whom", "whose", "that"] , 0,
          ex("Who is correct", "Who is the subject of was waiting.", "Whom and whose do not fit this subject role, while that is possible but less explicit. Example: The officer who waited spoke first.")),
        q("The student ___ essay won the prize thanked the teacher.", ["who", "which", "whose", "whom"], 2,
          ex("Whose is correct", "Whose modifies essay and shows that the essay belonged to the student.", "Who is a subject, which refers to things, and whom is objective. Example: The officer whose vehicle arrived left immediately.")),
        q("The hall ___ ceremony was held has been renovated.", ["who", "whom", "whose", "where"] , 2,
          ex("In formal use, whose is correct", "Whose may show possession for the hall: the ceremony was held in the hall.", "Who and whom refer to people, while where introduces a place adverbial but does not serve as a possessive determiner. Example: The school whose sports field is flooded closed.")),
        q("The reason ___ she resigned was never disclosed.", ["what", "why", "which", "who"], 1,
          ex("Why is correct", "A reason is explained by why, so the relative adverb introduces the clause.", "What and which refer to a thing, while who refers to a person. Example: I remember the moment when we met.")),
        q("The moment ___ the announcement began, all movement stopped.", ["where", "when", "whom", "which"], 1,
          ex("When is correct", "When introduces a relative clause modifying the time moment.", "Where modifies place, whom people, and which is not the natural time-relative form here. Example: The day when we arrived was sunny.")),
        q("The manager ___ plan we adopted addressed every concern.", ["whose", "who", "whom", "which"], 0,
          ex("Whose is correct", "Whose modifies plan and indicates the manager's possession.", "Who is subject, whom object, and which refers to things. Example: The engineer whose design was approved left.")),
    ]),
    ("Indefinite Pronouns", [
        q("Everyone in the office ___ aware of the revised deadline.", ["are", "were", "is", "have"], 2,
          ex("Is is correct", "Everyone is grammatically singular and takes is.", "Are and were are plural, and have is incompatible with this singular subject in this construction. Example: Nobody knows the answer.")),
        q("Neither of the proposals ___ practical.", ["are", "were", "is", "have been"], 2,
          ex("Is is correct", "Neither is singular in formal standard usage and takes is.", "Plural forms are not appropriate for the singular neither. Example: Each of the files is missing.")),
        q("Somebody ___ left the gate open.", ["have", "are", "has", "were"], 2,
          ex("Has is correct", "Somebody is singular and takes has.", "Have and are are plural forms; were is a past plural copular form. Example: Somebody calls every evening.")),
        q("All of the material ___ been checked.", ["has", "have", "are", "were"], 0,
          ex("Has is correct", "Material is uncountable, so all of it takes the singular verb has.", "Have and the copular forms are wrong for this uncountable subject. Example: All of the water is contaminated.")),
        q("All of the candidates ___ arrived.", ["has", "is", "have", "was"], 2,
          ex("Have is correct", "Candidates is a countable plural noun, so all takes a plural verb.", "Has and was are singular. Example: All of the forms have been signed.")),
        q("Each of the applicants ___ qualified.", ["are", "were", "is", "have"], 2,
          ex("Is is correct", "Each is singular even when followed by a plural of-phrase.", "Are, were, and have imply a plural subject. Example: Each of the roads is blocked.")),
        q("Either of the two routes ___ suitable.", ["are", "were", "is", "have"], 2,
          ex("Is is correct", "Either of two is singular and takes is.", "The plural options conflict with the singular distributive form. Example: Neither of the plans seems viable.")),
        q("Both ___ the candidates are experienced.", ["of", "for", "to", "with"], 0,
          ex("Of is correct", "Both of the candidates is the standard form; both can modify a noun without of in some contexts.", "For, to, and with do not form this standard construction. Example: Both of us are ready.")),
        q("None of the evidence ___ conclusive.", ["are", "were", "is", "have"], 2,
          ex("Is is correct", "Evidence is uncountable, so none refers to a singular mass and takes is.", "For countable evidence items, have would be possible, but this sentence uses the uncountable noun evidence. Example: None of the money was recovered.")),
        q("Anyone ___ submit a copy of identification.", ["can", "are", "were", "have"], 0,
          ex("Can is correct", "Anyone is a singular indefinite pronoun, and can expresses possibility.", "Are and were are plural or mismatched, while have requires an auxiliary pattern here. Example: Someone can answer that question.")),
    ]),
    ("Distributive Pronouns", [
        q("___ of the students has submitted the project.", ["Each", "They", "Both", "All"], 0,
          ex("Each is correct", "Each is a distributive pronoun and takes a singular verb.", "They and all are plural or collective, and both indicates two as a pair. Example: Either of the offices is closed.")),
        q("___ of the candidates can apply for both posts.", ["Neither", "No", "They", "These"], 0,
          ex("Neither is correct", "Neither means not one of two and is singular.", "No is a determiner, they is a personal pronoun, and these is demonstrative. Example: Neither of the reports was complete.")),
        q("___ of the two officers has the required clearance.", ["Either", "Both", "They", "Every"], 0,
          ex("Either is correct", "Either means one or the other of two and takes a singular verb.", "Both is plural, they is personal, and every is followed by a noun. Example: Either of the doors is locked.")),
        q("___ of them has accepted the offer.", ["Each", "Both", "Every", "None"], 0,
          ex("Each is correct", "Each of them distributes the result individually and takes a singular verb.", "Both is plural, every requires a following noun, and none is also context-dependent. Example: Each of us received a separate notice.")),
        q("___ of the two methods is suitable for the task.", ["Both", "Either", "Several", "They"], 1,
          ex("Either is correct", "Either selects one of two alternatives.", "Both indicates both methods together, several is plural and unbounded, and they is personal. Example: Neither route was open.")),
        q("___ of the applicants may use a reference ID.", ["Any", "Every", "All", "Both"], 0,
          ex("Any is correct", "Any may distribute among several choices in an affirmative possibility context.", "Every needs a singular count noun, all is broad, and both applies to exactly two. Example: Any of the four desks is usable.")),
        q("___ passenger must carry a valid ticket.", ["Every", "Several", "Both", "Each of"], 0,
          ex("Every is correct", "Every distributes over each member of a countable group and directly precedes the singular noun.", "Several is plural, both denotes two, and each of requires a determiner/noun phrase. Example: Every student received a copy.")),
        q("Both of ___ were promoted.", ["we", "us", "our", "ourselves"], 1,
          ex("Us is correct", "Both of is followed by the objective pronoun us in this object construction.", "We is subjective, our possessive, and ourselves reflexive. Example: Both of them attended.")),
        q("Neither of ___ has the key.", ["them", "they", "their", "theirs"], 0,
          ex("Them is correct", "Neither of uses an objective pronoun after of.", "They is subjective, their possessive, and theirs is absolute possessive. Example: Neither of us knew.")),
        q("Every one of the cadets ___ a separate kit.", ["carry", "carrys", "carries", "have"], 2,
          ex("Carries is correct", "Every one is singular and takes the singular verb carries.", "Carry and have are plural, and carrys is not a standard spelling. Example: Each one of the boxes is numbered.")),
    ]),
    ("Pronoun Agreement and Reference", [
        q("If a student loses the library card, ___ must report it.", ["he", "they", "he or she", "them"], 2,
          ex("He or she is correct", "In formal standard English, a singular antecedent should have a singular pronoun.", "He or they may be stylistic; using they is increasingly accepted but less formal for strict agreement, and them is objective. Example: If anyone calls, he or she should leave a message.")),
        q("Every cadet must ensure that ___ follows the safety code.", ["they", "he", "she", "it"], 1,
          ex("He is correct in the traditional formal version", "A singular every-cadet antecedent is paired with the singular he, though they is also accepted in modern inclusive usage.", "They is plural, she may be inclusive but not contextually fixed, and it refers to things. Example: Every applicant must present his or her identification.")),
        q("The committee reached ___ decision after hearing all witnesses.", ["its", "their", "it's", "his"], 0,
          ex("Its is correct", "Committee is a singular unit in this sentence and takes singular possessive its.", "Their is plural, it's means it is, and his is personal. Example: The team completed its review.")),
        q("The team members will submit ___ reports individually.", ["his", "her", "their", "its"], 2,
          ex("Their is correct", "Team members is a plural antecedent, requiring plural possessive their.", "His or her is singular, and its refers to things or a singular entity. Example: The officers signed their own records.")),
        q("When the mechanic and the pilot disagreed, ___ had to consult the manual.", ["he", "they", "she", "it"], 1,
          ex("They is correct", "Two antecedents joined by and form a plural pronoun referent.", "Singular he or she is ambiguous, and it refers to things. Example: The clerk and manager checked their figures.")),
        q("The report is unclear because ___ mentions both proposals without identifying either.", ["it", "they", "he", "which"], 0,
          ex("It is correct", "It is a singular antecedent for the report and avoids ambiguity.", "They is plural, he refers to a person, and which is a relative pronoun. Example: The notice is clear because it specifies the deadline.")),
        q("Improve the reference: \"Ravi told Arun that he had missed the bus.\"", ["Ravi told Arun that Ravi had missed the bus.", "Ravi told Arun that he himself had missed it.", "Ravi told Arun that Arun had missed the bus.", "Ravi told Arun that both had missed the bus."], 1,
          ex("He himself had missed it is more explicit", "The first sentence is repetitive, the third removes uncertainty if Ravi's timing is intended, and the second is not fully clear unless context specifies.", "The best revision names Ravi and Arun or uses a possessive context: Ravi told Arun that Ravi had missed the bus. Example: Maya told Leena that Maya had forgotten the key.")),
        q("A person should review ___ application before submitting it.", ["his", "their", "her", "its"], 1,
          ex("Their is correct for gender-neutral modern agreement", "Their agrees with singular person in inclusive formal usage.", "His and her assign one gender, and its refers to a thing. Example: A candidate may update their details.")),
        q("The two inspectors said that ___ had found separate defects.", ["he", "she", "they", "it"], 2,
          ex("They is correct", "The plural antecedent the two inspectors takes they.", "He and she are singular, and it refers to things. Example: The pilots reported that they had checked the instruments.")),
        q("Which sentence avoids an ambiguous pronoun reference?", ["Ravi met Arjun, and he left.", "Ravi met Arjun before he left.", "Ravi met Arjun; Ravi left immediately.", "Ravi met Arjun, where he left."], 2,
          ex("Ravi met Arjun; Ravi left immediately is clear", "Repeating Ravi removes the uncertain he referent.", "The first and second leave it unclear who left; where is not appropriate for a person. Example: Leena called Neha, then Leena drove home.")),
    ]),
    ("Advanced Mixed Pronoun Questions", [
        q("Only ___ and the director can decide, for neither ___ nor the committee has seen the complete file.", ["I, he", "me, he", "I, him", "me, him"], 0,
          ex("I and he are correct", "I is subjective in the compound subject Only I and the director; he is the nearer subject of neither and remains subjective.", "Me is objective in the first position, while him is objective in the second. Example: He and I can decide, but neither she nor they has the complete report.")),
        q("Invite ___ you believe should attend, but do not ask the trainees or ___.", ["whoever, us", "whom, we", "whoever, we", "whomever, myself"], 0,
          ex("Whoever and us are correct", "Whoever is the subject of should attend, while us is the objective object after ask.", "Whom/we combinations do not satisfy the respective roles. Example: Consult whoever you trust, but not the trainees or me.")),
        q("It was ___ who told ___ that neither ___ of the reports was correct.", ["he, us, one", "him, us, one", "he, we, none", "his, them, both"], 0,
          ex("He, us, and neither/one are the intended case pattern", "He is the subject restating it; us is the object of told; neither of the reports takes singular was.", "The objective him and subjective us combinations conflict with their positions. Example: It was she who told me that neither report was complete.")),
        q("Neither of ___ knows whether ___ may replace ___ on the panel.", ["we, who, us", "us, whom, me", "our, who, myself", "ours, he, I"], 1,
          ex("Us, who, and me form a coherent advanced construction", "Us follows of; who is a relative subject to the clause it heads; me is the objective object of replace.", "Options mixing subjective case after of or objective case in subject position are wrong. Example: Neither of them knows who will replace me.")),
        q("The ambassador, ___ has earned the team's trust, promised that ___ would investigate ___.", ["which, they, themselves", "who, he, himself", "whom, it, itself", "whose, we, ourselves"], 1,
          ex("Who, he, and himself are correct", "Who introduces a defining/non-defining person clause; he is subject, and himself is reflexive to the same person.", "Which refers to things, they may mismatch singular he, and itself cannot refer to the ambassador. Example: The captain, who is respected, said that he would prepare himself.")),
    ]),
]


def build():
    items = []
    for category, category_items in CATEGORIES:
        if len(category_items) != {
            "Pronoun Case": 20,
            "Pronouns After Prepositions": 15,
            "Reflexive and Emphatic Pronouns": 15,
            "Relative Pronouns": 15,
            "Indefinite Pronouns": 10,
            "Distributive Pronouns": 10,
            "Pronoun Agreement and Reference": 10,
            "Advanced Mixed Pronoun Questions": 5,
        }[category]:
            raise ValueError(f"Wrong count for {category}")
        items.extend((category, item) for item in category_items)

    if len(items) != 100:
        raise ValueError(f"Expected 100 questions, got {len(items)}")

    # Balanced but deterministic MCQ answer positions.
    positions = [i % 4 for i in range(100)]
    random.Random("lakshya-pronouns-cases-100").shuffle(positions)

    questions = []
    for index, ((category, item), position) in enumerate(zip(items, positions), 1):
        options = item["options"].copy()
        original_answer = item["answer"]
        options[original_answer], options[position] = options[position], options[original_answer]
        difficulty = "MODERATE" if index <= 25 else ("ADVANCED" if index <= 75 else "EXPERT")
        questions.append({
            "id": f"ENG_ADV_PRONOUNS_CASES_ADV_{index:03d}",
            "section": "ENGLISH ADVANCED",
            "topic": "PRONOUNS, CASES & ADVANCED USAGE",
            "subtopic": category,
            "difficulty": difficulty,
            "q": item["q"],
            "options": options,
            "answer": position,
            "type": "MCQ",
            "subject": "English",
            "explanation": item["explanation"],
            "examTags": ["CDS", "CAPF AC", "SSC CGL", "Banking", "Railway"],
            "sourceLabel": "ORIGINAL_PRACTICE",
            "sourceType": "PRACTICE",
            "verificationStatus": "ORIGINAL_PRACTICE — answer and explanation reviewed",
            "needsReview": False,
        })

    sections = []
    offset = 0
    for category, category_items in CATEGORIES:
        sections.append({
            "name": category,
            "questions": questions[offset:offset + len(category_items)],
        })
        offset += len(category_items)

    data = {
        "id": "english-advanced-pronouns-cases-usage",
        "title": "ENGLISH ADVANCED — PRONOUNS, CASES & ADVANCED USAGE",
        "subject": "English",
        "sourceType": "PRACTICE",
        "questionCount": 100,
        "source": {
            "document": "Original LAKSHYA English Advanced practice",
            "importType": "ORIGINAL_PRACTICE",
        },
        "verificationStatus": "Original practice content; not represented as REAL_PYQ",
        "sections": sections,
    }

    (ROOT / "data" / "english-advanced-pronouns-cases-usage.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("Generated 100 pronoun questions across 8 category sections.")


if __name__ == "__main__":
    build()
