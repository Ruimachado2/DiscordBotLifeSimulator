# The parents find out the character lost their job.

EVENT = {
    "id": "reaction_parents_hear_job",
    "reaction": "lost_job",
    "followup_only": True,
    "max_age": 64,
    "conditions": {"living": "parents"},
    "title": "Family Meeting",
    "description": (
        "Your parents have found out you lost your job. Your dad has made a spreadsheet. "
        "Your mum has made a lasagne, which means it's serious.\n\n"
        "'Sit down,' says your dad. 'We need to talk about your Future.' He says it with a capital F."
    ),
    "options": [
        {
            "label": "Listen to the spreadsheet",
            "description": "All twelve tabs of it.",
            "critical_success": "The spreadsheet is actually brilliant. It has three job leads, a budget and a tab called 'Things You're Good At' that makes you a bit emotional.",
            "success": "Your dad's plan is sensible. Annoyingly sensible. You leave with a list of things to do.",
            "mild_success": "Some of the spreadsheet is useful. Tab nine is just pictures of the shed.",
            "mild_failure": "The spreadsheet has a tab called 'Mistakes'. It's long.",
            "failure": "Your dad gets carried away and starts planning your pension. You're twenty minutes in and still on tab two.",
            "critical_failure": "The spreadsheet crashes the family laptop. Somehow this is your fault too.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Eat the lasagne and change the subject",
            "description": "Ask about the neighbours. Ask about the weather.",
            "critical_success": "You get your mum talking about the neighbours' new extension. Two hours and three helpings later, nobody remembers the job.",
            "success": "The lasagne is good and the subject changes. You'll have to talk about it another day.",
            "mild_success": "You change the subject. Your dad changes it back, but more gently.",
            "mild_failure": "Every subject leads back to the job somehow. Even the weather.",
            "failure": "Your mum takes the lasagne away until you've 'had a proper think'.",
            "critical_failure": "You choke on the lasagne trying to change the subject. Your dad adds a tab for that.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Announce your plan to start a business",
            "description": "You don't have one yet. You will by the end of this sentence.",
            "critical_success": "Your idea (luxury hand-made toast?) is so mad it might work. Your parents lend you money to try it.",
            "success": "Your parents are impressed you've thought about it. They agree to help a bit.",
            "mild_success": "They don't laugh, which is something.",
            "mild_failure": "They do laugh. Then they see your face and stop.",
            "failure": "Your dad adds a tab to the spreadsheet: 'Business (No)'.",
            "critical_failure": "You accidentally promise to be a millionaire by Christmas. They write it down.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20, "happiness": -15},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_get_rich_scheme"}]},
                    "success": "Your parents have heard of your earlier ventures, and are impressed that this one has a plan. They agree to help a bit.",
                    "failure": "Your mum fetches the glitter-pen business card. Your dad adds a tab: 'Business (No, Again)'.",
                }
            ],
        },
    ],
}
