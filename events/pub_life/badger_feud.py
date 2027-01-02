# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_sign_commission [pub_life/sign_commission.py]: paint_him_a_heroic_badger on a big win (in 3 to 9 days)
# --- End of story links ---

# Follows painting the other pub a very fine badger.

EVENT = {
    "id": "pub_badger_feud",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "pub_sign_commission",
        "option": "paint_him_a_heroic_badger",
        "outcome": "big_win",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "Ferret Against Badger",
    "description": "Your badger painting now hangs outside a pub in the next village, and the landlord of the Ferret has been to see it. She has come back very quiet. 'It's bigger than my ferret,' she says.",
    "options": [
        {
            "label": "Give the ferret a crown",
            "description": "Make the two signs equal again.",
            "critical_success": "The ferret is now so grand that she pays you on the spot and tops it up.",
            "success": "She is satisfied. The ferret looks insufferable.",
            "mild_success": "The crown looks a bit like a pork pie.",
            "mild_failure": "The paint won't dry before opening.",
            "failure": "The ferret now looks worried.",
            "critical_failure": "You fall off the ladder with the crown, land on your head outside the pub and never get up. Both landlords blame the badger.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "deadly": "Fell off a ladder while crowning a pub-sign ferret",
        },
        {
            "label": "Say a badger is only a wide ferret",
            "description": "Diplomacy.",
            "critical_success": "She thinks it over, brightens and tells the other landlord to his face. You drink free all night.",
            "success": "She accepts this as science.",
            "mild_success": "She half believes you.",
            "mild_failure": "She looks it up.",
            "failure": "She asks whose side you're on, twice.",
            "critical_failure": "Both landlords now agree on one thing, which is you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Suggest they settle it at skittles",
            "description": "Leave art out of it.",
            "critical_success": "The match is the event of the year and you're made referee, with a fee.",
            "success": "A fine evening. Both signs stay up.",
            "mild_success": "It's a draw, so nothing is decided.",
            "mild_failure": "You're asked to set up the skittles all night.",
            "failure": "A ball goes through a window.",
            "critical_failure": "The losing side wants its badger repainted as a loser, by you, for nothing.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
