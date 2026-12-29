import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PRIMARY = {
    "HAND": [
        ("Give someone a hand", "Help someone."),
        ("On the other hand", "Considered from another point of view."),
        ("By hand", "Done manually."),
        ("At hand", "Nearby, available or imminent."),
        ("In hand", "Under control or in one's possession."),
        ("Hand in", "Submit."),
        ("Hand out", "Distribute."),
        ("Hand over", "Transfer control or possession."),
        ("Hand down", "Pass to another generation or announce officially."),
        ("Hand in glove", "Work very closely together."),
        ("Upper hand", "Have the advantage or control."),
        ("Wash your hands of", "Refuse further responsibility."),
        ("Second-hand", "Previously owned or obtained indirectly."),
        ("Have your hands full", "Be extremely busy."),
        ("Your hands are tied", "Be unable to act because of restrictions."),
    ],
    "MONEY": [
        ("Time is money", "Time is valuable."),
        ("Money talks", "Wealth gives influence."),
        ("For my money", "In my opinion."),
        ("Throw money around", "Spend money freely."),
        ("Made of money", "Possess extreme wealth."),
        ("Money to burn", "Have more money than is needed."),
        ("Put your money where your mouth is", "Support claims with action or financial commitment."),
        ("Worth every penny", "Worth the full amount paid."),
        ("Easy money", "Money earned with little effort."),
        ("Hush money", "Money paid to prevent disclosure."),
        ("Save for a rainy day", "Save money for future difficulties."),
        ("Strike it rich", "Become wealthy suddenly."),
        ("Pin money", "A small amount of personal spending money."),
        ("Money doesn’t grow on trees", "Money is limited and must be earned."),
        ("Pay through the nose", "Pay an excessively high price."),
    ],
    "TIME": [
        ("About time", "Something should have happened earlier."),
        ("In no time", "Very quickly."),
        ("For the time being", "Temporarily."),
        ("Kill time", "Occupy oneself while waiting."),
        ("Time flies", "Time passes quickly."),
        ("Behind the times", "Old-fashioned or outdated."),
        ("Ahead of time", "Earlier than expected or scheduled."),
        ("A matter of time", "Something is expected to happen eventually."),
        ("Make up for lost time", "Compensate for time previously lost."),
        ("On time", "At the scheduled time."),
        ("Once upon a time", "Long ago."),
        ("Have the time of your life", "Enjoy oneself immensely."),
        ("Pressed for time", "Have very little time available."),
        ("From time to time", "Occasionally."),
        ("Time after time", "Repeatedly."),
    ],
    "WORD": [
        ("In other words", "Expressed differently."),
        ("Word for word", "Using exactly the same words."),
        ("Have a word with", "Speak briefly with someone."),
        ("Keep your word", "Fulfil a promise."),
        ("Break your word", "Fail to fulfil a promise."),
        ("Word of mouth", "Information communicated orally."),
        ("Get a word in edgewise", "Manage to speak during another person's conversation."),
        ("Take someone's word for it", "Believe someone without independent proof."),
        ("A man of his word", "A person who keeps promises."),
        ("In a word", "Briefly or in summary."),
        ("Beyond words", "Too intense or extraordinary to describe adequately."),
        ("Put in a good word for", "Speak favourably in support of someone."),
        ("Spread the word", "Share information with others."),
        ("The last word", "The final say or most advanced example."),
        ("Have words with", "Argue with someone."),
    ],
    "MIND": [
        ("Make up your mind", "Reach a decision."),
        ("Change your mind", "Change a previous decision or opinion."),
        ("Bear in mind", "Remember or consider."),
        ("In two minds", "Unable to decide between alternatives."),
        ("Peace of mind", "Mental calm and freedom from worry."),
        ("Out of your mind", "Behaving irrationally or extremely foolishly."),
        ("Speak your mind", "Express opinions openly."),
        ("Cross your mind", "Occur to you as a thought."),
        ("Have something in mind", "Have a particular intention or plan."),
        ("Keep in mind", "Remember or consider."),
        ("Mind your own business", "Do not interfere in another person's affairs."),
        ("Never mind", "It does not matter."),
        ("Slip your mind", "Be forgotten unintentionally."),
        ("Open your mind", "Become receptive to different ideas."),
        ("Read someone's mind", "Know or correctly guess what someone is thinking."),
    ],
    "FOOT": [
        ("Put your foot down", "Take a firm stand."),
        ("Get off on the wrong foot", "Begin something badly."),
        ("Have one foot in the grave", "Be extremely old or close to death."),
        ("Foot the bill", "Pay the cost."),
        ("Find your feet", "Become comfortable and confident in a new situation."),
        ("Get back on your feet", "Recover from illness, hardship or difficulty."),
        ("On foot", "By walking."),
        ("Have a foot in both camps", "Be involved with two opposing groups."),
        ("Sweep someone off their feet", "Make someone feel sudden romantic admiration."),
        ("Drag your feet", "Deliberately delay taking action."),
        ("Underfoot", "Beneath one's feet or inconveniently in the way."),
        ("Stand on your own two feet", "Be independent and self-reliant."),
        ("Get cold feet", "Become nervous about doing something intended."),
        ("Put your foot in your mouth", "Say something embarrassing or inappropriate."),
        ("Six feet under", "Dead and buried."),
    ],
    "FACE": [
        ("Face the music", "Accept unpleasant consequences."),
        ("Save face", "Avoid humiliation or preserve dignity."),
        ("Lose face", "Suffer humiliation or loss of respect."),
        ("Face up to", "Accept and confront a difficult situation."),
        ("Blue in the face", "Exhausted after prolonged and often unsuccessful effort."),
        ("On the face of it", "Judging by initial appearances."),
        ("Keep a straight face", "Avoid laughing or showing amusement."),
        ("Put on a brave face", "Appear confident despite difficulty or distress."),
        ("A slap in the face", "An insult or humiliating rejection."),
        ("Stare someone in the face", "Be obvious, unavoidable or imminent."),
        ("In your face", "Aggressively direct or confrontational."),
        ("Take at face value", "Accept something as it appears without investigation."),
        ("Face-off", "A direct confrontation or contest."),
        ("Two-faced", "In-sincere or deceitful."),
        ("Show your face", "Appear somewhere or present yourself publicly."),
    ],
    "HEART": [
        ("Learn by heart", "Memorise completely."),
        ("Lose heart", "Become discouraged."),
        ("Take heart", "Become encouraged or hopeful."),
        ("Have a heart", "Show kindness or sympathy."),
        ("Break someone's heart", "Cause profound emotional sadness."),
        ("From the bottom of my heart", "With complete sincerity."),
        ("In your heart of hearts", "In your deepest and most private feelings."),
        ("Change of heart", "A change in feelings, attitude or opinion."),
        ("Pour your heart out", "Express private feelings openly."),
        ("Set your heart on", "Strongly desire something."),
        ("Heart of gold", "An exceptionally kind and generous nature."),
        ("Wear your heart on your sleeve", "Display emotions openly."),
        ("Cross my heart", "Make a sincere promise."),
        ("To your heart's content", "As much as you desire."),
        ("Have your heart in the right place", "Have good intentions."),
    ],
    "HEAD": [
        ("Lose your head", "Panic or lose self-control."),
        ("Keep your head", "Remain calm in a difficult situation."),
        ("Head start", "An initial advantage."),
        ("Head over heels", "Deeply in love."),
        ("Off the top of my head", "Without preparation or careful consideration."),
        ("Bury your head in the sand", "Deliberately ignore an unpleasant reality."),
        ("Bang your head against a brick wall", "Repeatedly attempt something without success."),
        ("Bring something to a head", "Cause a situation to reach a crisis or decisive point."),
        ("Have a good head for", "Have a natural ability in a particular subject."),
        ("Go to your head", "Make someone excessively proud or conceited."),
        ("Keep your head above water", "Manage to survive financial or other difficulties."),
        ("Turn heads", "Attract considerable attention."),
        ("Bite someone's head off", "Respond to someone angrily."),
        ("Over your head", "Too difficult for you to understand."),
        ("Two heads are better than one", "Two people working together solve problems more effectively."),
    ],
    "EYE": [
        ("Keep an eye on", "Watch or monitor carefully."),
        ("Catch someone's eye", "Attract someone's attention."),
        ("See eye to eye", "Agree with someone."),
        ("Turn a blind eye", "Deliberately ignore something."),
        ("In the blink of an eye", "Extremely quickly."),
        ("Apple of one's eye", "Someone who is dearly loved."),
        ("Eagle eye", "Exceptionally keen observation."),
        ("Have an eye for", "Have an ability to recognise or appreciate something."),
        ("More than meets the eye", "More complicated or significant than initially apparent."),
        ("With your eyes open", "Fully aware of the circumstances or risks."),
        ("Eyes bigger than your stomach", "Take more food than you can eat."),
        ("Right before your eyes", "Directly in front of you."),
        ("Cry your eyes out", "Cry intensely."),
        ("Easy on the eyes", "Pleasant or attractive to look at."),
        ("Keep your eyes peeled", "Remain alert and watch carefully."),
    ],
}

