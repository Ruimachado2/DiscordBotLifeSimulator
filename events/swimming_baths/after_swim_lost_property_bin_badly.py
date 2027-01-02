# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_lost_property_bin [swimming_baths/lost_property_bin.py]: dig_to_the_bottom on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows swim_lost_property_bin, when "dig_to_the_bottom" went badly.

EVENT = {
    "id": "after_swim_lost_property_bin_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "swim_lost_property_bin",
        "option": "dig_to_the_bottom",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Have You Seen This Snorkel?",
    "description": "There's a new notice at the leisure centre. A treasured snorkel is missing from the lost property basket, and staff would like a word with anyone who's **been digging around in it**.\n\nYou have dug deeper in it than most.",
    "options": [
        {
            "label": "Admit you searched it",
            "key": "own_up_to_rummaging",
            "description": "Tell them what you know.",
            "critical_success": "Your careful account leads them straight to it. The owner is overjoyed and presses a reward on you.",
            "success": "You help them find it behind the radiator.",
            "mild_success": "You're believed, mostly.",
            "mild_failure": "They ask you to show them exactly how deep you went.",
            "failure": "You're asked to empty the whole basket to prove your innocence.",
            "critical_failure": "You're given a lifetime job nobody wanted: Basket Monitor, unpaid, Saturdays.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Go back in for it",
            "description": "You know your way round in there.",
            "critical_success": "You surface with the snorkel held high, to applause from the whole changing room.",
            "success": "Found it, with only minor dampness.",
            "mild_success": "You find a snorkel. Possibly not that one.",
            "mild_failure": "You find a single flipper and a lot of regret.",
            "failure": "You come up with an itch that lasts for days.",
            "critical_failure": "The basket closes over you. Under the odd socks there is no bottom. You are never claimed, and after three months you go to a charity shop.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"health": 1},
            "conduct": "kind",
            "deadly": "Swallowed by the basket of lost things",
        },
        {
            "label": "Say nothing at all",
            "description": "Swim on by.",
            "critical_success": "It turns up in the owner's own bag, and you enjoy a lovely, blameless swim.",
            "success": "Nobody asks. Lovely swim.",
            "mild_success": "You get away with it, though the receptionist stares.",
            "mild_failure": "You jump every time someone says 'snorkel'.",
            "failure": "A wet footprint trail is traced to you, and you're questioned.",
            "critical_failure": "The notice is replaced by one with a drawing of you.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
