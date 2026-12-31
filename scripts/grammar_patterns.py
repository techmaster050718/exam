"""Short source notation for manually selected dependent prepositions."""

USES = {
    "to": "direction or a recipient, as in transfer to",
    "of": "a relation or content, as in evidence of",
    "from": "a source or separation, as in withdraw from",
    "in": "inclusion or a field, as in participate in",
    "by": "a means or an agent, as in travel by train",
    "at": "a point or target, as in aim at",
    "on": "a basis or support, as in depend on",
    "with": "association or means, as in cooperate with",
    "for": "a purpose or beneficiary, as in save for",
    "against": "opposition or protection, as in guard against",
    "about": "a subject of discussion, as in talk about",
    "over": "control or a dispute, as in argue over",
    "into": "entry or transformation, as in turn into",
    "through": "a route or process, as in pass through",
    "under": "subordination or a condition, as in work under",
    "off": "separation, as in break off",
    "up": "completion or increase, as in use up",
    "out": "outward movement, as in go out",
    "away": "movement from a point, as in turn away",
    "down": "a decrease or descent, as in slow down",
    "after": "a later time or pursuit, as in run after",
    "before": "an earlier point or precedence, as in come before",
    "beyond": "a position outside a limit, as in go beyond",
    "within": "a limit, as in stay within",
    "across": "movement from side to side, as in walk across",
    "between": "a relation separating or linking distinct entities",
    "among": "membership or distribution in a group",
}


def prep(line):
    level, topic, stem, choices, phrase, meaning = line[1:].split("|")
    key, *others = choices.split()
    rule = f"“{phrase}” expresses {meaning}. The complement here follows “{key}”."
    return "|".join(
        [
            level,
            topic,
            stem,
            key,
            *[
                f"{o}~compare {USES[o]}. It does not form “{phrase}” in this sense"
                for o in others
            ],
            rule,
        ]
    )


# Each row supplies a unique source and a target with the finite verb phrase marked.
BE = {
    "s": ("is", "present simple", "p c h"),
    "a": ("are", "present simple", "b d g"),
    "p": ("was", "past simple", "s e j"),
    "b": ("were", "past simple", "a f j"),
    "c": ("is being", "present continuous", "s e h"),
    "d": ("are being", "present continuous", "a f g"),
    "e": ("was being", "past continuous", "p c j"),
    "f": ("were being", "past continuous", "b d j"),
    "h": ("has been", "present perfect", "p s j"),
    "g": ("have been", "present perfect", "b a j"),
    "j": ("had been", "past perfect", "p h w"),
    "k": ("had been", "past perfect", "b g w"),
    "w": ("will be", "future simple", "v u s"),
    "x": ("will be", "future simple", "v u a"),
    "u": ("will have been", "future perfect", "w j z"),
    "v": ("would be", "future in the past", "w z p"),
    "z": ("would have been", "conditional perfect", "v j u"),
    "m": ("must be", "obligation", "n r o"),
    "n": ("must have been", "strong past inference", "m l t"),
    "r": ("may be", "permission or possibility", "m o l"),
    "o": ("should be", "recommendation or expectation", "m r t"),
    "l": ("could have been", "past possibility or potential", "n t r"),
    "t": ("should have been", "past duty or expectation", "o n l"),
}


def voice(line):
    code, source, target = line[1:].split("|")
    level, k = code
    aux, topic, others = BE[k]
    key = target.replace("*", aux)
    rule = f"Preserve {topic} with “{aux}” plus the past participle. The new subject receives the action."
    options = [
        target.replace("*", BE[x][0])
        + f"~“{BE[x][0]}” changes the reading to {BE[x][1]}"
        for x in others.split()
    ]
    return "|".join(
        [
            level,
            topic.capitalize(),
            "Select the passive preserving the original meaning and verb form. "
            + source,
            key,
            *options,
            rule,
        ]
    )


