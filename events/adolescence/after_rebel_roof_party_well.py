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
    "description": "You were the one who got people down off the roof of that house, and word has spread. Now someone planning a party wants you there as **the sensible one**, with a whistle.",
    "options": [
        {
            "label": "Take the whistle",
            "description": "Keep the party under control",
            "critical_success": "Not one thing gets broken, and people say it's the best party anyway. The host slips you some money.",
            "success": "You blow it twice, both times wisely. The host is very grateful.",
            "mild_success": "The party survives. You spend most of it guarding a lamp.",
            "mild_failure": "You blow the whistle at a cake. Nobody forgives this quickly.",
            "failure": "The whistle is taken off you and put in the fish tank.",
            "critical_failure": "You're locked in the laundry room for blowing the whistle too much. It's a long night with a tumble dryer.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": 15},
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
            "failure": "You end up being the sensible one anyway, with no pay and no thanks.",
            "critical_failure": "Somebody climbs the chimney and everyone turns to look at you.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Teach the worm safely",
            "description": "Indoors, on a rug",
            "critical_success": "Your ground-level worm class is a sensation. There are queues for the rug.",
            "success": "Six new worm dancers, no injuries.",
            "mild_success": "You teach the worm, more or less. One pupil looks like a slow slug.",
            "mild_failure": "You demonstrate and catch your chin on the coffee table.",
            "failure": "The rug slides and carries you into a cupboard.",
            "critical_failure": "A whole line of people doing the worm crashes together in the hallway. It takes an hour to untangle them.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
    ],
}
