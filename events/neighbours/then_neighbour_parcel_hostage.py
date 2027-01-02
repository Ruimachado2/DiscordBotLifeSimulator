# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_parcel_hostage [neighbours/after_neighbour_parcel_hostage.py]: just_go_and_ask_politely on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_parcel_hostage, when "just_go_and_ask_politely" went well.

EVENT = {
    "id": "then_neighbour_parcel_hostage",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_parcel_hostage",
        "option": "just_go_and_ask_politely",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Borrowing Expert",
    "description": "You got the woman's grass trimmer back just by asking nicely. She now thinks you can get anything back, and has made **a list of things she has lent out** going back years.",
    "options": [
        {
            "label": "Work through the list",
            "description": "Door by door",
            "critical_success": "Every casserole dish comes home, and she gives you a generous reward from a teapot.",
            "success": "You get most of it, and make several friends.",
            "mild_success": "You recover a ladle and a long story.",
            "mild_failure": "Nobody remembers borrowing anything.",
            "failure": "You're talked into taking things back for other people.",
            "critical_failure": "You drop the returned casserole on her step, lid and all.",
            "effects": {"social": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Organise a swap day",
            "description": "Everything on the pavement",
            "critical_success": "The street returns years of borrowed things and you end the day with cake, friends and a full heart.",
            "success": "A merry afternoon of 'so that's where it went'.",
            "mild_success": "Some things come home. Some new ones vanish.",
            "mild_failure": "It turns into a row about a hedge trimmer.",
            "failure": "It rains on all the returns.",
            "critical_failure": "Your own things end up on the table and are all taken.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Tell her to ask nicely herself",
            "description": "Pass on the secret",
            "critical_success": "She tries it, is astonished that it works and brings you a fruit loaf for the revelation.",
            "success": "She goes off to practise her smile.",
            "mild_success": "She manages one item.",
            "mild_failure": "She asks you to come and stand behind her.",
            "failure": "Her idea of nicely involves scissors.",
            "critical_failure": "She blames your method for a row at number 4, loudly.",
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
    ],
}