# Full report options share only the untested context of that single item.
def report(line):
    level, topic, quote, frame, key, *tail = line[1:].split("|")
    rule = tail.pop()
    opts = []
    for pair in tail:
        value, why = pair.split("~")
        opts.append(frame.replace("*", value) + "~" + why)
    return "|".join([level, topic, quote, frame.replace("*", key), *opts, rule])


MODAL = {
    "ban": ("Prohibition", "must not", "a strict ban", "free guess advise"),
    "free": (
        "No obligation",
        "need not",
        "absence of necessity while leaving a choice",
        "ban duty unable",
    ),
    "duty": ("Obligation", "must", "a binding duty", "free permit advise"),
    "permit": (
        "Permission",
        "may",
        "explicit permission in a formal rule",
        "ban duty prefer",
    ),
    "advise": (
        "Advice",
        "should",
        "a recommendation without compulsion",
        "ban duty unable",
    ),
    "prefer": (
        "Preference",
        "would rather",
        "a personal preference",
        "better duty able",
    ),
    "better": (
        "Urgent advice",
        "had better",
        "urgent advice with an implied warning",
        "prefer able permit",
    ),
    "able": ("Ability", "can", "current ability", "duty prefer unable"),
    "unable": ("Inability", "cannot", "present inability", "free duty prefer"),
    "guess": ("Possibility", "might", "an uncertain possibility", "duty unable better"),
    "past": (
        "Past habit",
        "used to",
        "a discontinued habit or former state",
        "able duty prefer",
    ),
    "success": (
        "Past achievement",
        "managed to",
        "an actual success despite difficulty",
        "intended failed tries",
    ),
    "failed": ("Past failure", "failed to", "a past failure", "success tries able"),
    "intended": (
        "Intention",
        "intended to",
        "a past intention without claiming success",
        "success failed tries",
    ),
    "tries": (
        "Present habit",
        "usually tries to",
        "a habitual present effort",
        "past success failed",
    ),
    "deduce": (
        "Past deduction",
        "must have",
        "a strong positive deduction about a past event",
        "impossible regret maybe",
    ),
    "impossible": (
        "Past impossibility",
        "cannot have",
        "a past event ruled out by evidence",
        "deduce maybe regret",
    ),
    "regret": (
        "Past duty",
        "should have",
        "a neglected past duty",
        "deduce impossible needless",
    ),
    "needless": (
        "Past necessity",
        "need not have",
        "a completed but unnecessary act",
        "regret impossible deduce",
    ),
    "maybe": (
        "Past possibility",
        "might have",
        "a tentative guess about a past event",
        "impossible deduce needless",
    ),
}


def modal(line):
    tag, context = line[1:].split("|")
    level, k = tag[0], tag[1:]
    topic, key, meaning, others = MODAL[k]
    prompt = context + " Express " + meaning + "."
    opts = [MODAL[x][1] + "~would suggest " + MODAL[x][2] for x in others.split()]
    form = (
        "a past participle to locate the event before the present"
        if key.endswith(" have")
        else "the base form of the verb"
    )
    return "|".join(
        [
            level,
            topic,
            prompt,
            key,
            *opts,
            f"Use “{key}” for {meaning}. Follow it with {form}.",
        ]
    )


def verb(line):
    tag, context, forms, reason = line[1:].split("|")
    root, ing, past, part = forms.split()
    level, mode = tag
    choices = {
        "g": (ing, "a gerund"),
        "i": ("to " + root, "a to-infinitive"),
        "b": (root, "a bare infinitive"),
        "p": (past, "a simple past form"),
        "h": (part, "a past participle"),
    }
    key, form = choices[mode]
    topic = {
        "g": "Gerunds",
        "i": "Infinitives",
        "b": "Bare infinitives",
        "p": "Irregular past",
        "h": "Irregular participles",
    }[mode]
    used = {key}
    opts = []
    order = "hpbig" if mode in "ph" else "gibph"
    for opt, label in (choices[x] for x in order):
        if opt in used:
            continue
        used.add(opt)
        opts.append(f"{opt}~this gives {label} where the construction calls for {form}")
    return "|".join(
        [
            level,
            topic,
            context.replace("*", "___"),
            key,
            *opts[:3],
            reason + ". The required form is " + form + ".",
        ]
    )