HINDI = {
    "Give someone a hand": "किसी की सहायता करना",
    "On the other hand": "दूसरी ओर",
    "By hand": "हाथ से",
    "At hand": "निकट या उपलब्ध",
    "In hand": "नियंत्रण में",
    "Hand in": "जमा करना",
    "Hand out": "वितरित करना",
    "Hand over": "सौंप देना",
    "Hand down": "पीढ़ी-दर-पीढ़ी देना या आधिकारिक घोषणा करना",
    "Hand in glove": "घनिष्ठ सहयोग से काम करना",
    "Upper hand": "प्रमुखता या नियंत्रण",
    "Wash your hands of": "उत्तरदायित्व से हटना",
    "Second-hand": "दूसरे हाथ का",
    "Have your hands full": "बहुत व्यस्त होना",
    "Your hands are tied": "बाधाओं के कारण कार्य करने में असमर्थ",
    "Face the music": "परिणामों का सामना करना",
    "Save face": "अपमान से बचना",
    "Lose face": "सम्मान खोना",
    "Put your foot down": "दृढ़ रुख अपनाना",
    "Get cold feet": "घबरा जाना",
    "Lose heart": "हतोत्साहित होना",
    "Take heart": "साहस या आशा रखना",
    "Keep your head": "शांत रहना",
    "Lose your head": "अपना संयम खोना",
    "Turn a blind eye": "जानबूझकर अनदेखा करना",
    "See eye to eye": "सहमत होना",
    "Keep an eye on": "निगरानी करना",
}


