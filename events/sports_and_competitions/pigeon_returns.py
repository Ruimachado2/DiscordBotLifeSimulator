# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_pigeon_scandal [sports_and_competitions/pigeon_scandal.py]: interrogate_sir_flapsworth on a win (in 6 to 14 days)
# --- End of story links ---

# The pigeon you caught is out, and wants a word.

EVENT = {
    "id": "pigeon_returns",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "sport_pigeon_scandal",
        "option": "interrogate_sir_flapsworth",
        "in_days": [6, 14],
        "outcome": "win",
    },
    "title": "Sir Flapsworth Is Out",
    "description": "**Sir Flapsworth** has finished his punishment for the bus business. He's on your windowsill, thinner, holding a very small bus ticket, and he wants a coach.",
    "options": [
        {
            "label": "Train him",
            "description": "Second chances.",
            "critical_success": "He wins the county race, flying the whole way himself, and the prize comes to you both.",
            "success": "He finishes, without cheating, and you're proud.",
            "mild_success": "He finishes, eventually.",
            "mild_failure": "He walks the whole way.",
            "failure": "He catches the bus again.",
            "critical_failure": "He leads every pigeon in town onto the number nine.",
            "conduct": "kind",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+L"},
            "effects": {"happiness": "+M", "fitness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell him a timetable",
            "description": "You know the buses.",
            "critical_success": "He pays in betting slips that all win.",
            "success": "A nice amount of money. Real money, not just seed.",
            "mild_success": "A few coins.",
            "mild_failure": "He pays in seed.",
            "failure": "The Board sees you.",
            "critical_failure": "You're both banned.",
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L"},
            "effects": {"money": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Shut the window",
            "description": "The past is past.",
            "critical_success": "He leaves his old trophy on the sill. A pawn shop gives you good money for it.",
            "success": "He understands.",
            "mild_success": "He waits an hour and goes.",
            "mild_failure": "He waits all week.",
            "failure": "He taps all night.",
            "critical_failure": "He comes down the chimney.",
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