TENSE = {
    "s": ("Present simple", "a regular habit or standing fact", "PCh"),
    "P": ("Past simple", "a completed event at a finished past time", "shF"),
    "C": ("Present continuous", "activity in progress now", "sEh"),
    "E": ("Past continuous", "activity already in progress at a past point", "PCJ"),
    "h": ("Present perfect", "a result linking the past to now", "PJF"),
    "J": ("Past perfect", "completion before another past event", "hPU"),
    "D": (
        "Present perfect continuous",
        "activity extending over a period up to now",
        "CLH",
    ),
    "L": ("Past perfect continuous", "activity continuing up to a past point", "EDH"),
    "F": ("Future simple", "a prediction or promise made now", "PhW"),
    "G": ("Future continuous", "an action in progress at a future point", "EFU"),
    "U": ("Future perfect", "completion viewed from a future deadline", "JhG"),
    "H": ("Future perfect continuous", "duration measured up to a future point", "LDG"),
    "W": ("Future in the past", "a future event viewed from the past", "FJh"),
}


def tense(line):
    tag, sentence, forms = line[1:].split("|")
    level, k, num = tag
    root, third, ing, past, part = forms.split()
    be, was, has = {
        "1": ("am", "was", "have"),
        "2": ("are", "were", "have"),
        "3": ("is", "was", "has"),
    }[num]
    forms = {
        "s": third if num == "3" else root,
        "P": past,
        "C": be + " " + ing,
        "E": was + " " + ing,
        "h": has + " " + part,
        "J": "had " + part,
        "D": has + " been " + ing,
        "L": "had been " + ing,
        "F": "will " + root,
        "G": "will be " + ing,
        "U": "will have " + part,
        "H": "will have been " + ing,
        "W": "would " + root,
    }
    topic, use, others = TENSE[k]
    opts = [
        forms[x] + "~" + TENSE[x][0] + " normally signals " + TENSE[x][1]
        for x in others
    ]
    rule = f"{topic} fits {use}. “{forms[k]}” takes its time reference from the surrounding context."
    return "|".join(
        [
            level,
            topic,
            sentence.replace("*", "___") + " Show " + use + ".",
            forms[k],
            *opts,
            rule,
        ]
    )


# Compact cloze tags. Authors choose the context and the sense of each blank.
CLOZE = {}


def choices(level, topic, rows):
    for line in rows.splitlines():
        if not line:
            continue
        key, why = line.split(":")
        CLOZE[(topic, key)] = (level, why)


choices(
    2,
    "Articles",
    """
a:one unspecified countable item before a consonant sound
an:one unspecified countable item before a vowel sound
these:several nearby items
much:an amount of uncountable material
""",
)
choices(
    3,
    "Agreement",
    """
was:a single subject in the past
were:multiple subjects in the past
is:a single subject in the present
are:multiple subjects in the present
""",
)
choices(
    3,
    "Conjunctions",
    """
although:a concession introducing an unexpected contrast
because:a reason explaining the main result
unless:a condition meaning except if
so that:an intended result or purpose
""",
)
choices(
    3,
    "Logical connectors",
    """
However:a reversal of expectation
Consequently:a result following from the preceding fact
Similarly:a parallel with an earlier case
For example:a specific illustration of a general claim
""",
)
choices(
    4,
    "Modal perfect",
    """
might have:a possible explanation for a past event
must have:a strong inference about a past event
cannot have:a past event ruled out by evidence
need not have:an actual but unnecessary past action
""",
)
choices(
    2,
    "Relative clauses",
    """
whose:possession before a noun
where:the location of an event
whom:a person as the object of a verb or preposition
which:a thing serving as subject or object
""",
)
choices(
    3,
    "Modals",
    """
must:a binding obligation
may:permission or an uncertain possibility
need not:absence of necessity
must not:a strict prohibition
""",
)


