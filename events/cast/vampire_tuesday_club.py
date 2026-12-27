# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_vampire_rematch [cast/vampire_rematch.py]: teach_him_snakes_and_ladders on extreme success (in 3 to 10 days)
# --- End of story links ---

# The Tuesday Club Meets

EVENT = {
    "id": "cast_vampire_tuesday_club",
    "title": "The Tuesday Club Meets",
    "description": "The snakes and ladders club {vampire} founded now has members. There are six of them, all very pale, all on your path, and you are the president.",
    "after": {
        "event": "cast_vampire_rematch",
        "option": "teach_him_snakes_and_ladders",
        "outcome": "critical_success",
        "in_days": [3, 10],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"cast": {"vampire": "met"}, "form": ["human"]},
    "options": [
        {
            "label": "Chair the meeting",
            "description": "Ring a small bell.",
            "critical_success": "They vote you president for eternity, then kindly change it to 'as long as convenient' and pay the subscriptions.",
            "success": "Order is kept and only one board is thrown.",
            "mild_success": "You get through the minutes by midnight.",
            "mild_failure": "Nobody will go first. It's manners.",
            "failure": "A dispute about a ladder from 1902 is revived.",
            "critical_failure": "You roll a six and the eldest takes it as a declaration of war.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "sets": {"cast": {"vampire": "+1"}, "rep": {"vampires": "+1"}},
            "failure_sets": {"rep": {"vampires": "-1"}},
        },
        {
            "label": "Invite them all in",
            "description": "You're the president. It's only polite.",
            "critical_success": "They're exquisite guests and leave the house cleaner than they found it, with a very old coin on every saucer.",
            "success": "A charming evening. Somebody plays your kettle like an instrument.",
            "mild_success": "They stay until just before sunrise.",
            "mild_failure": "They have opinions about your curtains.",
            "failure": "One of them won't leave the airing cupboard.",
            "critical_failure": "Three of them stay the week and you're up all night, every night.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"vampires": "+2"}},
        },
        {
            "label": "Resign the presidency",
            "description": "Power was never for you.",
            "critical_success": "They're so moved by your farewell speech that they give you an honorary ladder, in gold paint and some actual gold.",
            "success": "They accept with bows all round.",
            "mild_success": "They accept, and ask you to stay on for the teas.",
            "mild_failure": "There is no procedure for resigning.",
            "failure": "{vampire} takes it personally.",
            "critical_failure": "They declare a snap election and you win again.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"cast": {"vampire": "-1"}},
        },
    ],
}
