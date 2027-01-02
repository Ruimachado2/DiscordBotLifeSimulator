# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_honest_label [conduct/after_conduct_honest_label.py]: taste_it_first on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_honest, engine/conduct.py).

EVENT = {
    "id": "conduct_honest_label",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_honest"]},
    "title": "Your Face on the Tin",
    "description": "A man with a van full of tins has heard about you. He wants **your face on the label**, over the words 'IT'S ALL RIGHT, HONESTLY'. The tins say 'MEAT-STYLE'. He won't say what style of meat.",
    "options": [
        {
            "label": "Taste it first",
            "description": "Your face, your rules.",
            "conduct": "honest",
            "critical_success": "It's extraordinary. You say so, in public, with your mouth full. He cries, and the van's empty by noon, with a cut of it for you.",
            "success": "It's all right, honestly. The label turns out to be perfectly true, and he pays you by the tin.",
            "mild_success": "It's a bit salty. You say so, and he puts 'A BIT SALTY' on the label. It sells rather well.",
            "mild_failure": "You can't stop chewing. By the time you can speak, he's gone to find another face.",
            "failure": "It's not all right. You're ill for two days, and you tell everybody so, at length.",
            "critical_failure": "You taste it and see the past and future for a bit. None of it's good. He drives off while you're lying down.",
            "checks": {"health": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Take the money",
            "description": "It's only a face.",
            "conduct": "shifty",
            "critical_success": "The tins turn out to be lovely, by pure luck. You're recognised in the shop, and people salute with a fork.",
            "success": "Nobody seems to read labels. You're paid in full, and you only feel strange in the shop's tin section.",
            "mild_success": "The money's good. A child points at you and then at a tin, and says nothing. You will never forget it.",
            "mild_failure": "The label prints your face upside down. He knocks half off your fee, and it's still recognisably you.",
            "failure": "People buy it because it's you. People then come to see you about it.",
            "critical_failure": "All of it is taken back from the shops, with your face on it. It's on the evening news, and you have to pay for moving it.",
            "critical_failure_effects": {"social": -30},
            "money_lost": {"critical_failure": -90},
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "money_gained": {"mild_failure": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-M"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Tell him to print what's in it",
            "description": "Just for once.",
            "conduct": "honest",
            "critical_success": "He thinks about it for a long time, then prints it. It says 'MOSTLY TURNIP'. Turnip lovers come from three counties.",
            "success": "He grumbles, and prints it. It's a long list, but nobody can say they weren't told.",
            "mild_success": "He prints 'MEAT-STYLE (NOT MEAT)' in tiny letters. It's a start.",
            "mild_failure": "He says that if he knew what was in it, he'd not be selling it out of a van.",
            "failure": "He's hurt. He says he came to you because he thought you'd understand.",
            "critical_failure": "He tells you what's in it. You wish he hadn't. You can't un-know it, and you can't eat for a week.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