def cloze_tag(tag):
    if "/" in tag:
        return tag
    if tag.startswith("+"):
        _, key, others, reason = tag.split(":")
        return "/".join(
            [
                "3",
                "Prepositions",
                key,
                *[o + "~compare " + USES[o] for o in others.split()],
                reason + ".",
            ]
        )
    if tag.startswith("="):
        _, key, others, reason = tag.split(":")
        return "/".join(["3", "Context", key, *others.split(","), reason + "."])
    if tag.startswith("^"):
        level, key, others, reason = tag[1:].split(":")
        return "/".join([level, "Tenses", key, *others.split(","), reason + "."])
    topic = next(t for t, k in CLOZE if k == tag)
    level, why = CLOZE[(topic, tag)]
    others = [
        k + "~signals " + v[1] for (t, k), v in CLOZE.items() if topic == t and k != tag
    ]
    return "/".join([str(level), topic, tag, *others, f"Here “{tag}” marks {why}."])


def fixed(line, topic):
    tag, context, why = line[1:].split("|")
    level, wrong = tag[0], tag[1:].split()
    left, phrase, right = context.split("*")
    key = phrase.split()[-1]
    head = phrase[: -len(key)].strip()
    question = left + head + " ___" + right
    source = f"+{level}|{topic}|{question}|{key} {' '.join(wrong)}|{phrase}|{why}"
    return prep(source)


def error(line, topic):
    tag, a, b, c, fix, rule = line[1:].split("|")
    level, key = tag
    segments = [a, b, c]
    stem = "Locate the error in standard written English. " + " / ".join(
        f"[{label}] {s}" for label, s in zip("ABC", segments)
    )
    reasons = []
    labels = ["A", "B", "C", "No error"]
    key = "No error" if key == "N" else key
    for label, s in zip(labels, segments):
        if label == key:
            segments[labels.index(label)] = fix
        else:
            reasons.append(
                label + "~“" + s + "” can stand unchanged in the corrected sentence"
            )
    if key != "No error":
        reasons.append("No error~" + rule.strip("."))
    return "|".join(
        [level, topic, stem, key, *reasons, " ".join(segments) + "@@" + rule]
    )


def active(line):
    tag, source, frame, forms = line[1:].split("|")
    level, k, num = tag
    root, third, ing, past, part = forms.split()
    be, was, has = ("is", "was", "has") if num == "3" else ("are", "were", "have")
    values = {
        "s": third if num == "3" else root,
        "p": past,
        "e": was + " " + ing,
        "c": be + " " + ing,
        "h": has + " " + part,
        "j": "had " + part,
        "w": "will " + root,
        "u": "will have " + part,
        "v": "would " + root,
        "z": "would have " + part,
        "m": "must " + root,
        "n": "must have " + part,
        "r": "may " + root,
        "o": "should " + root,
        "l": "could have " + part,
        "t": "should have " + part,
    }
    topic = BE[k][1]
    alternatives = BE[k][2].split()
    options = [
        frame.replace("*", values[x]) + "~this changes the verb phrase to " + BE[x][1]
        for x in alternatives
    ]
    return "|".join(
        [
            level,
            topic.capitalize(),
            "Choose the active equivalent, preserving aspect and modality. " + source,
            frame.replace("*", values[k]),
            *options,
            f"The by-phrase identifies the actor. Make that actor the subject and use “{values[k]}” for {topic}.",
        ]
    )