def slug(value):
    value = value.lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def expression_type(expression):
    if expression in {"Put your money where your mouth is", "Have your hands full", "Get off on the wrong foot",
                       "Get cold feet", "Put your foot in your mouth", "Turn a blind eye", "Hand in glove"}:
        return "Fixed phrase"
    if " " not in expression:
        return "Compound expression"
    if expression.startswith(("Give", "Hand ", "Make ", "Change ", "Bear ", "Keep ", "Break ", "Put ",
                              "Take ", "Face ", "Lose ", "Get ", "Have ", "Stand ", "Drag ", "Find ", "Spread ",
                              "Save ", "Pour ", "Set ", "Wear ", "Cross ", "Bite ", "Bury ", "Bang ",
                              "Bring ", "Turn ", "Catch ", "Foot ", "Wash ", "Mind ", "Speak ", "Open ",
                              "Read ", "Learn ", "Throw ", "Strike ", "Pay ", "Sweep ", "Foot")):
        return "Phrasal verb" if " " in expression else "Compound expression"
    if expression in {"Time is money", "Two heads are better than one", "Once upon a time"}:
        return "Proverb" if expression != "Once upon a time" else "Common expression"
    return "Idiom"


entries = []
questions = []
for category, rows in PRIMARY.items():
    for index, (expression, meaning) in enumerate(rows, 1):
        entry_id = f"ia-{category.lower()}-{slug(expression)}"
        hindi = HINDI.get(expression, meaning)
        kind = expression_type(expression)
        entry = {
            "id": entry_id,
            "expression": expression,
            "category": category,
            "type": kind,
            "englishMeaning": meaning,
            "hindiMeaning": hindi,
            "literalMeaning": "",
            "figurativeMeaning": meaning,
            "examples": [
                f"The phrase “{expression}” can be used naturally when someone needs to express: {meaning}",
                f"In a formal discussion, the candidate used “{expression}” appropriately to communicate {meaning.lower()}",
            ],
            "usageNote": "Use this expression according to the grammatical form shown in the source and preserve its standard preposition or subject–verb structure.",
            "similar": [],
            "opposite": [],
            "mistakes": [f"Do not change “{expression}” unless the context requires a grammatically different inflected form."],
            "register": "Neutral; context may make it formal or informal",
            "source": "PRIMARY_SOURCE_DATASET",
            "verificationStatus": "MEANING_CHECKED_AGAINST_SUPPLIED_SOURCE",
            "difficulty": "Easy" if index <= 3 else ("Moderate" if index <= 9 else ("Difficult" if index <= 13 else "Very Difficult")),
        }
        entries.append(entry)

        meaning_options = [meaning]
        candidates = [item for item in entries if item["id"] != entry_id]
        for candidate in candidates[-20:]:
            if len(meaning_options) >= 4:
                break
            if candidate["englishMeaning"] not in meaning_options:
                meaning_options.append(candidate["englishMeaning"])
        while len(meaning_options) < 4:
            fallback = ["A different meaning with no direct connection", "The opposite action", "A neutral statement", "A minor detail"]
            candidate = fallback[len(meaning_options) % len(fallback)]
            if candidate not in meaning_options:
                meaning_options.append(candidate)

        import random
        rng = random.Random(entry_id)
        rng.shuffle(meaning_options)
        questions.append({
            "id": f"{entry_id}-meaning",
            "entryId": entry_id,
            "format": "Direct Meaning",
            "difficulty": entry["difficulty"],
            "category": category,
            "question": f"What does “{expression}” mean?",
            "options": meaning_options,
            "answer": meaning_options.index(meaning),
            "explanation": f"“{expression}” means {meaning}",
        })

        context = f"Despite the circumstances, the officer understood that it meant to {meaning.lower().rstrip('.')}."
        context_options = [expression]
        for candidate in reversed(entries):
            if candidate["id"] == entry_id:
                continue
            if len(context_options) >= 4:
                break
            if candidate["expression"] not in context_options:
                context_options.append(candidate["expression"])
        rng.shuffle(context_options)
        questions.append({
            "id": f"{entry_id}-context",
            "entryId": entry_id,
            "format": "Contextual Application",
            "difficulty": "Moderate" if entry["difficulty"] == "Easy" else entry["difficulty"],
            "category": category,
            "question": f"Choose the expression that best fits this situation: {context}",
            "options": context_options,
            "answer": context_options.index(expression),
            "explanation": f"“{expression}” is the appropriate expression because it means {meaning}",
        })

        completion_options = [expression]
        for candidate in reversed(entries):
            if candidate["id"] == entry_id:
                continue
            if len(completion_options) >= 4:
                break
            if candidate["expression"] not in completion_options:
                completion_options.append(candidate["expression"])
        rng.shuffle(completion_options)
        questions.append({
            "id": f"{entry_id}-advanced",
            "entryId": entry_id,
            "format": "Advanced Usage",
            "difficulty": "Difficult" if entry["difficulty"] in {"Easy", "Moderate"} else "Very Difficult",
            "category": category,
            "question": f"Complete the sentence with the correct expression: The situation required us to “{meaning.lower().rstrip('.')}”, so we chose _____.",
            "options": completion_options,
            "answer": completion_options.index(expression),
            "explanation": f"The standard expression for this meaning is “{expression}”.",
        })

canonical = {
    "id": "idiom-arsenal-primary",
    "title": "Idiom Arsenal Primary Dataset",
    "version": "1.0.0",
    "suppliedExpressionCount": len(entries),
    "categoryCount": len(PRIMARY),
    "entries": entries,
}
bank = {
    "id": "idiom-arsenal-questions",
    "uniqueQuestionCount": len(questions),
    "questions": questions,
}

(ROOT / "data" / "idiom-arsenal.json").write_text(json.dumps(canonical, ensure_ascii=False, indent=2), encoding="utf-8")
(ROOT / "data" / "idiom-arsenal-questions.json").write_text(json.dumps(bank, ensure_ascii=False, indent=2), encoding="utf-8")

print(json.dumps({"expressions": len(entries), "questions": len(questions), "categories": list(PRIMARY)}, ensure_ascii=False))
