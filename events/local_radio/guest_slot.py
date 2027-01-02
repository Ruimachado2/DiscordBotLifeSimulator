# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_dead_air [local_radio/dead_air.py]: talk_until_he_s_back on a win (in 2 days)
# May book:
#   radio_damp_man [local_radio/damp_man.py]: host_a_late_night_advice_hour on mild success (in 3 to 9 days)
# --- End of story links ---

# The Offer of a Slot

EVENT = {
    "id": "radio_guest_slot",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Offer of a Slot",
    "description": "Puddle FM rings. Since you kept them on air, would you like your own show? Thursdays, very late, for as long as nobody complains.",
    "after": {
        "event": "radio_dead_air",
        "option": "talk_until_he_s_back",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Host a late-night advice hour",
            "description": "Solve the town.",
            "critical_success": "Your advice saves two marriages and a fence dispute. A grateful listener leaves an envelope at the desk.",
            "success": "The calls pour in. You're wise, warm and only slightly made up.",
            "mild_success": "Some good advice and one very bad tip about damp.",
            "mild_failure": "Your only caller wants a taxi.",
            "failure": "Somebody does exactly what you told them to and comes to discuss it.",
            "critical_failure": "You give marriage advice to two halves of the same couple, separately.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "intelligence": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Play your own records",
            "description": "Three hours of what you like.",
            "critical_success": "People who can't sleep love it. Fan mail arrives in big sacks.",
            "success": "A lovely, gentle show. You've never been happier.",
            "mild_success": "Good, although one record sticks for eight minutes.",
            "mild_failure": "Your taste is questioned by a man who rings every week.",
            "failure": "You scratch the station's only good record.",
            "critical_failure": "The complaints begin before the first chorus.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "flags": ["mood_inspired"],
            },
        },
        {
            "label": "Turn it down",
            "description": "You like your Thursdays.",
            "critical_success": "They're so touched you were honest that they give you the big station mug anyway.",
            "success": "A warm no. You sleep beautifully.",
            "mild_success": "They'll ask again. They say this twice.",
            "mild_failure": "They announce your show regardless.",
            "failure": "They name a segment after you: The One Who Wouldn't.",
            "critical_failure": "They play your answering message on a loop every Thursday night.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
        },
    ],
}