def passive_report(line):
    tag, subject, verb, action, tail = line[1:].split("|")
    level, time, num = tag
    base, past, part, ing = action.split()
    say, _says, said = {
        "b": ("believe", "believes", "believed"),
        "s": ("say", "says", "said"),
        "r": ("report", "reports", "reported"),
        "t": ("think", "thinks", "thought"),
        "k": ("know", "knows", "known"),
        "e": ("expect", "expects", "expected"),
        "u": ("understand", "understands", "understood"),
    }[verb]
    be, was, has = ("is", "was", "has") if num == "3" else ("are", "were", "have")
    orig = {
        "p": past,
        "c": be + " " + ing,
        "h": has + " " + part,
        "f": "will " + base,
        "x": was + " " + part,
        "d": has + " been " + ing,
    }
    pattern = {
        "p": "to have " + part,
        "h": "to have " + part,
        "c": "to be " + ing,
        "f": "to " + base,
        "x": "to have been " + part,
        "d": "to have been " + ing,
    }
    names = {
        "p": "an earlier active event",
        "h": "a completed event relevant now",
        "c": "an ongoing action",
        "f": "a prospective action",
        "x": "an earlier passive event",
        "d": "duration leading up to the report",
    }
    noun = (
        subject[:1].lower() + subject[1:]
        if subject.startswith(("The ", "A ", "An "))
        else subject
    )
    original = f"People {say} that {noun} {orig[time]} {tail}."

    def target(t, b):
        return f"{subject} {b} {said} {pattern[t]} {tail}."

    alternatives = (
        ["c", "p", "f"]
        if time in "xd"
        else [i for i in "cpf" if pattern[i] != pattern[time]]
    )
    opts = [target(time, was) + "~moves the report itself into the past"] + [
        target(x, be) + "~the infinitive instead indicates " + names[x]
        for x in alternatives[:2]
    ]
    rule = f"Keep the reporting verb in the present passive. Use “{pattern[time]}” to express {names[time]}."
    return "|".join(
        [
            level,
            "Reporting passive",
            "Preserve the timing and roles in a personal passive. " + original,
            target(time, be),
            *opts,
            rule,
        ]
    )


def passive_question(line):
    tag, agent, verb, obj, tail = line[1:].split("|")
    level, k, num = tag
    root, _past, part, ing = verb.split()
    s = num == "s"
    be, was, has = ("is", "was", "has") if s else ("are", "were", "have")
    source = {
        "p": f"Did {agent} {root}",
        "h": f"Have {agent} {part}",
        "c": f"Are {agent} {ing}",
        "m": f"Must {agent} {root}",
        "w": f"Will {agent} {root}",
        "j": f"Had {agent} {part}",
    }
    forms = {
        "p": (was, ""),
        "h": (has, "been"),
        "c": (be, "being"),
        "m": ("must", "be"),
        "w": ("will", "be"),
        "j": ("had", "been"),
    }

    def opt(x):
        first, second = forms[x]
        return " ".join(
            f"{first.title()} {obj} {second} {part} by {agent} {tail}?".split()
        ).replace(" ?", "?")

    wrong = {"p": "hcj", "h": "pjc", "c": "phw", "m": "whp", "w": "mcp", "j": "phw"}[k]
    options = [opt(x) + "~asks about " + BE[x][1] + " instead" for x in wrong]
    question = f"Choose the passive question with the same tense and meaning. {source[k]} {obj} {tail}?".replace(
        " ?", "?"
    )
    return "|".join(
        [
            level,
            "Interrogative passive",
            question,
            opt(k),
            *options,
            f"Place “{forms[k][0]}” before the promoted subject “{obj}”. Keep {BE[k][1]} and the participle “{part}”.",
        ]
    )


