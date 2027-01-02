# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_night_log [museum/night_log.py]: embellish_wildly on high success (in 3 to 8 days)
# --- End of story links ---

# The Ghost Evening

EVENT = {
    "id": "mus_ghost_evening",
    "title": "The Ghost Evening",
    "description": "It is the museum's first ghost evening, and your name is on the poster. Forty people have bought tickets to hear about your night with the stuffed otter. You can't quite remember which bits you made up.",
    "after": {
        "event": "mus_night_log",
        "option": "embellish_wildly",
        "outcome": "success",
        "in_days": [3, 8],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Tell it even bigger",
            "description": "Add a second otter.",
            "critical_success": "They scream, they cheer, they book again. The roof fund has never known a night like it.",
            "success": "A marvellous evening. You get some of the ticket money.",
            "mild_success": "They enjoy it, though one man takes notes.",
            "mild_failure": "You contradict the poster.",
            "failure": "Someone from the first telling stands up to correct you.",
            "critical_failure": "Something squeaks behind you at the most exciting moment, and you are the first to run out of the emergency door.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "difficulty": "hard",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Come clean about the biscuits",
            "conduct": "honest",
            "description": "The truth, gently.",
            "critical_success": "The true version is so much stranger that three people ask to sit down.",
            "success": "They like you the better for it.",
            "mild_success": "Polite interest. Some wanted more ghost.",
            "mild_failure": "A lady asks for part of her ticket back.",
            "failure": "The whole front row asks for their money back.",
            "critical_failure": "They feel so cheated that the newsletter names you twice.",
            "checks": {"stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Hide the otter and blame it",
            "conduct": "shifty",
            "description": "The star of the show has cancelled.",
            "critical_success": "The missing otter causes such a thrill that nobody notices you say nothing at all.",
            "success": "They spend a happy hour hunting it.",
            "mild_success": "They find it quickly, but enjoy themselves.",
            "mild_failure": "You forget where you put it.",
            "failure": "It's found in your bag.",
            "critical_failure": "It's found somewhere you definitely didn't put it, facing you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
        },
    ],
}
