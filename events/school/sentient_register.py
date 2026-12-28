# The Register Has Opinions

EVENT = {
    "id": "school_sentient_register",
    "once": True,
    "stages": ["teen"],
    "title": "The Register Has Opinions",
    "description": (
        "The class register has woken up. It is a green ring binder with a "
        "faint voice like a disappointed uncle, and it refuses to mark you "
        "present.\n\n"
        "'I see no evidence,' it says, 'that you exist.' The teacher shrugs. "
        "Rules are rules."
    ),
    "options": [
        {
            "label": "Prove you exist",
            "description": "Bring a birth certificate, a dental record and a strong argument.",
            "critical_success": "Your case is so airtight the register marks you present for the rest of the decade and asks for your autograph.",
            "success": "The register reviews your evidence, sniffs, and grants you a tick. You exist, officially.",
            "mild_success": "You're marked 'probably present'. It's a pencil tick, but it's a tick.",
            "mild_failure": "The register accepts you exist but insists you're in the wrong class. You spend a week in Year 7 French.",
            "failure": "The register rules your birth certificate a forgery. You are now legally a rumour.",
            "critical_failure": "The register declares you a ghost. The caretaker hires an exorcist, who is very thorough with the holy water.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Flatter the register",
            "description": "Compliment its rings. Binders love that.",
            "critical_success": "The register blushes a deeper green, marks you present forever and gives you full attendance back to nursery.",
            "success": "'Well,' it says, 'you do have a certain presence.' Tick.",
            "mild_success": "It marks you present, but only on days you compliment it. You now have a daily chore.",
            "mild_failure": "It accepts the compliment, then marks you 'absent, but charming'.",
            "failure": "It sees through you instantly and adds 'creep' in red pen beside your name.",
            "critical_failure": "It falls in love with you. It writes your name in hearts across every page and the whole class reads it aloud.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Don't exist, then",
            "description": "If you're not here, you can't get homework.",
            "critical_success": "You drift through school unseen for a week, skip every test and the teachers apologise for losing you.",
            "success": "A week of no homework. Nobody can tell off someone who isn't there.",
            "mild_success": "No homework, but nobody saves you a seat at lunch either. Being a non-person is lonely.",
            "mild_failure": "You skip your homework and the register marks your parents as non-existent too. Awkward at dinner.",
            "failure": "Not existing turns out to mean not getting your exam results either. You have to sit them again.",
            "critical_failure": "You stop existing so convincingly that your mum lets out your bedroom to a lodger called Graham.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"intelligence": "-S"},
        },
        {
            "label": "Feed it to the shredder",
            "description": "Nobody marks you absent if there's no register.",
            "critical_success": "The shredder eats it, the school goes paperless, and attendance records begin again with a clean slate. Hero.",
            "success": "The register is confetti. Attendance is now done by a sensible spreadsheet.",
            "mild_success": "Half of it goes through. The other half now speaks with a lisp and won't look at you.",
            "mild_failure": "The register screams, the shredder jams, and the head teacher arrives to find you holding both.",
            "failure": "The register escapes and files a formal complaint. You get a week of detention, recorded in ink.",
            "critical_failure": "The register survives, the shredder sides with it, and now two office machines are watching you at all times.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Show it your school photo",
            "description": "Signed by a goose, more or less.",
            "critical_success": "The register studies the photo and weeps a little ink. You are marked present for the rest of your life.",
            "success": "'That goose doesn't photograph just anybody,' it admits. Tick.",
            "mild_success": "It accepts that somebody exists, and ticks you in pencil.",
            "mild_failure": "It says the person in the photo looks tidier than you.",
            "failure": "It keeps the photo and still marks you absent.",
            "critical_failure": "It decides the photo is the real pupil and you are the forgery.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {
                "happened": [{"event": "rebel_school_photo_day"}],
                "not_happened": [
                    {"event": "rebel_school_photo_day", "option": "hide_in_the_toilets"}
                ],
            },
        },
    ],
}