def shift(line):
    tag, who, words, frame = line[1:].split("|")
    level, k = tag
    patterns = {
        "a": ("am", "was", "had been", "would be"),
        "b": ("are", "were", "had been", "would be"),
        "c": ("is", "was", "had been", "would be"),
        "d": ("have", "had", "will have", "would have"),
        "e": ("has", "had", "will have", "would have"),
        "f": ("will", "would", "can", "might"),
        "g": ("can", "could", "would", "should"),
        "h": ("may", "might", "must", "should"),
        "i": ("do not", "did not", "could not", "would not"),
        "j": ("does not", "did not", "would not", "should not"),
        "k": ("will not", "would not", "must not", "could not"),
        "l": ("am going to", "was going to", "was forced to", "had forgotten to"),
        "m": ("have been", "had been", "would be", "will be"),
        "n": ("has been", "had been", "would be", "will be"),
        "o": ("must", "had to", "might", "could"),
    }
    orig, key, earlier, later = patterns[k]
    stem = (
        f"{who} said, “{words.replace('*', orig)}” Report later with full conventional backshift"
        + (" of the obligation" if k == "o" else "")
        + "."
    )
    make = lambda form: (
        who
        + (" said " if frame.startswith("that ") else " said that ")
        + frame.replace("*", form)
    )
    return "|".join(
        [
            level,
            "Modal shifts" if k in "fghko" else "Backshift",
            stem,
            make(key),
            make(orig)
            + "~retains the original form or agreement despite the requested shift",
            make(earlier) + "~changes the time reference or modal force",
            make(later) + "~introduces a different viewpoint or attitude",
            f"For the requested shifted report, change “{orig}” to “{key}”. Use the original speaker as the reference for first-person words. Backshift can be optional for statements that remain current.",
        ]
    )


ACTS = {
    "r": ("requested", "a polite request for the listener to act", "qou"),
    "o": ("offered", "a voluntary proposal to perform a service", "rpu"),
    "p": ("promised", "a commitment to one’s own future action", "god"),
    "w": ("warned", "a caution identifying a danger", "bcu"),
    "a": ("apologised", "an expression of regret for one’s conduct", "dgc"),
    "g": ("congratulated", "praise directed at someone for an achievement", "uab"),
    "u": ("urged", "a strong appeal for action", "dgq"),
    "b": ("forbade", "an explicit ban on an act", "cor"),
    "c": ("permitted", "permission to act", "bwm"),
    "m": ("commanded", "an authoritative order to act", "roc"),
    "d": ("denied", "rejection of an allegation", "tag"),
    "t": ("admitted", "acknowledgement of a fact about oneself", "dqp"),
    "q": ("enquired", "an information-seeking question", "rou"),
    "s": ("suggested", "a proposal for consideration", "mpq"),
    "f": ("refused", "a rejection of a request or offer", "opt"),
    "h": ("wished", "a hope or blessing for another person", "qmg"),
    "e": ("exclaimed", "a spontaneous expression of strong feeling", "qmr"),
}


def act(line):
    tag, context, quote, clue = line[1:].split("|")
    level, k = tag
    key, meaning, wrong = ACTS[k]
    question = (
        f"{context} “{quote}” Which reporting verb best conveys the speaker’s purpose?"
    )
    return "|".join(
        [
            level,
            "Reporting verbs",
            question,
            key,
            *[ACTS[x][0] + "~would convey " + ACTS[x][1] for x in wrong],
            clue + ". Use “" + key + "” to report " + meaning + ".",
        ]
    )


def reverse(line):
    tag, speaker, description, quote = line[1:].split("|")
    level, k = tag
    forms = {
        "y": ("yesterday", "the day before", "tomorrow", "the day after tomorrow"),
        "t": ("tomorrow", "the next day", "yesterday", "the day before yesterday"),
        "n": ("next week", "the following week", "last week", "this week"),
        "l": ("last month", "the previous month", "next month", "this month"),
        "d": ("today", "that day", "tomorrow", "yesterday"),
        "a": ("two days ago", "two days before", "in two days", "tomorrow"),
        "f": ("in three days", "three days later", "three days ago", "yesterday"),
        "s": ("tonight", "that night", "last night", "tomorrow night"),
    }
    key, rel, b, c = forms[k]
    opts = [quote.replace("*", x) for x in [key, b, c, "next year"]]
    return "|".join(
        [
            level,
            "Direct speech",
            speaker
            + " "
            + description.replace("*", rel)
            + " Select the direct words matching the stated time relative to the speaker.",
            opts[0],
            opts[1] + "~points to a different day or period",
            opts[2] + "~changes the interval from the moment of speaking",
            opts[3] + "~would shift the event to the next calendar year",
            f"“{rel}” is measured from the original speech. The direct speaker uses “{key}” to locate the event at that distance.",
        ]
    )


