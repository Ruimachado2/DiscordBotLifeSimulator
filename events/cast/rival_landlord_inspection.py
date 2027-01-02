# The rival is the landlord: the surprise inspection.

EVENT = {
    "id": "cast_rival_landlord_inspection",
    "title": "Surprise Inspection",
    "description": (
        "{rival}, your landlord, is in your kitchen with a clipboard and white gloves. "
        "They let themselves in.\n\n"
        "'Just a routine inspection,' they say, running a finger along the top of your "
        "fridge. It's the third one this week."
    ),
    "conditions": {"cast": {"rival": "met"}, "flags": ["rival_landlord"]},
    "weight": 6,
    "options": [
        {
            "label": "Clean like never before",
            "description": "Give them nothing to write down.",
            "critical_success": "The place shines so brightly that {rival} can't find a thing, starts crying and asks you to clean theirs. Inspections are over, and so is the rental contract, on your terms.",
            "success": "Not a speck anywhere. {rival} leaves with an empty clipboard and a very angry face.",
            "mild_success": "One crumb. They write it down, but that's all they've got.",
            "mild_failure": "You polish the floor so well that {rival} slips and puts in a claim.",
            "failure": "{rival} finds the cupboard you shoved everything into. All of it falls on them.",
            "critical_failure": "You mix the wrong cleaning things and turn the carpet bright green. There goes your deposit.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "health": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"cast": {"rival": "-1"}},
            "critical_success_sets": {"flags": ["-rival_landlord"]},
        },
        {
            "label": "Report them to the council",
            "description": "There's a form for this.",
            "critical_success": "The council reads your file, takes the house away from {rival} and gives you a fair new rental contract. You're free of them.",
            "success": "A woman with a bigger clipboard inspects {rival}. They are banned from your kitchen for good.",
            "mild_success": "The council finds you somewhere else to live. It's a bit damp, but it isn't {rival}'s.",
            "mild_failure": "Your complaint is in a queue. {rival} inspects the queue.",
            "failure": "The council loses your form and finds one of {rival}'s, about you.",
            "critical_failure": "The council sends an inspector: it's {rival}, who has a weekend job there.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-rival_landlord"], "rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Make them a cup of tea",
            "description": "Disarm them with biscuits.",
            "critical_success": "Over tea, {rival} admits they only bought the house because they missed you. They sell it to someone nice and start knocking first.",
            "success": "{rival} has two biscuits and forgets to inspect anything.",
            "mild_success": "{rival} drinks the tea, then marks the mug as chipped.",
            "mild_failure": "{rival} inspects the tea and fails it.",
            "failure": "{rival} stays for lunch, tea and most of the evening, taking notes.",
            "critical_failure": "You spill the pot on the clipboard. {rival} puts your rent up to pay for a new one.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "sets": {"cast": {"rival": "+2"}},
            "critical_success_sets": {"flags": ["-rival_landlord"]},
        },
    ],
}
