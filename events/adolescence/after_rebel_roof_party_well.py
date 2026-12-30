# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_roof_party [adolescence/roof_party.py]: get_everyone_off_the_roof on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rebel_roof_party, when "get_everyone_off_the_roof" went well.

EVENT = {
    "id": "after_rebel_roof_party_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rebel_roof_party",
        "option": "get_everyone_off_the_roof",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Safety Officer",
    "description": "You were the one who got people down off that bungalow roof, and word has travelled. Now someone planning a party wants you there as **the sensible one**, with a whistle.",
    "options": [
        {
            "label": "Take the whistle",
            "description": "Run a tight party",
            "critical_success": "Not one thing gets broken, and people say it's the best party anyway. The host slips you some money.",
            "success": "You blow it twice, both times wisely. The host is very grateful.",
            "mild_success": "The party survives. You spend most of it guarding a lamp.",
            "mild_failure": "You blow the whistle at a cake. Nobody forgives this quickly.",
            "failure": "The whistle is taken off you and put in the fish tank.",
            "critical_failure": "You're locked in the utility room for over-whistling. It's a long night with a tumble dryer.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Go as a guest",
            "description": "Leave the whistle at home",
            "critical_success": "You dance on the ground floor all night and have the time of your life.",
            "success": "You have a lovely evening and only look at the ceiling a few times.",
            "mild_success": "You mostly enjoy it, though you can't stop counting people on the stairs.",
            "mild_failure": "Every few minutes someone asks if they're allowed to stand on a chair.",
            "failure": "You end up being the sensible one anyway, unpaid and unthanked.",
            "critical_failure": "Somebody climbs the chimney and everyone turns to look at you.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Teach the worm safely",
            "description": "Indoors, on a rug",
            "critical_success": "Your ground-level worm class is a sensation. There are queues for the rug.",
            "success": "Six new worm dancers, no injuries.",
            "mild_success": "The worm is taught, more or less. One pupil looks like a slow slug.",
            "mild_failure": "You demonstrate and catch your chin on the coffee table.",
            "failure": "The rug slides and takes you into the sideboard.",
            "critical_failure": "A whole line of worms meets in the hallway. Untangling them takes an hour.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
    ],
}