def indirect_question(line):
    tag, who, statement, frame, subject, aux, rest = line[1:].split("|")
    level, k = tag
    wh = {
        "y": "whether",
        "w": "where",
        "t": "when",
        "r": "why",
        "h": "how",
        "l": "how long",
        "m": "how much",
        "o": "how often",
        "a": "what",
    }[k]

    def form(phrase):
        return frame + " " + phrase + " " + rest + "."

    alt = "why" if k in "ywt" else "when"
    return "|".join(
        [
            level,
            "Embedded questions",
            who
            + " asked me, “"
            + statement
            + "” Choose a fully shifted report in standard statement order.",
            form(f"{wh} {subject} {aux}"),
            form(f"{wh} {aux} {subject}")
            + "~keeps question inversion inside a reported clause",
            form(f"{alt} {subject} {aux}") + "~changes the information requested",
            form(f"that {wh} {subject} {aux}")
            + "~adds a statement connector before the question word",
            f"Use “{wh}” to report the question. Keep the subject “{subject}” before “{aux}” in the embedded clause.",
        ]
    )


def agree(line):
    tag, stem, reason = line[1:].split("|")
    level, k = tag
    pairs = {
        "a": ["is", "are", "was", "were"],
        "b": ["are", "is", "were", "was"],
        "c": ["was", "were", "is", "are"],
        "d": ["were", "was", "are", "is"],
        "e": ["has", "have", "had", "will have"],
        "f": ["have", "has", "had", "will have"],
        "g": ["does", "do", "did", "will"],
        "h": ["do", "does", "did", "will"],
    }
    key, other, old, extra = pairs[k]
    time = "past" if k in "cd" else "present"
    number = "singular" if k in "aceg" else "plural"
    return "|".join(
        [
            level,
            "Agreement",
            f"Use formal {time} agreement. " + stem.replace("*", "___"),
            key,
            other + "~has the wrong number for the controlling subject",
            old + "~changes the required time",
            extra + "~does not give the requested " + time + " form",
            reason + f". Use the {number} {time} form “{key}”.",
        ]
    )


FUNCTIONS = {
    "t": ("Transitive main verb", "takes a direct object", "ilx"),
    "i": (
        "Intransitive main verb",
        "expresses an event without a direct object or a subject complement",
        "tlx",
    ),
    "l": ("Linking verb", "connects the subject with a description or identity", "itx"),
    "x": (
        "Auxiliary",
        "helps another verb express tense, voice, negation or emphasis",
        "til",
    ),
    "g": ("Gerund", "functions as a noun-like -ing expression", "bpf"),
    "p": (
        "Present participle",
        "forms a progressive or modifies a noun in an -ing clause",
        "gbf",
    ),
    "b": ("Bare infinitive", "is a non-finite base form without to", "gpf"),
    "f": ("Finite past verb", "carries past tense itself", "bpg"),
    "v": (
        "Past participle",
        "forms a perfect or passive, or supplies a participial modifier",
        "bgf",
    ),
    "z": ("To-infinitive", "uses infinitival to with a base verb", "gbf"),
}


def function_item(line):
    tag, stem, clue = line[1:].split("|")
    level, k = tag
    left, word, right = stem.split("*")
    key, use, wrong = FUNCTIONS[k]
    opts = [FUNCTIONS[x][0] + "~that category " + FUNCTIONS[x][1] for x in wrong]
    q = f"{left}{word}{right} Classify “{word}” here using traditional grammar."
    return "|".join(
        [
            level,
            "Verb functions",
            q,
            key,
            *opts,
            clue + f". In this sentence “{word}” " + use + ".",
        ]
    )


SENSE = {
    "a": ("Current ability", "can do something at present", "bpc"),
    "b": ("Past general ability", "had a capacity over a past period", "aeh"),
    "c": ("Permission", "is allowed to act", "pdb"),
    "d": ("Obligation", "is required to act", "cfn"),
    "e": ("Successful past achievement", "actually succeeded on one occasion", "bhi"),
    "f": (
        "Absence of necessity",
        "has a choice because the action is unnecessary",
        "dxr",
    ),
    "g": (
        "Unnecessary completed action",
        "performed an action that was unnecessary",
        "fnj",
    ),
    "h": ("Unused opportunity", "had an option but did not take it", "eji"),
    "i": (
        "Tentative past possibility",
        "considers an earlier event possible without confidence",
        "ljh",
    ),
    "j": ("Strong past deduction", "infers an earlier event with confidence", "ikn"),
    "k": ("Past impossibility", "rules out an earlier event", "jig"),
    "l": ("Current speculation", "considers a present possibility", "jdc"),
    "m": ("Advice", "recommends a course of action", "cdp"),
    "n": (
        "Unfulfilled duty",
        "identifies something required or expected but omitted",
        "gjk",
    ),
    "o": ("Offer", "volunteers a service", "qrd"),
    "p": ("Preference", "favours one alternative", "mrd"),
    "q": ("Polite request", "asks the listener to act", "omb"),
    "r": ("Warning with advice", "urges action to avoid a bad consequence", "pfc"),
    "s": ("Suggestion", "proposes an activity for consideration", "doq"),
    "t": ("Former state", "describes a situation that no longer holds", "uac"),
    "u": ("Repeated past action", "describes repeated behaviour in the past", "teb"),
    "v": ("Promise", "commits the speaker to future action", "sqa"),
    "w": ("Expectation", "anticipates a likely outcome", "dmv"),
    "x": ("Prohibition", "forbids an action", "fcd"),
    "y": ("Willingness", "expresses readiness to cooperate", "qdm"),
    "z": ("Reproach", "criticises a failure of consideration", "ipg"),
}


def sense(line):
    tag, example, why = line[1:].split("|")
    level, k = tag
    key, rule, others = SENSE[k]
    opts = [SENSE[x][0] + "~this reading " + SENSE[x][1] for x in others]
    return "|".join(
        [
            level,
            "Modal meaning",
            example + " What does the speaker express?",
            key,
            *opts,
            why + ". The speaker " + rule + ".",
        ]
    )


def translation(line):
    level, hindi, frame, options, rule = line[1:].split("|")
    good, *others = options.split(",")
    answers = []
    for pair in others:
        value, why = pair.split("~")
        answers.append(frame.replace("*", value) + "~" + why)
    return "|".join(
        [
            level,
            "Hindi translation",
            "Translate into standard English, preserving the time reference. " + hindi,
            frame.replace("*", good),
            *answers,
            rule,
        ]
    )


def double(line):
    tag, frame, a, b, why1, why2 = line[1:].split("|")
    level, mode = tag
    first, err1 = a.split("~")
    second, err2 = b.split("~")

    def make(x, y):
        return frame.replace("*", x).replace("#", y)

    key = make(first, second)
    wrong = [make(err1, second), make(first, err2), make(err1, err2)]
    topic = "Sequence of tenses"
    if mode == "e":
        prompt = "Correct both errors in this sentence. " + wrong[-1]
    elif mode == "p":
        prompt = "Select the pair that completes both clauses. " + make("___", "___")
    else:
        prompt = "Choose the correct sentence about this situation. " + make(
            "___", "___"
        )
    reasons = [why1, why2, "both clauses need revision. " + why1 + ". " + why2]
    return "|".join(
        [
            level,
            topic,
            prompt,
            key,
            *[s + "~" + why for s, why in zip(wrong, reasons)],
            why1 + ". " + why2 + ".",
        ]
    )
